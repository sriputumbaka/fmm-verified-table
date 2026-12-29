"""Shared helpers: loaders for the public scheme formats (data only, no code
from the sources is executed), in-memory sparse schemes, and the exact
transformations used by the closure (permutation, direct sum, Kronecker).

In-memory scheme: (dims, terms) with dims=(n1,n2,n3) and terms a list of
(U, V, W), each a dict {index: coef} in the full-format index convention
  U: a = i*n2+j   V: b = j*n3+k   W: c = k*n1+i
coef is an int or a Fraction (never 0).
"""
import gzip
import hashlib
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import check as CHECK  # noqa: E402

parse_entry = CHECK.parse_entry


class LoadError(Exception):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_content(path):
    """sha256 of the content of a file, after gunzip when it is a gzip file.
    Scheme files are identified by this value, so it does not depend on the
    compressor."""
    return hashlib.sha256(CHECK.read_bytes(path)).hexdigest()


def norm(x):
    """Fraction/int -> int when integral."""
    if isinstance(x, Fraction):
        return x.numerator if x.denominator == 1 else x
    return x


# ---------------------------------------------------------------- dense I/O
def to_dense(dims, terms):
    n1, n2, n3 = dims
    LA, LB, LC = n1 * n2, n2 * n3, n3 * n1

    def row(dct, L):
        r = [0] * L
        for i, x in dct.items():
            if isinstance(x, Fraction):
                r[i] = x.numerator if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)
            else:
                r[i] = x
        return r
    return {
        "n": [n1, n2, n3], "m": len(terms), "z2": False,
        "u": [row(t[0], LA) for t in terms],
        "v": [row(t[1], LB) for t in terms],
        "w": [row(t[2], LC) for t in terms],
    }


def dump_dense(d, path, extra=None):
    """Write full-format JSON, one row per line (gzip-compressed, with no
    time stamp or file name in the header, when path ends in .gz)."""
    out = ['{"n":%s,"m":%d,"z2":false' % (json.dumps(d["n"], separators=(",", ":")), d["m"])]
    if extra:
        for k, v in extra.items():
            out.append(',%s:%s' % (json.dumps(k), json.dumps(v, ensure_ascii=True)))
    for key in ("u", "v", "w"):
        out.append(',\n"%s":[\n' % key)
        out.append(",\n".join(json.dumps(r, separators=(",", ":")) for r in d[key]))
        out.append("\n]")
    out.append("}\n")
    data = "".join(out).encode("ascii")
    tmp = path + ".tmp"
    with open(tmp, "wb") as fh:
        if path.endswith(".gz"):
            with gzip.GzipFile(filename="", mode="wb", fileobj=fh, mtime=0, compresslevel=9) as gz:
                gz.write(data)
        else:
            fh.write(data)
    os.replace(tmp, path)


def from_dense(d):
    def rows(mat):
        res = []
        for r in mat:
            dct = {}
            for i, x in enumerate(r):
                if x == 0 and not isinstance(x, bool):
                    continue
                f = x if (isinstance(x, int) and not isinstance(x, bool)) else norm(parse_entry(x))
                if f != 0:
                    dct[i] = f
            res.append(dct)
        return res
    U, V, W = rows(d["u"]), rows(d["v"]), rows(d["w"])
    return tuple(d["n"]), list(zip(U, V, W))


# ------------------------------------------------------------- pair -> full
def pairs_to_terms(dims, pterms, c_is_ik=True):
    """pterms: list of (A{(i,j)}, B{(j,k)}, C{(p,q)}); C keyed (i,k) if
    c_is_ik else (k,i)."""
    n1, n2, n3 = dims
    terms = []
    for A, B, C in pterms:
        U = {}
        for (i, j), x in A.items():
            if not (0 <= i < n1 and 0 <= j < n2):
                raise LoadError("A index out of range")
            U[i * n2 + j] = x
        V = {}
        for (j, k), x in B.items():
            if not (0 <= j < n2 and 0 <= k < n3):
                raise LoadError("B index out of range")
            V[j * n3 + k] = x
        W = {}
        for (p, q), x in C.items():
            i, k = (p, q) if c_is_ik else (q, p)
            if not (0 <= i < n1 and 0 <= k < n3):
                raise LoadError("C index out of range")
            W[k * n1 + i] = x
        terms.append((U, V, W))
    return terms


