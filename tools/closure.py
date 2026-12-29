#!/usr/bin/env python3
"""Closure planner.  Reads work/ingest.jsonl (verified base schemes) and
computes, for every sorted format a<=b<=c<=16 and every ring level
(ZT, Z, Q), the smallest rank reachable by
  (a) the 6 permutations of the dimensions,
  (b) direct sums: splitting any one dimension d = x + (d-x),
  (c) Kronecker products <a1,b1,c1> (x) <a2,b2,c2>,
  (d) Strassen's seven products on a 2x2 block partition with unequal block
      sizes: <a0+a1, b0+b1, c0+c1> from seven smaller formats,
starting from the verified base schemes and the naive schemes.
Formats are processed by increasing volume a*b*c; every operand of (b), (c) or (d)
has strictly smaller volume, so one pass reaches the fixed point.

Output: work/plan.json   Usage: python3 -I tools/closure.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import mmlib as M  # noqa: E402
MAXDIM = 16
LEVELS = ("ZT", "Z", "Q")
RANK_OF = {"ZT": 0, "Z": 1, "Q": 2}


def licence_class(rec):
    """0: the file's publisher states a licence that permits redistribution of
    its own scheme files; 1: third-party copy / terms of the origin not stated
    in the folder; 2: source states no licence."""
    src, p = rec["source"], rec["path"]
    if src == "gsidebottom":            # gsidebottom/mat_mul: Apache-2.0
        # files from its */base/ folders are other authors' schemes kept as inputs
        return 0 if re.match(r"^\d+x\d+x\d+_m\d+_(Q|Z|ZT)\.json$", os.path.basename(p)) else 1
    if src == "perminov":
        if "/schemes/results/" in p:
            return 0
        # copies of files whose origin states no licence: Lille catalogue, compxed/fmm-4x4x6
        return 2 if ("/known/tensor/" in p or "/known/compxed/" in p) else 1
    if src == "avivorly":
        return 0
    if src == "mmc":
        if "fmm-lille" in os.path.basename(p):
            return 2
        return 0 if any(("/schemes/%s/" % d) in p for d in ("derived", "constructed", "bud-bases", "margin-bases")) else 1
    return 2  # compxed (no repository licence), lille


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def load_bases(extra=()):
    recs = []
    with open(os.path.join(ROOT, "work", "ingest.jsonl")) as fh:
        for line in fh:
            r = json.loads(line)
            if r.get("status") == "valid" and max(r["n"]) <= MAXDIM:
                recs.append(r)
    recs.extend(extra)
    return recs


def plan(recs):
    triples = [(a, b, c) for a in range(1, MAXDIM + 1) for b in range(a, MAXDIM + 1)
               for c in range(b, MAXDIM + 1)]
    triples.sort(key=lambda t: (t[0] * t[1] * t[2], t))
    by_fmt = {}
    for r in recs:
        by_fmt.setdefault(tuple(sorted(r["n"])), []).append(r)
    best = {L: {} for L in LEVELS}   # t -> (rank, lic, kind, recipe)
    for L in LEVELS:
        B = best[L]
        lv = RANK_OF[L]
        for t in triples:
            a, b, c = t
            # naive scheme (ZT)
            cand = (a * b * c, 0, 1, {"op": "naive"})
            # base schemes
            for r in by_fmt.get(t, ()):
                if RANK_OF[r["ring"]] > lv:
                    continue
                key = (r["m"], licence_class(r), 0)
                if key < cand[:3] or (key == cand[:3] and cand[3]["op"] == "base" and
                                      (RANK_OF[r["ring"]], r["convention"] != "json-full", r.get("size", 0), r["path"]) <
                                      (RANK_OF[cand[3]["ring"]], cand[3]["convention"] != "json-full",
                                       cand[3]["size"], cand[3]["path"])):
                    cand = key + ({"op": "base", "source": r["source"], "path": r["path"],
                                   "sha256": r["sha256"], "convention": r["convention"],
                                   "ring": r["ring"], "n": r["n"], "size": r.get("size", 0)},)
            # direct sums
            for d in range(3):
                for x in range(1, t[d] // 2 + 1):
                    t1 = list(t); t1[d] = x
                    t2 = list(t); t2[d] = t[d] - x
                    s1, s2 = tuple(sorted(t1)), tuple(sorted(t2))
                    r1, r2 = B[s1], B[s2]
                    key = (r1[0] + r2[0], max(r1[1], r2[1]), 2)
                    if key < cand[:3]:
                        cand = key + ({"op": "sum", "dim": d, "x": x, "parts": [list(s1), list(s2)]},)
            # Kronecker products
            for a1 in divisors(a):
                for b1 in divisors(b):
                    for c1 in divisors(c):
                        f1 = (a1, b1, c1)
                        f2 = (a // a1, b // b1, c // c1)
                        if f1 == (1, 1, 1) or f2 == (1, 1, 1) or f1 > f2:
                            continue
                        s1, s2 = tuple(sorted(f1)), tuple(sorted(f2))
                        r1, r2 = B[s1], B[s2]
                        key = (r1[0] * r2[0], max(r1[1], r2[1]), 3)
                        if key < cand[:3]:
                            cand = key + ({"op": "kron", "factors": [list(f1), list(f2)]},)
            # Strassen 2x2x2 outer recipe on unequal blocks (see mmlib.strassen_part_dims)
            if a >= 2:
                for a0 in range(1, a):
                    for b0 in range(1, b):
                        for c0 in range(1, c):
                            A, Bk, Ck = (a0, a - a0), (b0, b - b0), (c0, c - c0)
                            need = M.strassen_part_dims(A, Bk, Ck)
                            tot = 0
                            lic = 0
                            for d in need:
                                rr = B[tuple(sorted(d))]
                                tot += rr[0]
                                if rr[1] > lic:
                                    lic = rr[1]
                            key = (tot, lic, 4)
                            if key < cand[:3]:
                                cand = key + ({"op": "strassen", "a": list(A), "b": list(Bk), "c": list(Ck),
                                               "parts": [list(d) for d in need]},)
            B[t] = cand
    return triples, best


def main():
    recs = load_bases()
    triples, best = plan(recs)
    out = {"levels": LEVELS, "cells": {}}
    for i, L in enumerate(LEVELS):
        for t in triples:
            rank, lic, kind, recipe = best[L][t]
            cell = {"rank": rank, "lic": lic, "recipe": recipe}
            if i > 0 and best[LEVELS[i - 1]][t][0] == rank:
                cell = {"rank": rank, "alias": LEVELS[i - 1]}
            out["cells"]["%s|%dx%dx%d" % ((L,) + t)] = cell
    with open(os.path.join(ROOT, "work", "plan.json"), "w") as fh:
        json.dump(out, fh)
    n = sum(1 for t in triples if t[0] >= 2)
    kinds = {}
    for L in LEVELS:
        for t in triples:
            if t[0] >= 2:
                c = out["cells"]["%s|%dx%dx%d" % ((L,) + t)]
                k = "alias" if "alias" in c else c["recipe"]["op"]
                kinds[(L, k)] = kinds.get((L, k), 0) + 1
    print("base schemes:", len(recs), "formats (dims>=2):", n)
    for k in sorted(kinds):
        print(k, kinds[k])


if __name__ == "__main__":
    main()
