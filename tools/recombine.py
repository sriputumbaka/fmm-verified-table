"""Block recombination of published schemes along a submitted plan.

A submission folder (submissions/<id>/) holds

  plans.json        one plan per format, written by the submitter:
                    width        the three dimensions in the plan's own order, W
                    outer        number of blocks per axis, n
                    outer_terms  an outer scheme over the block indices: a list
                                 of (u, v, w), u of length n[0]*n[1], v of
                                 length n[1]*n[2], w of length n[2]*n[0]
                    packets      per axis, per group of block rows: a pair of
                                 rational matrices (X, Y) with X Y^T = I
                                 -- or, instead of packets --
                    params       a dual-basis extension of one axis (below):
                                 [products, block indices (informative),
                                 extended axis i (0 or 1), selection mask
                                 (informative), number x of full blocks on
                                 axis i, number u of extra coordinates on
                                 axis i, number of full blocks on the other
                                 axis (informative)]
                    calls        one per inner multiplication: [axis, outer
                                 term indices, first groups, second groups,
                                 labelled third groups, inner format]
  components.json   the published scheme used for each inner format: the
                    base file in the mirror layout of REBUILD.md, how it is
                    read, which of the six symmetries brings it to the inner
                    format, and the sha256 of its canonical form (below).

The construction (the submitter's description): each outer axis is split
into groups; a group of size k uses two k-row matrices X and Y with
X Y^T = I, and on an outer factor F between groups i and j the transformed
block is X_i F Y_j^T.  Applying these substitutions to the outer identity
gives an identity for every triple of groups.  Outer terms whose first
factors are proportional (after cyclic rotation) share one rectangular
inner multiplication: the common factor multiplies the concatenated columns
of the other terms, and the output columns are routed back to the third
factors.  Each inner multiplication is carried out with the published
component scheme of its format.

Dual-basis extension (plans with `params`, the submitter's description):
the groups are the consecutive blocks of the outer format (identity maps),
and one axis i gets u extra coordinates after its x full blocks.  The calls
whose inner format exceeds x on axis i are the ones that pay for the extra
coordinates; the second factors (i = 0) or third factors (i = 1) of their
outer terms form a basis of the matrix space, and the rows of the inverse
transpose of that basis are the dual forms.  Within a call all dual forms
are multiples of one common vector, which supplies the extra row (i = 0) or
column (i = 1) of the first factor of every term of the call, scaled like
the term's first factor; the multipliers supply the extra column (i = 0) of
each third factor or the extra row (i = 1) of each second factor.  The rest
of the construction is the one above.

Canonical form.  A scheme is a list of products (u, v, w); the product is
unchanged when u, v, w are rescaled by scalars whose product is 1, and the
published copies of one scheme differ by such rescalings.  Here every
component and every result is put in the canonical form in which v and w
are primitive integer vectors (gcd 1) whose first non-zero entry is
positive, and u carries the remaining scalar.  The file listed in the table
is the canonical form of the recombination, so it does not depend on the
scaling of the copies the base files are read from.

Everything is exact (fractions.Fraction); only the standard library is
used.  Base files are parsed as data by tools/mmlib.py and check.py;
nothing in them is executed.
"""
import itertools
import json
import os
from fractions import Fraction
from math import gcd, lcm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
import mmlib as M  # noqa: E402


# --------------------------------------------------------------- canonical
def canonical(terms):
    """Per product: v, w primitive integer vectors, first non-zero entry
    positive; u absorbs the scalars.  Returns new sparse terms."""
    out = []
    for U, V, W in terms:
        def prim(d):
            if not d:
                return {}, Fraction(1)
            fr = {i: Fraction(x) for i, x in d.items()}
            L = 1
            for x in fr.values():
                L = lcm(L, x.denominator)
            ints = {i: int(x * L) for i, x in fr.items()}
            g = 0
            for x in ints.values():
                g = gcd(g, abs(x))
            s = Fraction(L, g)
            if ints[min(ints)] < 0:
                s = -s
            return {i: M.norm(x * s) for i, x in fr.items()}, s
        V2, sv = prim(V)
        W2, sw = prim(W)
        U2 = {i: M.norm(Fraction(x) / (sv * sw)) for i, x in U.items()}
        out.append((U2, V2, W2))
    return out