# ------------------------------------------------------------------ loaders
def _load_json_candidates(path):
    d = CHECK.load_json(path)
    if not isinstance(d, dict):
        raise LoadError("json: top level not an object")
    keys = set(d.keys())
    if d.get("scheme_type") in ("stub", "non_bilinear"):
        raise LoadError("skip: scheme_type=%s (no bilinear coefficient matrices in file)" % d.get("scheme_type"))
    if d.get("complex") is True:
        raise LoadError("skip: complex coefficients (not a scheme over Q)")
    if {"n", "m", "u_sparse", "v_sparse", "w_sparse"} <= keys:
        return _ic_sparse_candidates(d)
    if ("u_fresh" in keys or "v_fresh" in keys or "w_fresh" in keys) and {"n", "m", "u", "v", "w"} <= keys:
        return [("json-reduced", _expand_reduced(d))]
    if {"n", "m", "u", "v", "w"} <= keys:
        if d["u"] and d["u"][0] and isinstance(d["u"][0][0], dict):
            return [("json-sparse", _sparse_json(d))]
        return [("json-full", d), ("json-full-w[i*n3+k]", _w_transposed(d))]
    if {"n", "m", "u_sparse", "v_sparse", "w_sparse"} <= keys:
        return _ic_sparse_candidates(d)
    if {"dimension", "rank", "u", "v", "w"} <= keys:
        dd = {"n": d["dimension"], "m": d["rank"], "u": d["u"], "v": d["v"], "w": d["w"]}
        if "z2" in d:
            dd["z2"] = d["z2"]
        return [("json-dimension-rank", dd)]
    raise LoadError("skip: json without recognised scheme keys %s" % sorted(keys)[:8])


class _Lazy(dict):
    pass


def _w_transposed(d):
    """Same scheme with the w columns read as i*n3+k instead of k*n1+i."""
    n1, n2, n3 = d["n"]
    out = {k: v for k, v in d.items() if k != "w"}
    wt = []
    for row in d["w"]:
        if not isinstance(row, list) or len(row) != n1 * n3:
            return {"n": d["n"], "m": d["m"], "u": d["u"], "v": d["v"], "w": d["w"]}
        r2 = [0] * (n3 * n1)
        for idx, x in enumerate(row):
            i, k = divmod(idx, n3)
            r2[k * n1 + i] = x
        wt.append(r2)
    out["w"] = wt
    return out


def _ic_sparse_candidates(d):
    """{"u_sparse": {"<row>": {"i": [indices], "c": [coefs]}}, ...}; the C
    index convention is not assumed: both k*n1+i and i*n3+k are offered."""
    n1, n2, n3 = d["n"]
    m = d["m"]
    L = {"u": n1 * n2, "v": n2 * n3, "w": n3 * n1}
    mats = {}
    for key in ("u", "v", "w"):
        sp = d[key + "_sparse"]
        rows = [[0] * L[key] for _ in range(m)]
        items = sp.items() if isinstance(sp, dict) else enumerate(sp)
        for r, e in items:
            r = int(r)
            if not isinstance(e, dict):
                raise LoadError("sparse: row is not an object")
            if "i" in e and "c" in e:
                if len(e["i"]) != len(e["c"]):
                    raise LoadError("sparse: i/c length mismatch")
                pairs = zip(e["i"], e["c"])
            else:                       # {"<index>": coef, ...}
                pairs = [(int(i), c) for i, c in e.items()]
            for i, c in pairs:
                if not (0 <= i < L[key]):
                    raise LoadError("sparse: index out of range")
                rows[r][i] = c
        mats[key] = rows
    a = {"n": d["n"], "m": m, "u": mats["u"], "v": mats["v"], "w": mats["w"]}
    wt = []
    for row in mats["w"]:
        r2 = [0] * (n3 * n1)
        for idx, x in enumerate(row):
            if x != 0:
                i, k = divmod(idx, n3)
                r2[k * n1 + i] = x
        wt.append(r2)
    b = {"n": d["n"], "m": m, "u": mats["u"], "v": mats["v"], "w": wt}
    return [("json-ic-sparse-w[k*n1+i]", a), ("json-ic-sparse-w[i*n3+k]", b)]


