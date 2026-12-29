#!/usr/bin/env python3
"""Materialise every table cell of work/plan.json as an explicit scheme file
schemes/<format>_m<rank>_<ring>.json.gz, verifying each exactly (in memory
before writing; verify_all.sh re-checks the written files from disk).
Writes work/cells.jsonl.  The sha256 recorded for a file is that of its
uncompressed JSON content.  Needs the sources in ext/ (see REBUILD.md).

Usage: python3 -I tools/materialise.py
"""
import collections
import json
import os
import pickle
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import mmlib as M  # noqa: E402
import recombine as RC  # noqa: E402

EXT = os.path.join(ROOT, "ext")
CELLS = os.path.join(ROOT, "work", "cellcache")
SCHEMES = os.path.join(ROOT, "schemes")
LEVELS = ("ZT", "Z", "Q")


def base_path(recipe):
    return os.path.join(EXT, recipe["path"])


class Builder:
    def __init__(self, plan):
        self.cells = plan["cells"]
        self.cache = collections.OrderedDict()
        self.info = {}
        self._sig = {}

    def sig(self, k):
        """Hash of the whole recipe tree of cell k (changes iff any input changes)."""
        if k in self._sig:
            return self._sig[k]
        import hashlib
        rec = self.cells[k]["recipe"]
        L = k.split("|")[0]
        op = rec["op"]
        if op == "base":
            body = ["base", rec["sha256"], rec["convention"]]
        elif op == "naive":
            body = ["naive"]
        elif op == "sum":
            body = ["sum", rec["dim"], rec["x"]] + [self.sig(self.key(L, sorted(p))) for p in rec["parts"]]
        elif op == "kron":
            body = ["kron", rec["factors"]] + [self.sig(self.key(L, sorted(p))) for p in rec["factors"]]
        elif op == "recombination":
            # the plan and the canonical form of every component fix the result
            sub = os.path.join(ROOT, "submissions", rec["submission"])
            plans, comps = RC.load_submission(sub)
            body = ["recombination", rec["submission"], rec["plan"], plans[rec["plan"]],
                    sorted((n, comps[n]["canonical_sha256"]) for n, _ in RC.components_used(rec))]
        else:
            body = ["strassen", rec["a"], rec["b"], rec["c"], rec["parts"]] + \
                   [self.sig(self.key(L, sorted(p))) for p in rec["parts"]]
        h = hashlib.sha256(json.dumps([k.split("|")[1], body]).encode()).hexdigest()[:20]
        self._sig[k] = h
        return h

    def key(self, L, t):
        k = "%s|%dx%dx%d" % ((L,) + tuple(t))
        while "alias" in self.cells[k]:
            L = self.cells[k]["alias"]
            k = "%s|%dx%dx%d" % ((L,) + tuple(t))
        return k

    def get(self, L, t):
        """Return (dims, terms) for sorted format t at level L."""
        t = tuple(t)
        k = self.key(L, t)
        if k in self.cache:
            self.cache.move_to_end(k)
            return self.cache[k]
        fn = os.path.join(CELLS, k.replace("|", "_") + "_" + self.sig(k) + ".pkl")
        if os.path.exists(fn):
            with open(fn, "rb") as fh:
                s = pickle.load(fh)
        else:
            s = self.build(k, t)
            if t[0] >= 2:
                with open(fn, "wb") as fh:
                    pickle.dump(s, fh, protocol=4)
        self.cache[k] = s
        while len(self.cache) > 24:
            self.cache.popitem(last=False)
        return s

    def build(self, k, t):
        L = k.split("|")[0]
        cell = self.cells[k]
        rec = cell["recipe"]
        op = rec["op"]
        if op == "naive":
            s = M.naive(t)
        elif op == "base":
            # the source file was verified at ingest (sha256 recorded); here it is
            # only re-read: the permuted result is verified below like every cell
            path = base_path(rec)
            if M.sha256_file(path) != rec["sha256"]:
                raise SystemExit("base file changed since ingest: %s" % path)
            dense = dict(M.load_candidates(path))[rec["convention"]]
            s = M.permute_to(*M.from_dense(dense), t)
        elif op == "sum":
            d, x = rec["dim"], rec["x"]
            others = [t[e] for e in range(3) if e != d]
            p1 = self.get(L, rec["parts"][0])
            p2 = self.get(L, rec["parts"][1])
            s1 = M.permute_to(p1[0], p1[1], (others[0], others[1], x))
            s2 = M.permute_to(p2[0], p2[1], (others[0], others[1], t[d] - x))
            s = M.direct_sum3(s1, s2)
            s = M.permute_to(s[0], s[1], t)
        elif op == "kron":
            f1, f2 = rec["factors"]
            p1 = self.get(L, sorted(f1))
            p2 = self.get(L, sorted(f2))
            s = M.kron(M.permute_to(p1[0], p1[1], tuple(f1)), M.permute_to(p2[0], p2[1], tuple(f2)))
        elif op == "strassen":
            parts = []
            for d in rec["parts"]:
                p = self.get(L, sorted(d))
                parts.append(M.permute_to(p[0], p[1], tuple(d)))
            s = M.strassen_blocks(rec["a"], rec["b"], rec["c"], parts)
        elif op == "recombination":
            # block recombination along a submitted plan (submissions/, tools/recombine.py);
            # every base file is verified as read, the result is verified below like every cell
            s = RC.build(rec, EXT)
        else:
            raise ValueError(op)
        if tuple(s[0]) != t or len(s[1]) != cell["rank"]:
            raise AssertionError("built %s rank %d, planned %s rank %d" % (s[0], len(s[1]), t, cell["rank"]))
        return s

    def leaves(self, L, t, memo):
        """Set of (source, path) of base files a cell depends on."""
        k = self.key(L, tuple(t))
        if k in memo:
            return memo[k]
        rec = self.cells[k]["recipe"]
        L2 = k.split("|")[0]
        if rec["op"] == "base":
            res = frozenset([(rec["source"], rec["path"], rec["sha256"])])
        elif rec["op"] == "naive":
            res = frozenset()
        elif rec["op"] == "sum":
            res = self.leaves(L2, rec["parts"][0], memo) | self.leaves(L2, rec["parts"][1], memo)
        elif rec["op"] == "strassen":
            res = frozenset()
            for d in rec["parts"]:
                res = res | self.leaves(L2, sorted(d), memo)
        elif rec["op"] == "recombination":
            res = frozenset(RC.leaves(rec))
        else:
            res = self.leaves(L2, sorted(rec["factors"][0]), memo) | self.leaves(L2, sorted(rec["factors"][1]), memo)
        memo[k] = res
        return res

    def recipe_str(self, k):
        rec = self.cells[k]["recipe"]
        L = k.split("|")[0]

        def rk(t):
            return self.cells[self.key(L, tuple(sorted(t)))]["rank"]
        if rec["op"] == "naive":
            return "naive"
        if rec["op"] == "base":
            n = rec["n"]
            return "base %dx%dx%d:%d" % (n[0], n[1], n[2], self.cells[k]["rank"])
        if rec["op"] == "sum":
            a, b = rec["parts"]
            return "%dx%dx%d:%d + %dx%dx%d:%d" % (a[0], a[1], a[2], rk(a), b[0], b[1], b[2], rk(b))
        if rec["op"] == "recombination":
            plans, _ = RC.load_submission(os.path.join(ROOT, "submissions", rec["submission"]))
            info = plans[rec["plan"]]
            return ("block recombination (submitted plan %s, outer %dx%dx%d blocks, %d calls): "
                    % ((rec["plan"],) + tuple(info["outer"]) + (sum(1 for c in info["calls"] if min(c[5]) > 0),))
                    + " + ".join("%s:%d" % (n, r) for n, r in RC.components_used(rec)))
        if rec["op"] == "strassen":
            cnt = {}
            for d in rec["parts"]:
                d = tuple(sorted(d))
                cnt[d] = cnt.get(d, 0) + 1
            return ("Strassen blocks %d+%d, %d+%d, %d+%d: " % (rec["a"][0], rec["a"][1], rec["b"][0], rec["b"][1],
                                                              rec["c"][0], rec["c"][1])
                    + " + ".join("%d x %dx%dx%d:%d" % (n, d[0], d[1], d[2], rk(d)) for d, n in sorted(cnt.items())))
        a, b = rec["factors"]
        return "%dx%dx%d:%d (x) %dx%dx%d:%d" % (a[0], a[1], a[2], rk(a), b[0], b[1], b[2], rk(b))