def canonical_sha256(dims, terms):
    """sha256 of the uncompressed full-format JSON that dump_dense writes."""
    import hashlib
    import tempfile
    fd, tmp = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    try:
        M.dump_dense(M.to_dense(dims, terms), tmp)
        with open(tmp, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


# -------------------------------------------------------------- components
def load_txt_scheme(path, dims, w_convention):
    """Plain-text scheme: one product per line, the n1*n2 + n2*n3 + n3*n1
    coefficients of u, v, w as space-separated rationals.  w_convention is
    "i*n3+k" (C row-major) or "k*n1+i" (C transposed, the full format)."""
    n1, n2, n3 = dims
    LA, LB, LC = n1 * n2, n2 * n3, n3 * n1
    terms = []
    with open(path, encoding="ascii") as fh:
        for line in fh:
            xs = line.split()
            if not xs:
                continue
            if len(xs) != LA + LB + LC:
                raise M.LoadError("text scheme: line of %d entries, expected %d" % (len(xs), LA + LB + LC))
            vals = [Fraction(x) for x in xs]
            U = {i: M.norm(x) for i, x in enumerate(vals[:LA]) if x}
            V = {i: M.norm(x) for i, x in enumerate(vals[LA:LA + LB]) if x}
            W = {}
            for idx, x in enumerate(vals[LA + LB:]):
                if x:
                    if w_convention == "i*n3+k":
                        i, k = divmod(idx, n3)
                        W[k * n1 + i] = M.norm(x)
                    elif w_convention == "k*n1+i":
                        W[idx] = M.norm(x)
                    else:
                        raise ValueError(w_convention)
            terms.append((U, V, W))
    return tuple(dims), terms


def apply_symmetry(dims, terms, transpose, rotate):
    """rotate^rotate (transpose^transpose (scheme)), see mmlib.rotate/transpose."""
    cur = (tuple(dims), terms)
    for _ in range(transpose):
        cur = M.transpose(*cur)
    for _ in range(rotate):
        cur = M.rotate(*cur)
    return cur


def _read_base(ext, spec):
    """Read one base file as data, verify it exactly, apply its symmetry."""
    path = os.path.join(ext, *spec["base"].split("/"))
    if spec["loader"] == "json":
        cands = dict(M.load_candidates(path))
        if spec["convention"] not in cands:
            raise M.LoadError("%s: convention %s not offered by the parser" % (path, spec["convention"]))
        dims, terms = M.from_dense(cands[spec["convention"]])
    elif spec["loader"] == "txt":
        dims, terms = load_txt_scheme(path, tuple(spec["dims"]), spec["w_convention"])
    else:
        raise ValueError(spec["loader"])
    res = M.CHECK.check_scheme(M.to_dense(dims, terms))
    if not res["valid"]:
        raise M.LoadError("%s does not pass the exact check as read" % path)
    return apply_symmetry(dims, terms, spec["symmetry"]["transpose"], spec["symmetry"]["rotate"])


def load_component(ext, name, spec):
    """Component `name` (an inner format) from the mirror folder `ext`:
    kind "naive" = the naive scheme (a dimension is 1); kind "sum" = direct
    sum of the listed parts along the third dimension, then the symmetry;
    otherwise one base file.  Every base file is verified exactly as read;
    the result is brought to the inner format, put in canonical form and
    compared with the recorded canonical sha256.  Returns (dims, terms)."""
    target = tuple(int(x) for x in name.split("x"))
    kind = spec.get("kind", "base")
    if kind == "naive":
        dims, terms = M.naive(target)
    elif kind == "sum":
        parts = [_read_base(ext, p) for p in spec["parts"]]
        dims, terms = parts[0]
        for p in parts[1:]:
            dims, terms = M.direct_sum3((dims, terms), p)
        dims, terms = apply_symmetry(dims, terms, spec["symmetry"]["transpose"], spec["symmetry"]["rotate"])
    else:
        dims, terms = _read_base(ext, spec)
    if tuple(dims) != target:
        raise M.LoadError("component %s: the recorded symmetry gives format %s" % (name, dims))
    if len(terms) != spec["rank"]:
        raise M.LoadError("component %s: %d products, expected %d" % (name, len(terms), spec["rank"]))
    terms = canonical(terms)
    got = canonical_sha256(dims, terms)
    if got != spec["canonical_sha256"]:
        raise M.LoadError("component %s differs from the one the plan was built with "
                          "(canonical sha256 %s, expected %s)" % (name, got, spec["canonical_sha256"]))
    return dims, terms


# ----------------------------------------------------------- small matrices
def mat(rows):
    return [[Fraction(x) for x in r] for r in rows]


def matmul(A, B):
    if not A or not B:
        return [[] for _ in A]
    Bt = list(zip(*B))
    return [[sum((a * b for a, b in zip(row, col)), Fraction(0)) for col in Bt] for row in A]


def transpose_mat(A):
    return [list(r) for r in zip(*A)] if A else []


def inverse(A):
    """Exact inverse of a square matrix of Fractions (Gauss-Jordan)."""
    m = len(A)
    if any(len(r) != m for r in A):
        raise ValueError("inverse: matrix is not square")
    aug = [[Fraction(x) for x in A[r]] + [Fraction(int(r == c)) for c in range(m)] for r in range(m)]
    for c in range(m):
        p = next((r for r in range(c, m) if aug[r][c]), None)
        if p is None:
            raise ValueError("inverse: matrix is singular")
        aug[c], aug[p] = aug[p], aug[c]
        piv = aug[c][c]
        aug[c] = [x / piv for x in aug[c]]
        for r in range(m):
            if r != c and aug[r][c]:
                f = aug[r][c]
                aug[r] = [x - f * y for x, y in zip(aug[r], aug[c])]
    return [row[m:] for row in aug]


# ------------------------------------------------------------ recombination
def _blocks_from_packets(info):
    """(blocks, F) for a plan with packets: blocks[i] = (X_i, Y_i, groups),
    F[i][t] = X_i T Y_j^T for the factor T of outer term t on axis i."""
    W, n, L = info["width"], info["outer"], info["outer_terms"]
    maps = [[(mat(x), mat(y)) for x, y in axis] for axis in info["packets"]]
    blocks = []
    for i in range(3):
        X = [r for x, y in maps[i] for r in x]
        Y = [r for x, y in maps[i] for r in y]
        axes = []
        off = 0
        for x, y in maps[i]:
            k = len(x)
            prod = matmul(x, transpose_mat(y))
            if prod != [[Fraction(int(a == b)) for b in range(k)] for a in range(k)]:
                raise ValueError("packet on axis %d is not a pair with X Y^T = I" % i)
            axes.append(range(off, off + k))
            off += k
        if off != W[i]:
            raise ValueError("packets on axis %d cover %d rows, width is %d" % (i, off, W[i]))
        blocks.append((X, Y, axes))
    F = []
    for i in range(3):
        j = (i + 1) % 3
        Fi = []
        for t in L:
            T = [[Fraction(t[i][r * n[j] + c]) for c in range(n[j])] for r in range(n[i])]
            Fi.append(matmul(matmul(blocks[i][0], T), transpose_mat(blocks[j][1])))
        F.append(Fi)
    return blocks, F


def _blocks_from_params(info):
    """(blocks, F) for a plan with params (dual-basis extension of one axis,
    see the module docstring).  The groups are the consecutive blocks of
    the outer format; axis i has x full blocks and then u single extra
    coordinates.  F[i][t] is the factor of outer term t tiled over the full
    blocks; the entries of the extra coordinates come from the dual basis."""
    W, n, L, calls = info["width"], info["outer"], info["outer_terms"], info["calls"]
    _, _, i, _, x, u, _ = info["params"]
    if i not in (0, 1):
        raise ValueError("params: the extended axis must be 0 or 1")
    k = n[2]
    b = n[1 - i]
    if x * n[i] + u != W[i]:
        raise ValueError("params: axis %d has %d full blocks of %d and %d extra coordinates, width is %d"
                         % (i, x, n[i], u, W[i]))
    for axis in (1 - i, 2):
        if W[axis] % n[axis]:
            raise ValueError("params: width %d of axis %d is not a multiple of %d" % (W[axis], axis, n[axis]))
    blocks = []
    for axis, d in enumerate(n):
        full = W[axis] - (u if axis == i else 0)
        groups = [range(j, j + d) for j in range(0, full, d)]
        if axis == i:
            groups += [range(j, j + 1) for j in range(x * d, W[i])]
        blocks.append((None, None, groups))
    F = [[], [], []]
    for a, p, c in L:
        F[0].append([[Fraction(a[(r % n[0]) * n[1] + h % n[1]]) for h in range(W[1])] for r in range(W[0])])
        F[1].append([[Fraction(p[(r % n[1]) * k + l]) for l in range(k)] for r in range(W[1])])
        F[2].append([[Fraction(c[l * n[0] + r % n[0]]) for r in range(W[0])] for l in range(k)])
    if u == 0:
        return blocks, F
    # the calls that pay for the extra coordinates: inner format above x on axis i
    J = [t for _, g, _, _, _, N in calls if N[i] > x for t in g]
    if len(J) != b * k:
        raise ValueError("params: %d outer terms carry the extension, expected %d" % (len(J), b * k))
    R = transpose_mat(inverse([[Fraction(v) for v in L[t][1 + i]] for t in J]))
    vecs = dict(zip(J, R))

    def slices(t):
        v = vecs[t]
        return [v[l::k] if i == 0 else v[l * b:l * b + b] for l in range(k)]

    for _, g, _, _, _, N in calls:
        if N[i] <= x:
            continue
        common = next(row for row in slices(g[0]) if any(row))
        p = next(h for h, v in enumerate(common) if v)
        j = next(h for h, v in enumerate(L[g[0]][0]) if v)
        for t in g:
            scale = Fraction(L[t][0][j], L[g[0]][0][j])
            for h in range(x * n[i], W[i]):
                for l in range(W[1 - i]):
                    r, c = (h, l) if i == 0 else (l, h)
                    F[0][t][r][c] = scale * common[l % b]
                for l, row in enumerate(slices(t)):
                    val = row[p] / common[p]
                    if any(v != val * w for v, w in zip(row, common)):
                        raise ValueError("params: the dual forms of outer term %d are not proportional" % t)
                    if i == 0:
                        F[2][t][l][h] = val / scale
                    else:
                        F[1][t][h][l] = val / scale
    return blocks, F


def recombine(info, inner):
    """info: one plan of plans.json.  inner(N) -> (dims, terms) of the
    component for inner format N (sparse terms as in mmlib).  Returns the
    canonical scheme (sorted dims, sparse terms)."""
    W, n, L, calls = info["width"], info["outer"], info["outer_terms"], info["calls"]
    if "packets" in info:
        blocks, F = _blocks_from_packets(info)
    elif "params" in info:
        blocks, F = _blocks_from_params(info)
    else:
        raise ValueError("plan has neither packets nor params")
    terms = []
    for i, G, A, B, C, N in calls:
        j, k = (i + 1) % 3, (i + 2) % 3
        if min(N) == 0:
            continue

        def ratio(t):
            x, y = L[t][i], L[G[0]][i]
            l = next(a for a, v in enumerate(y) if v)
            if any(a * y[l] != b * x[l] for a, b in zip(x, y)):
                raise ValueError("outer terms %d and %d are not proportional on axis %d" % (t, G[0], i))
            return Fraction(x[l], y[l])

        def expand(axis, rows, cols, fn):
            J = (axis + 1) % 3
            E = []
            for a in rows:
                for b in cols:
                    t, u, v, q = fn(a, b)
                    E.append([(x * W[J] + y, q * F[axis][t][x][y])
                              for x in blocks[axis][2][u] for y in blocks[J][2][v] if F[axis][t][x][y]])
            return E
        E = [expand(i, A, B, lambda a, b: (G[0], a, b, 1)),
             expand(j, B, C, lambda b, c: (c[0], b, c[1], ratio(c[0]))),
             expand(k, C, A, lambda c, a: (c[0], c[1], a, 1))]
        dims, comp = inner(N)
        if tuple(dims) != tuple(N):
            raise ValueError("component for %s has format %s" % (N, dims))
        sizes = (len(A) * len(B), len(B) * len(C), len(C) * len(A))
        for term in comp:
            row = [None] * 3
            for l in range(3):
                z = (i + l) % 3
                vec = {}
                for idx_c, coeff in term[l].items():
                    if idx_c >= sizes[l]:
                        raise ValueError("component index out of range")
                    for idx, val in E[l][idx_c]:
                        vec[idx] = vec.get(idx, 0) + val * coeff
                row[z] = {a: M.norm(Fraction(v)) for a, v in vec.items() if v}
            if all(row):
                terms.append(tuple(row))
    # bring the plan's axis order to the sorted format (the submitter's rule)
    p = next(p for p in itertools.permutations(range(3)) if [W[t] for t in p] == sorted(W))
    out = []
    for r in terms:
        new = []
        for s in range(3):
            a, b = p[s], p[(s + 1) % 3]
            if b == (a + 1) % 3:
                new.append(r[a])
            else:                       # factor for the pair (b, a): transpose it
                d = {}
                for idx, x in r[b].items():
                    u_, v_ = divmod(idx, W[a])
                    d[v_ * W[b] + u_] = x
                new.append(d)
        out.append(tuple(new))
    dims = tuple(sorted(W))
    return dims, canonical(out)


def load_submission(sub_dir):
    with open(os.path.join(sub_dir, "plans.json")) as fh:
        plans = json.load(fh)
    with open(os.path.join(sub_dir, "components.json")) as fh:
        comps = json.load(fh)
    return plans, comps


def build(rec, ext):
    """Build the cell of a plan recipe {"op": "recombination", "submission":
    <folder under submissions/>, "plan": <key in plans.json>} from the base
    files in the mirror `ext`.  Returns (dims, terms)."""
    sub_dir = os.path.join(ROOT, "submissions", rec["submission"])
    plans, comps = load_submission(sub_dir)
    info = plans[rec["plan"]]
    cache = {}

    def inner(N):
        name = "x".join(str(x) for x in N)
        if name not in cache:
            cache[name] = load_component(ext, name, comps[name])
        return cache[name]
    return recombine(info, inner)


def leaves(rec):
    """[(source tag, base local path, sha256 or "")] of the base files of a
    recombination recipe, one per distinct base file."""
    sub_dir = os.path.join(ROOT, "submissions", rec["submission"])
    plans, comps = load_submission(sub_dir)
    info = plans[rec["plan"]]
    seen = {}
    for call in info["calls"]:
        N = call[5]
        if min(N) == 0:
            continue
        spec = comps["x".join(str(x) for x in N)]
        kind = spec.get("kind", "base")
        if kind == "naive":
            continue
        for b in (spec["parts"] if kind == "sum" else [spec]):
            seen[b["base"]] = (b["source"], b["base"], b.get("base_sha256", ""))
    return sorted(seen.values(), key=lambda x: x[1])


def components_used(rec):
    """[(inner format name, rank)] of the components a plan uses, sorted."""
    sub_dir = os.path.join(ROOT, "submissions", rec["submission"])
    plans, comps = load_submission(sub_dir)
    names = sorted({"x".join(str(x) for x in c[5]) for c in plans[rec["plan"]]["calls"] if min(c[5]) > 0},
                   key=lambda s: [int(x) for x in s.split("x")])
    return [(n, comps[n]["rank"]) for n in names]