def _sparse_json(d):
    n1, n2, n3 = d["n"]
    L = {"u": n1 * n2, "v": n2 * n3, "w": n3 * n1}
    out = {"n": d["n"], "m": d["m"], "z2": d.get("z2", False)}
    for key in ("u", "v", "w"):
        rows = []
        for r in d[key]:
            row = [0] * L[key]
            for e in r:
                row[e["index"]] = e["value"]
            rows.append(row)
        out[key] = rows
    return out


def _expand_reduced(d):
    """Addition-reduced format (see the source README): X_fresh[t] defines
    variable (base + t) as a sparse linear form in original and fresh
    variables.  u, v: m rows over A / B entries (base n1*n2 / n2*n3).
    w: n3*n1 rows (one per output entry) over the m products (base m).
    Expand to the dense full format."""
    n1, n2, n3 = d["n"]
    m = d["m"]
    out = {"n": d["n"], "m": m, "z2": d.get("z2", False)}

    def expander(fresh, base):
        memo = {}
        busy = set()

        def var(t):
            if t in memo:
                return memo[t]
            if t in busy or t >= len(fresh):
                raise LoadError("reduced: cyclic or missing fresh variable")
            busy.add(t)
            memo[t] = res = expand(fresh[t])
            busy.discard(t)
            return res

        def expand(entries):
            acc = {}
            for e in entries:
                idx = e["index"]
                val = norm(parse_entry(e["value"]))
                if idx < base:
                    acc[idx] = acc.get(idx, 0) + val
                else:
                    for i2, x2 in var(idx - base).items():
                        acc[i2] = acc.get(i2, 0) + val * x2
            return {i: norm(x) for i, x in acc.items() if x != 0}
        return expand

    def enc(x):
        return x if isinstance(x, int) else "%d/%d" % (x.numerator, x.denominator)
    import sys as _sys
    _sys.setrecursionlimit(max(_sys.getrecursionlimit(), 20000))
    for key, base in (("u", n1 * n2), ("v", n2 * n3)):
        expand = expander(d.get(key + "_fresh", []), base)
        if len(d[key]) != m:
            raise LoadError("reduced: %s does not have m rows" % key)
        rows = []
        for r in d[key]:
            row = [0] * base
            for i, x in expand(r).items():
                row[i] = enc(x)
            rows.append(row)
        out[key] = rows
    expand = expander(d.get("w_fresh", []), m)
    if len(d["w"]) != n3 * n1:
        raise LoadError("reduced: w does not have n3*n1 rows")
    rows = [[0] * (n3 * n1) for _ in range(m)]
    for c, r in enumerate(d["w"]):
        for i, x in expand(r).items():
            rows[i][c] = enc(x)
    out["w"] = rows
    return out


_M_OK = re.compile(r"^[\s\d{},/\-]*$")


def _mat_pairs(M):
    d = {}
    for i, row in enumerate(M):
        for j, x in enumerate(row):
            f = norm(parse_entry(x))
            if f != 0:
                d[(i, j)] = f
    return d


