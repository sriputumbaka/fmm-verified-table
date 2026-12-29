#!/usr/bin/env python3
"""Exact checker for matrix multiplication schemes in the "full format".

File format (JSON):
  n  : [n1, n2, n3]         A is n1 x n2, B is n2 x n3, C = A*B is n1 x n3
  m  : rank (number of products)
  u  : m rows of length n1*n2, coefficient of A[i][j] at column i*n2+j
  v  : m rows of length n2*n3, coefficient of B[j][k] at column j*n3+k
  w  : m rows of length n3*n1, coefficient of C[i][k] at column k*n1+i
  entries: JSON integers, or strings "p/q" / "p" for rationals.

The scheme is valid iff, for every (a, b, c),
  sum_r u[r][a] * v[r][b] * w[r][c] == 1 if (a,b,c) = (i*n2+j, j*n3+k, k*n1+i)
                                       0 otherwise.
All arithmetic is exact: every matrix is scaled by its own common denominator
to Python integers (arbitrary precision) and the identity is checked as
  sum_r U[r][a] V[r][b] W[r][c] == Du*Dv*Dw * T[a][b][c].
Every one of the (n1*n2)*(n2*n3)*(n3*n1) coefficients is compared.

Two exact evaluation modes compute the same sums: "reference" is the plain
triple loop; "packed" stores the c-index in one big integer per product (the
proof that this loses nothing is in _compare_packed).  Default: reference
when it is cheap, packed for dense schemes.  Force one with --reference or
--packed.

Usage:  python3 -I check.py [--reference|--packed] file.json[.gz] [more files ...]
        python3 -I check.py --list files.txt      (one path per line)
Gzip-compressed files (.json.gz) are read transparently.
Exit status 0 iff every file is VALID.
Only the Python standard library is used.
"""
import gzip
import json
import sys
from fractions import Fraction
from math import lcm


class SchemeError(Exception):
    pass


def parse_entry(x):
    """Return a Fraction for a JSON entry; ints and 'p/q' strings only."""
    if isinstance(x, bool):
        raise SchemeError("boolean entry")
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, str):
        s = x.strip()
        num, sep, den = s.partition("/")
        try:
            p = int(num)
            q = int(den) if sep else 1
        except ValueError:
            raise SchemeError("bad entry %r" % (x,))
        if q == 0:
            raise SchemeError("zero denominator")
        return Fraction(p, q)
    if isinstance(x, float):
        if x == int(x) and abs(x) < 2 ** 53:
            return Fraction(int(x))
        raise SchemeError("non-integral float entry %r" % (x,))
    raise SchemeError("bad entry type %r" % (type(x),))


def _sparse_int_rows(mat, length, name):
    """Parse a dense matrix -> (list of sparse integer rows, common denom,
    ring class 0/1/2 for ZT/Z/Q)."""
    rows = []
    den = 1
    cls = 0
    for r, row in enumerate(mat):
        if not isinstance(row, list) or len(row) != length:
            raise SchemeError("%s row %d has wrong length" % (name, r))
        sp = []
        for idx, x in enumerate(row):
            if x == 0 and not isinstance(x, bool):
                continue
            if isinstance(x, int) and not isinstance(x, bool):
                f = x
                if cls == 0 and (x > 1 or x < -1):
                    cls = 1
            else:
                f = parse_entry(x)
                if f == 0:
                    continue
                if f.denominator == 1:
                    f = f.numerator
                    if cls == 0 and (f > 1 or f < -1):
                        cls = 1
                else:
                    cls = 2
                    den = lcm(den, f.denominator)
            sp.append((idx, f))
        rows.append(sp)
    if den != 1:
        rows = [[(i, int(f * den)) for i, f in sp] for sp in rows]
    return rows, den, cls


RING = ("ZT", "Z", "Q")


def check_scheme(d, mode="auto"):
    """Exactly verify a parsed full-format scheme dict.

    mode: "reference" (definitional triple loop), "packed" (same sums with
    the third index packed into big integers, see _compare_packed), or
    "auto" (reference when cheap, packed otherwise).  Both are exact.
    Returns a dict with keys: valid, n, m, ring, checked, mismatches,
    zero_rows, mode.  Raises SchemeError on malformed input."""
    if not isinstance(d, dict):
        raise SchemeError("top level is not an object")
    for key in ("n", "m", "u", "v", "w"):
        if key not in d:
            raise SchemeError("missing key %r" % key)
    n = d["n"]
    if (not isinstance(n, list) or len(n) != 3
            or not all(isinstance(x, int) and not isinstance(x, bool) and x >= 1 for x in n)):
        raise SchemeError("bad n")
    n1, n2, n3 = n
    m = d["m"]
    if not isinstance(m, int) or isinstance(m, bool) or m < 1:
        raise SchemeError("bad m")
    for key in ("u", "v", "w"):
        if not isinstance(d[key], list) or len(d[key]) != m:
            raise SchemeError("%s does not have m rows" % key)
    LA, LB, LC = n1 * n2, n2 * n3, n3 * n1
    U, Du, cu = _sparse_int_rows(d["u"], LA, "u")
    V, Dv, cv = _sparse_int_rows(d["v"], LB, "v")
    W, Dw, cw = _sparse_int_rows(d["w"], LC, "w")
    scale = Du * Dv * Dw
    zero_rows = sum(1 for r in range(m) if not (U[r] and V[r] and W[r]))

    # group products by the A-coefficient index a
    by_a = [[] for _ in range(LA)]
    for r in range(m):
        if V[r] and W[r]:
            for a, x in U[r]:
                by_a[a].append((r, x))

    if mode == "auto":
        cost = sum(len(U[r]) * len(V[r]) * len(W[r]) for r in range(m))
        mode = "reference" if cost <= AUTO_REFERENCE_LIMIT else "packed"
    if mode == "reference":
        mismatches = _compare_reference(n1, n2, n3, V, W, by_a, scale)
    elif mode == "packed":
        mismatches = _compare_packed(n1, n2, n3, U, V, W, by_a, scale)
    else:
        raise ValueError("unknown mode %r" % (mode,))
    return {
        "valid": mismatches == 0,
        "n": [n1, n2, n3],
        "m": m,
        "ring": RING[max(cu, cv, cw)],
        "checked": LA * LB * LC,
        "mismatches": mismatches,
        "zero_rows": zero_rows,
        "mode": mode,
    }


