#!/usr/bin/env python3
"""Check one or more upstream scheme files in their original format.

Each file is parsed as data by the loaders of tools/mmlib.py (.json in the
layouts of the sources, .m, .mpl, .exp) and every index convention the
loader recognises is checked exactly with check.py.  With --mod2 the same
identity is also tested modulo 2 (entries must be integers).

Usage: python3 -I tools/check_upstream.py [--mod2] FILE [FILE ...]
Exit status 0 iff every file verifies exactly over the rationals.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mmlib as M  # noqa: E402


def mod2_valid(d):
    n1, n2, n3 = d["n"]

    def odd(mat):
        rows = []
        for r in mat:
            idx = []
            for i, x in enumerate(r):
                if isinstance(x, bool) or not isinstance(x, int):
                    raise ValueError("non-integer entry")
                if x % 2:
                    idx.append(i)
            rows.append(idx)
        return rows
    U, V, W = odd(d["u"]), odd(d["v"]), odd(d["w"])
    acc = set()
    for r in range(len(U)):
        for a in U[r]:
            for b in V[r]:
                for c in W[r]:
                    acc ^= {(a, b, c)}
    want = set((i * n2 + j, j * n3 + k, k * n1 + i)
               for i in range(n1) for j in range(n2) for k in range(n3))
    return acc == want


def main(argv):
    mod2 = "--mod2" in argv
    paths = [a for a in argv if a != "--mod2"]
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        try:
            cands = M.load_candidates(p)
        except (M.LoadError, M.CHECK.SchemeError, ValueError, OSError) as ex:
            print("%s: NOT LOADED: %s: %s" % (p, type(ex).__name__, ex))
            bad += 1
            continue
        ok = False
        for tag, dense in cands:
            try:
                res = M.CHECK.check_scheme(dense)
            except (M.CHECK.SchemeError, ValueError) as ex:
                print("%s: [%s] NOT EXACT DATA: %s: %s" % (p, tag, type(ex).__name__, ex))
                continue
            line = ("%s: [%s] %s over Q: format %dx%dx%d rank %d ring %s, %d of %d coefficients differ"
                    % (p, tag, "VALID" if res["valid"] else "INVALID", res["n"][0], res["n"][1], res["n"][2],
                       res["m"], res["ring"], res["mismatches"], res["checked"]))
            if mod2:
                try:
                    line += "; modulo 2: %s" % ("VALID" if mod2_valid(dense) else "INVALID")
                except ValueError as ex:
                    line += "; modulo 2: not tested (%s)" % ex
            print(line)
            ok = ok or res["valid"]
        if not ok:
            bad += 1
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