def _shape(M):
    if not isinstance(M, list) or not M or not all(isinstance(r, list) for r in M):
        raise LoadError("matrix expected")
    c = len(M[0])
    if c == 0 or any(len(r) != c for r in M):
        raise LoadError("ragged matrix")
    return len(M), c


def _triads_candidates(triads, tag):
    """triads: list of [A, B, C] nested-list matrices."""
    if not triads:
        raise LoadError("no terms")
    for t in triads:
        if not isinstance(t, list) or len(t) != 3:
            raise LoadError("term is not a triple of matrices")
    sa, sb, sc = _shape(triads[0][0]), _shape(triads[0][1]), _shape(triads[0][2])
    for t in triads:
        if (_shape(t[0]), _shape(t[1]), _shape(t[2])) != (sa, sb, sc):
            raise LoadError("inconsistent matrix shapes")
    n1, n2 = sa
    if sb[0] != n2:
        raise LoadError("A/B shapes incompatible")
    n3 = sb[1]
    pterms = [(_mat_pairs(t[0]), _mat_pairs(t[1]), _mat_pairs(t[2])) for t in triads]
    cands = []
    if sc == (n1, n3):
        cands.append((tag + "-C[i][k]", to_dense((n1, n2, n3), pairs_to_terms((n1, n2, n3), pterms, True))))
    if sc == (n3, n1):
        cands.append((tag + "-C[k][i]", to_dense((n1, n2, n3), pairs_to_terms((n1, n2, n3), pterms, False))))
    if not cands:
        raise LoadError("C shape %s incompatible with %dx%dx%d" % (sc, n1, n2, n3))
    return cands


def _load_m_candidates(path):
    with open(path) as fh:
        s = fh.read()
    if not _M_OK.match(s):
        raise LoadError(".m: unexpected characters")
    s = re.sub(r"-?\d+\s*/\s*\d+", lambda mo: '"%s"' % mo.group(0).replace(" ", ""), s)
    s = s.replace("{", "[").replace("}", "]")
    try:
        triads = json.loads(s)
    except ValueError as e:
        raise LoadError(".m: %s" % e)
    return _triads_candidates(triads, "m")


_MPL_MAT = re.compile(r"Matrix\(\s*(\d+)\s*,\s*(\d+)\s*,\s*\[\[([\d\s,\[\]/+\-*()]*)\]\]\s*\)")
_MPL_TOK = re.compile(r"\d+|\*\*|[+\-*/()]")
_MPL_PLAIN = re.compile(r"^-?\d+$")


def _mpl_entry(tok):
    """Entry of a Lille tensor matrix: an integer, or a small arithmetic
    expression over integers with + - * / and parentheses (e.g. '-0+1',
    '-(1*1-0*1)', '1/8').  Evaluated exactly with Fractions by a tiny
    recursive-descent parser; nothing is executed.
      expr  = term (('+'|'-') term)*
      term  = unary (('*'|'/') unary)*
      unary = ('+'|'-')* (integer | '(' expr ')') ['**' integer]"""
    tok = tok.strip()
    if _MPL_PLAIN.match(tok):
        return int(tok)
    toks = _MPL_TOK.findall(tok)
    if "".join(toks) != "".join(tok.split()) or len(toks) > 100000:
        raise LoadError(".mpl: bad entry %r" % tok[:30])
    pos = [0]

    def bad():
        raise LoadError(".mpl: bad entry %r" % tok[:30])

    def unary():
        sign = 1
        while pos[0] < len(toks) and toks[pos[0]] in "+-":
            if toks[pos[0]] == "-":
                sign = -sign
            pos[0] += 1
        if pos[0] >= len(toks):
            bad()
        t = toks[pos[0]]
        if t == "(":
            pos[0] += 1
            v = expr()
            if pos[0] >= len(toks) or toks[pos[0]] != ")":
                bad()
            pos[0] += 1
        elif t.isdigit():
            v = Fraction(int(t))
            pos[0] += 1
        else:
            bad()
        if pos[0] < len(toks) and toks[pos[0]] == "**":
            # Maple precedence: -a**n = -(a**n); exponent: a small plain integer
            if pos[0] + 1 >= len(toks) or not toks[pos[0] + 1].isdigit() or int(toks[pos[0] + 1]) > 64:
                bad()
            v = v ** int(toks[pos[0] + 1])
            pos[0] += 2
        return sign * v

    def term():
        v = unary()
        while pos[0] < len(toks) and toks[pos[0]] in "*/":
            op = toks[pos[0]]
            pos[0] += 1
            w = unary()
            if op == "*":
                v *= w
            else:
                if w == 0:
                    raise LoadError(".mpl: division by zero")
                v /= w
        return v

    def expr():
        tot = term()
        while pos[0] < len(toks) and toks[pos[0]] in "+-":
            op = toks[pos[0]]
            pos[0] += 1
            w = term()
            tot = tot + w if op == "+" else tot - w
        return tot

    tot = expr()
    if pos[0] != len(toks):
        bad()
    tot = norm(tot)
    return tot if isinstance(tot, int) else "%d/%d" % (tot.numerator, tot.denominator)