AUTO_REFERENCE_LIMIT = 20_000_000


def _compare_reference(n1, n2, n3, V, W, by_a, scale):
    """Definitional triple loop: every coefficient accumulated separately."""
    LA, LB, LC = n1 * n2, n2 * n3, n3 * n1
    mismatches = 0
    size = LB * LC
    for a in range(LA):
        acc = [0] * size
        for r, x in by_a[a]:
            Wr = W[r]
            for b, y in V[r]:
                xy = x * y
                base = b * LC
                for c, z in Wr:
                    acc[base + c] += xy * z
        # expected: a = i*n2+j ; ones at b = j*n3+k, c = k*n1+i for all k
        i, j = divmod(a, n2)
        for k in range(n3):
            acc[(j * n3 + k) * LC + (k * n1 + i)] -= scale
        if any(acc):
            mismatches += sum(1 for t in acc if t)
    return mismatches


def _compare_packed(n1, n2, n3, U, V, W, by_a, scale):
    """Same comparison, with the c-index packed into one big integer.

    For each product r let P[r] = sum_c W[r][c] * 2^(S*c).  For fixed (a, b)
        acc = sum_r U[r][a] * V[r][b] * P[r] = sum_c t[a][b][c] * 2^(S*c)
    where t is the tensor computed by the scheme.  Let e be the expected
    tensor (scale at the matrix multiplication positions, 0 elsewhere) and
    d = t[a][b][.] - e[a][b][.].  Every |t| is at most
        B = max_a sum_r |U[r][a]| * max|V[r]| * max|W[r]|,
    so |d[c]| <= B + scale < 2^(S-1) by the choice of S below.  If d != 0,
    take the smallest c0 with d[c0] != 0: sum_c d[c] 2^(S*c) is congruent to
    d[c0] 2^(S*c0) modulo 2^(S*(c0+1)), which is non-zero because
    0 < |d[c0]| < 2^S.  Hence acc == packed(e[a][b][.]) iff d == 0: the test
    is exact, not probabilistic.  Mismatches are counted per (a, b) pair by
    unpacking only the pairs that differ."""
    LA, LB, LC = n1 * n2, n2 * n3, n3 * n1
    m = len(U)
    vmax = [max((abs(y) for _, y in V[r]), default=0) for r in range(m)]
    wmax = [max((abs(z) for _, z in W[r]), default=0) for r in range(m)]
    B = 0
    for a in range(LA):
        t = 0
        for r, x in by_a[a]:
            t += abs(x) * vmax[r] * wmax[r]
        if t > B:
            B = t
    S = (B + abs(scale)).bit_length() + 2
    P = [0] * m
    for r in range(m):
        p = 0
        for c, z in W[r]:
            p += z << (S * c)
        P[r] = p
    mismatches = 0
    half = 1 << (S - 1)
    mask = (1 << S) - 1
    for a in range(LA):
        acc = [0] * LB
        for r, x in by_a[a]:
            p = P[r]
            for b, y in V[r]:
                acc[b] += (x * y) * p
        i, j = divmod(a, n2)
        for k in range(n3):
            acc[j * n3 + k] -= scale << (S * (k * n1 + i))
        for b in range(LB):
            d = acc[b]
            if d:
                # unpack the signed digits of d to count differing coefficients
                for _ in range(LC):
                    digit = d & mask
                    if digit >= half:
                        digit -= 1 << S
                    if digit:
                        mismatches += 1
                    d = (d - digit) >> S
                    if not d:
                        break
                else:
                    mismatches += 1  # residue beyond the last coefficient
    return mismatches


def read_bytes(path):
    """File content; gzip files (recognised by their magic bytes) are decompressed."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data


def load_json(path):
    return json.loads(read_bytes(path).decode("utf-8"))


def check_file(path, mode="auto"):
    return check_scheme(load_json(path), mode)


def main(argv):
    paths = []
    mode = "auto"
    it = iter(argv)
    for a in it:
        if a in ("--reference", "--packed", "--auto"):
            mode = a[2:]
        elif a == "--list":
            with open(next(it)) as fh:
                paths.extend(line.rstrip("\n") for line in fh if line.strip())
        else:
            paths.append(a)
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        try:
            res = check_file(p, mode)
        except (SchemeError, ValueError, OSError, EOFError) as e:
            print("%s: INVALID (malformed: %s)" % (p, e))
            bad += 1
            continue
        status = "VALID" if res["valid"] else "INVALID"
        if not res["valid"]:
            bad += 1
        print("%s: %s format %dx%dx%d rank %d ring %s checked %d mismatches %d (%s)"
              % (p, status, res["n"][0], res["n"][1], res["n"][2], res["m"],
                 res["ring"], res["checked"], res["mismatches"], res["mode"]))
    print("files: %d  valid: %d  invalid: %d" % (len(paths), len(paths) - bad, bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