def main():
    with open(os.path.join(ROOT, "work", "plan.json")) as fh:
        plan = json.load(fh)
    os.makedirs(CELLS, exist_ok=True)
    os.makedirs(SCHEMES, exist_ok=True)
    B = Builder(plan)
    triples = [(a, b, c) for a in range(2, 17) for b in range(a, 17) for c in range(b, 17)]
    triples.sort(key=lambda t: (t[0] * t[1] * t[2], t))
    out_path = os.path.join(ROOT, "work", "cells.jsonl")
    done = {}
    if os.path.exists(out_path):
        with open(out_path) as fh:
            for line in fh:
                r = json.loads(line)
                k = r["key"]
                if (k in plan["cells"] and "alias" not in plan["cells"][k] and r.get("sig") == B.sig(k)
                        and r["lic"] == plan["cells"][k]["lic"] and os.path.exists(os.path.join(ROOT, r["file"]))):
                    done[k] = r
        # rewrite without stale records
        with open(out_path, "w") as fh:
            for r in done.values():
                fh.write(json.dumps(r) + "\n")
    print("kept", len(done), "cells from the previous run", flush=True)
    memo = {}
    t0 = time.time()
    with open(out_path, "a") as out:
        for i, t in enumerate(triples):
            for L in LEVELS:
                k = B.key(L, t)
                if k in done:
                    continue
                dims, terms = B.get(k.split("|")[0], t)
                dense = M.to_dense(dims, terms)
                res = M.CHECK.check_scheme(dense)
                if not res["valid"]:
                    raise SystemExit("VERIFICATION FAILED for %s" % k)
                ring = res["ring"]
                fname = "%dx%dx%d_m%d_%s.json.gz" % (t[0], t[1], t[2], res["m"], ring)
                fpath = os.path.join(SCHEMES, fname)
                M.dump_dense(dense, fpath)
                leaves = sorted(B.leaves(k.split("|")[0], t, memo))
                rec = {"key": k, "sig": B.sig(k), "format": list(t), "level": k.split("|")[0], "rank": res["m"],
                       "ring": ring, "file": "schemes/" + fname, "sha256": M.sha256_content(fpath),
                       "checked": res["checked"], "zero_rows": res["zero_rows"],
                       "recipe": B.recipe_str(k), "op": plan["cells"][k]["recipe"]["op"],
                       "lic": plan["cells"][k]["lic"],
                       "leaves": [list(x) for x in leaves]}
                if plan["cells"][k]["recipe"]["op"] == "base":
                    rec["base"] = plan["cells"][k]["recipe"]
                if "credit" in plan["cells"][k]:
                    rec["credit"] = plan["cells"][k]["credit"]
                out.write(json.dumps(rec) + "\n")
                out.flush()
                done[k] = rec
            if i % 20 == 0:
                print(i, t, round(time.time() - t0), flush=True)
    keep = set(os.path.basename(r["file"]) for r in done.values())
    for f in os.listdir(SCHEMES):
        if f not in keep:
            os.remove(os.path.join(SCHEMES, f))
            print("removed orphan", f, flush=True)
    print("done", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