def _load_mpl_candidates(path):
    with open(path) as fh:
        s = fh.read()
    pos = s.find("TriadSet(")
    if pos < 0:
        raise LoadError(".mpl: no TriadSet")
    end = s.find("\n", pos)
    body = s[pos:end if end > 0 else len(s)]
    parts = body.split("Triad([")[1:]
    triads = []
    for part in parts:
        mats = _MPL_MAT.findall(part)
        if len(mats) != 3:
            raise LoadError(".mpl: triad without 3 matrices")
        tri = []
        for r, c, txt in mats:
            M = [[_mpl_entry(t) for t in row.split(",")] for row in txt.split("],[")]
            if _shape(M) != (int(r), int(c)):
                raise LoadError(".mpl: shape mismatch")
            tri.append(M)
        triads.append(tri)
    return _triads_candidates(triads, "mpl")


_EXP_TERM = re.compile(r"([+-]?)\s*(?:(\d+(?:/\d+)?)\s*\*?\s*)?([abc])(\d)(\d)(?:\s*/\s*(\d+))?")


def _split_factors(line):
    facs, depth, cur = [], 0, []
    for ch in line:
        if ch == "(":
            if depth == 0 and "".join(cur).strip():
                facs.append("".join(cur)); cur = []
            depth += 1
            if depth == 1:
                continue
        elif ch == ")":
            depth -= 1
            if depth == 0:
                facs.append("".join(cur)); cur = []
                continue
            if depth < 0:
                raise LoadError(".exp: unbalanced parentheses")
        elif ch == "*" and depth == 0:
            if "".join(cur).strip():
                facs.append("".join(cur))
            cur = []
            continue
        cur.append(ch)
    if depth != 0:
        raise LoadError(".exp: unbalanced parentheses")
    if "".join(cur).strip():
        facs.append("".join(cur))
    return [f.strip() for f in facs]


def _lin(expr, letter):
    d = {}
    pos = 0
    expr = expr.strip()
    while pos < len(expr):
        mo = _EXP_TERM.match(expr, pos)
        if not mo or mo.end() == pos:
            raise LoadError(".exp: cannot parse %r" % expr[pos:pos + 30])
        sign, coef, let, i, j, div = mo.groups()
        if let != letter:
            raise LoadError(".exp: variable %s in %s-factor" % (let, letter))
        x = Fraction(coef) if coef else Fraction(1)
        if div:
            x /= int(div)
        if sign == "-":
            x = -x
        key = (int(i) - 1, int(j) - 1)
        d[key] = d.get(key, 0) + x
        pos = mo.end()
        while pos < len(expr) and expr[pos].isspace():
            pos += 1
    return {k: norm(v) for k, v in d.items() if v != 0}


def _lin_grouped(expr):
    groups = {"a": {}, "b": {}, "c": {}}
    order = []
    pos = 0
    expr = expr.strip()
    while pos < len(expr):
        mo = _EXP_TERM.match(expr, pos)
        if not mo or mo.end() == pos:
            raise LoadError(".exp: cannot parse %r" % expr[pos:pos + 30])
        sign, coef, let, i, j, div = mo.groups()
        if not order or order[-1] != let:
            order.append(let)
        x = Fraction(coef) if coef else Fraction(1)
        if div:
            x /= int(div)
        if sign == "-":
            x = -x
        key = (int(i) - 1, int(j) - 1)
        groups[let][key] = groups[let].get(key, 0) + x
        pos = mo.end()
        while pos < len(expr) and expr[pos].isspace():
            pos += 1
    if order != ["a", "b", "c"]:
        raise LoadError(".exp: factors not in a, b, c order")
    return tuple({k: norm(v) for k, v in groups[l].items() if v != 0} for l in "abc")


def _load_exp_candidates(path):
    pterms = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                facs = _split_factors(line)
                if len(facs) != 3:
                    raise LoadError(".exp: line with %d factors" % len(facs))
                pterms.append((_lin(facs[0], "a"), _lin(facs[1], "b"), _lin(facs[2], "c")))
            except LoadError:
                # tolerant fallback for mis-parenthesised lines: drop the
                # parentheses and group consecutive terms by variable letter
                pterms.append(_lin_grouped(line.replace("(", " ").replace(")", " ")))
    if not pterms:
        raise LoadError(".exp: empty")
    n1 = 1 + max(i for t in pterms for (i, j) in t[0])
    n2 = 1 + max(max(j for t in pterms for (i, j) in t[0]), max(j for t in pterms for (j, k) in t[1]))
    n3 = 1 + max(k for t in pterms for (j, k) in t[1])
    cp = 1 + max(p for t in pterms for (p, q) in t[2])
    cq = 1 + max(q for t in pterms for (p, q) in t[2])
    cands = []
    dims = (n1, n2, n3)
    if cp <= n1 and cq <= n3:
        cands.append(("exp-c[i][k]", to_dense(dims, pairs_to_terms(dims, pterms, True))))
    if cp <= n3 and cq <= n1:
        cands.append(("exp-c[k][i]", to_dense(dims, pairs_to_terms(dims, pterms, False))))
    if not cands:
        raise LoadError(".exp: c indices incompatible")
    return cands


def load_candidates(path):
    """Return a list of (convention_tag, dense_dict) interpretations."""
    low = path.lower()
    if low.endswith(".gz"):
        low = low[:-3]
    if low.endswith(".json"):
        return _load_json_candidates(path)
    if low.endswith(".mpl"):
        return _load_mpl_candidates(path)
    if low.endswith(".m"):
        return _load_m_candidates(path)
    if low.endswith(".exp"):
        return _load_exp_candidates(path)
    raise LoadError("unsupported extension")


def load_verified(path, convention=None):
    """Load a scheme, verify exactly, return (tag, dense, result) for the
    first interpretation that verifies; raise LoadError otherwise."""
    last = None
    for tag, dense in load_candidates(path):
        if convention and tag != convention:
            continue
        res = CHECK.check_scheme(dense)
        last = (tag, res)
        if res["valid"]:
            return tag, dense, res
    raise LoadError("no interpretation verifies (last: %s)" % (last,))


# ---------------------------------------------------------- transformations
def rotate(dims, terms):
    """<n1,n2,n3> -> <n2,n3,n1>."""
    n1, n2, n3 = dims
    return (n2, n3, n1), [(V, W, U) for (U, V, W) in terms]


def transpose(dims, terms):
    """<n1,n2,n3> -> <n3,n2,n1> via (AB)^T = B^T A^T."""
    n1, n2, n3 = dims
    out = []
    for U, V, W in terms:
        U2 = {}
        for b, x in V.items():          # old B[j][k] -> new A[k][j]
            j, k = divmod(b, n3)
            U2[k * n2 + j] = x
        V2 = {}
        for a, x in U.items():          # old A[i][j] -> new B[j][i]
            i, j = divmod(a, n2)
            V2[j * n1 + i] = x
        W2 = {}
        for c, x in W.items():          # old C[i][k] (idx k*n1+i) -> new C[k][i] (idx i*n3+k)
            k, i = divmod(c, n1)
            W2[i * n3 + k] = x
        out.append((U2, V2, W2))
    return (n3, n2, n1), out


def permute_to(dims, terms, target):
    """Apply one of the 6 symmetries so that dims == target."""
    target = tuple(target)
    cur = (tuple(dims), terms)
    for _ in range(2):
        for _ in range(3):
            if cur[0] == target:
                return cur
            cur = rotate(*cur)
        cur = transpose(*cur)
    raise ValueError("format %s is not a permutation of %s" % (dims, target))


def direct_sum3(s1, s2):
    """<n1,n2,p1> + <n1,n2,p2> -> <n1,n2,p1+p2> (B and C split by columns)."""
    (n1, n2, p1), t1 = s1
    (m1, m2, p2), t2 = s2
    if (n1, n2) != (m1, m2):
        raise ValueError("direct sum: incompatible formats")
    p = p1 + p2
    out = []
    for U, V, W in t1:
        V2 = {}
        for b, x in V.items():
            j, k = divmod(b, p1)
            V2[j * p + k] = x
        out.append((U, V2, W))          # W index k*n1+i unchanged
    for U, V, W in t2:
        V2 = {}
        for b, x in V.items():
            j, k = divmod(b, p2)
            V2[j * p + k + p1] = x
        W2 = {c + p1 * n1: x for c, x in W.items()}
        out.append((U, V2, W2))
    return (n1, n2, p), out


def kron(s1, s2):
    """<n1,n2,n3> (x) <m1,m2,m3> -> <n1m1, n2m2, n3m3>."""
    (n1, n2, n3), t1 = s1
    (m1, m2, m3), t2 = s2
    N1, N2, N3 = n1 * m1, n2 * m2, n3 * m3

    def remap(d1, d2, c1, c2, r2, Ncol):
        # index (x1*c1 + y1), (x2*c2 + y2) -> (x1*r2+x2)*Ncol + (y1*c2+y2)
        out = {}
        for a1, x in d1.items():
            x1, y1 = divmod(a1, c1)
            for a2, y in d2.items():
                x2, y2 = divmod(a2, c2)
                out[(x1 * r2 + x2) * Ncol + (y1 * c2 + y2)] = x * y
        return out
    out = []
    for U1, V1, W1 in t1:
        for U2, V2, W2 in t2:
            out.append((remap(U1, U2, n2, m2, m1, N2),      # A: rows n1/m1, cols n2/m2
                        remap(V1, V2, n3, m3, m2, N3),      # B: rows n2/m2, cols n3/m3
                        remap(W1, W2, n1, m1, m3, N1)))     # C^T: rows n3/m3, cols n1/m1
    return (N1, N2, N3), out


def naive(dims):
    n1, n2, n3 = dims
    terms = []
    for i in range(n1):
        for j in range(n2):
            for k in range(n3):
                terms.append(({i * n2 + j: 1}, {j * n3 + k: 1}, {k * n1 + i: 1}))
    return tuple(dims), terms


def ring_of(terms):
    cls = 0
    for t in terms:
        for d in t:
            for x in d.values():
                if isinstance(x, Fraction) and x.denominator != 1:
                    return "Q"
                if x > 1 or x < -1:
                    cls = 1
    return ("ZT", "Z")[cls]


# ------------------------------------------- Strassen 2x2x2 outer block recipe
# Strassen's seven products on a 2x2 block partition.  Block indices 0/1.
# (U over A blocks (I,J), V over B blocks (J,K), W over C blocks (I,K)).
STRASSEN = [
    ({(0, 0): 1, (1, 1): 1}, {(0, 0): 1, (1, 1): 1}, {(0, 0): 1, (1, 1): 1}),
    ({(1, 0): 1, (1, 1): 1}, {(0, 0): 1}, {(1, 0): 1, (1, 1): -1}),
    ({(0, 0): 1}, {(0, 1): 1, (1, 1): -1}, {(0, 1): 1, (1, 1): 1}),
    ({(1, 1): 1}, {(1, 0): 1, (0, 0): -1}, {(0, 0): 1, (1, 0): 1}),
    ({(0, 0): 1, (0, 1): 1}, {(1, 1): 1}, {(0, 0): -1, (0, 1): 1}),
    ({(1, 0): 1, (0, 0): -1}, {(0, 0): 1, (0, 1): 1}, {(1, 1): 1}),
    ({(0, 1): 1, (1, 1): -1}, {(1, 0): 1, (1, 1): 1}, {(0, 0): 1}),
]


def strassen_part_dims(a, b, c):
    """Formats of the seven inner products when <a0+a1, b0+b1, c0+c1> is cut
    into 2x2 blocks of unequal sizes and smaller blocks are zero-padded.
    Product r multiplies X = sum u_IJ A_IJ by Y = sum v_JK B_JK and is added
    to the blocks C_IK in the support of W.  Rows of X beyond the largest
    a_I used are zero, and rows of X*Y beyond the largest a_I written are not
    needed; likewise for the inner and the column dimension."""
    out = []
    for U, V, W in STRASSEN:
        ra = min(max(a[I] for I, _ in U), max(a[I] for I, _ in W))
        rb = min(max(b[J] for _, J in U), max(b[J] for J, _ in V))
        rc = min(max(c[K] for _, K in V), max(c[K] for _, K in W))
        out.append((ra, rb, rc))
    return out


def strassen_blocks(a, b, c, parts):
    """Assemble <a0+a1, b0+b1, c0+c1> from seven schemes parts[r] whose
    formats are strassen_part_dims(a, b, c)[r]."""
    n1, n2, n3 = a[0] + a[1], b[0] + b[1], c[0] + c[1]
    offa, offb, offc = (0, a[0]), (0, b[0]), (0, c[0])
    need = strassen_part_dims(a, b, c)
    out = []
    for r, (SU, SV, SW) in enumerate(STRASSEN):
        (ra, rb, rc), terms = parts[r]
        if (ra, rb, rc) != need[r]:
            raise ValueError("strassen: part %d has format %s, need %s" % (r, (ra, rb, rc), need[r]))
        for U, V, W in terms:
            U2 = {}
            for idx, x in U.items():
                xr, y = divmod(idx, rb)
                for (I, J), s in SU.items():
                    if xr < a[I] and y < b[J]:
                        k2 = (offa[I] + xr) * n2 + offb[J] + y
                        U2[k2] = U2.get(k2, 0) + s * x
            V2 = {}
            for idx, x in V.items():
                y, z = divmod(idx, rc)
                for (J, K), s in SV.items():
                    if y < b[J] and z < c[K]:
                        k2 = (offb[J] + y) * n3 + offc[K] + z
                        V2[k2] = V2.get(k2, 0) + s * x
            W2 = {}
            for idx, x in W.items():
                z, xr = divmod(idx, ra)
                for (I, K), s in SW.items():
                    if xr < a[I] and z < c[K]:
                        k2 = (offc[K] + z) * n1 + offa[I] + xr
                        W2[k2] = W2.get(k2, 0) + s * x
            U2 = {k: v for k, v in U2.items() if v != 0}
            V2 = {k: v for k, v in V2.items() if v != 0}
            W2 = {k: v for k, v in W2.items() if v != 0}
            out.append((U2, V2, W2))
    return (n1, n2, n3), out
