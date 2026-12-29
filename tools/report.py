#!/usr/bin/env python3
"""Write table.csv, table.md, compare.csv and work/summary.json from
work/plan.json, work/cells.jsonl, work/ingest.jsonl and the public tables
(read from the clones in ext/, see REBUILD.md).
Usage: python3 -I tools/report.py
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sources as S  # noqa: E402
ROOT = os.path.dirname(HERE)
EXT = os.path.join(ROOT, "ext")
LEVELS = ("ZT", "Z", "Q")
PERM = os.path.join(EXT, "dronperminov_FastMatrixMultiplication", "repo")
LIC_TXT = {0: "licensed-sources-only", 1: "uses third-party copy (origin terms not verified)",
           2: "uses a source with no stated licence"}


def fmt(t):
    return "%dx%dx%d" % tuple(t)


def main():
    plan = json.load(open(os.path.join(ROOT, "work", "plan.json")))["cells"]
    cells = {}
    for line in open(os.path.join(ROOT, "work", "cells.jsonl")):
        r = json.loads(line)
        cells[r["key"]] = r
    ingest = {}
    for line in open(os.path.join(ROOT, "work", "ingest.jsonl")):
        r = json.loads(line)
        ingest[r["path"]] = r

    # best verified explicit public file per sorted format and ring level, over all ingested sources
    ORD = {"ZT": 0, "Z": 1, "Q": 2}
    pub = {}
    for r in ingest.values():
        if r.get("status") != "valid":
            continue
        t = tuple(sorted(r["n"]))
        for L in LEVELS:
            if ORD[r["ring"]] <= ORD[L]:
                cur = pub.get((L, t))
                if cur is None or r["m"] < cur[0]:
                    pub[(L, t)] = (r["m"], r["source"], r["path"])

    def srcname(source, path):
        p = path.split("/")
        if source == "perminov":
            return "perminov:" + "/".join(p[3:5])
        if source == "mmc":
            return "matmulcatalog_schemes:" + "/".join(p[3:4])
        return source

    def cell(L, t):
        k = "%s|%s" % (L, fmt(t))
        while "alias" in plan[k]:
            k = "%s|%s" % (plan[k]["alias"], fmt(t))
        return cells[k]

    triples = [(a, b, c) for a in range(2, 17) for b in range(a, 17) for c in range(b, 17)]
    excl = S.exclusions()

    # ---- public tables
    perm = {}
    for line in open(os.path.join(PERM, "docs", "ranks.md")):
        mo = re.match(r"^\|\s*`(\d+)x(\d+)x(\d+)`\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", line)
        if mo:
            g = list(map(int, mo.groups()))
            perm[tuple(g[:3])] = dict(zip(LEVELS, g[3:]))
    status = json.load(open(os.path.join(PERM, "schemes", "status.json")))
    lille = {}
    d = json.load(open(os.path.join(EXT, "Sedoglavic_fmm_digest", "repo", "fmm_sota.json")))
    for e in d["entries"]:
        lille[tuple(sorted(e["format"]))] = e["rank"]
    lille_date = d.get("createdAt", "")
    # live website index (downloaded copy), preferred over the digest
    live = {}
    html = open(os.path.join(EXT, "lille_site", "index.html"), encoding="utf-8", errors="replace").read()
    for mo in re.finditer(r'<tr id="(\d+)x(\d+)x(\d+)"[^>]*>.*?&lang;\s*\d+&times;\d+&times;\d+\s*:\s*(\d+)\s*&rang;', html):
        a, b, c, r = map(int, mo.groups())
        key = tuple(sorted((a, b, c)))
        live[key] = min(r, live.get(key, r))
    digest = dict(lille)
    for k, v in live.items():
        lille[k] = v
    json.dump({"live_entries": len(live), "digest_entries": len(digest),
               "differences_dims_le_16": {fmt(k): [digest.get(k), v] for k, v in sorted(live.items())
                                          if max(k) <= 16 and digest.get(k) != v}},
              open(os.path.join(ROOT, "work", "lille_live_vs_digest.json"), "w"), indent=1)

    # matmulcatalog (MMC) comparison snapshots: best claimed rank per field (includes recipe-only stubs)
    mmc = {}
    for F in ("Z", "Q"):
        fn = os.path.join(EXT, "solven-eu_matmulcatalog", "repo", "docs", "comparison", "us-vs-fmm-vs-perminov-%s.json" % F)
        for row in json.load(open(fn))["rows"]:
            vals = [row[k] for k in ("us_imported", "us_derived") if isinstance(row.get(k), int)]
            if vals:
                mmc[(F, tuple(sorted(row["format"])))] = min(vals)

    # ---- table.csv / table.md
    rows = []
    for t in triples:
        row = {"format": fmt(t)}
        files = []
        for L in LEVELS:
            c = cell(L, t)
            row[L] = c["rank"]
            row[L + "_recipe"] = c["recipe"]
            row[L + "_file"] = c["file"]
            row[L + "_sha256"] = c["sha256"]
            row[L + "_file_ring"] = c["ring"]
            row[L + "_base_files"] = "; ".join(sorted(set(x[1] for x in c["leaves"]))) or "(naive only)"
            row[L + "_licence_flag"] = LIC_TXT[c["lic"]]
            row[L + "_distribution"] = "included" if S.distributed(c, excl) else "rebuild-only"
            if c["file"] not in [f["file"] for f in files]:
                files.append(c)
        row["checked_coefficients"] = cell("Q", t)["checked"]
        row["_files"] = files
        rows.append(row)
    cols = ["format", "ZT", "Z", "Q", "checked_coefficients"]
    for L in LEVELS:
        cols += [L + "_recipe", L + "_file", L + "_sha256", L + "_file_ring", L + "_licence_flag",
                 L + "_distribution", L + "_base_files"]
    with open(os.path.join(ROOT, "table.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(ROOT, "table.md"), "w") as fh:
        fh.write("# Verified upper bounds for the rank of <n1,n2,n3> matrix multiplication, all dims <= 16\n\n")
        nfiles = {}
        for row in rows:
            for c in row["_files"]:
                nfiles[c["file"]] = 0 if S.distributed(c, excl) else 1
        fh.write("Every number below is backed by an explicit scheme file that passes the exact "
                 "checker `check.py`. %d of the %d files are distributed in `schemes/`; the %d marked *(rebuild)* are "
                 "not distributed, because the terms of at least one of their base files do not clearly permit it, and are "
                 "rebuilt locally with `tools/rebuild.py` (see `REBUILD.md`). The sha256 is that of the uncompressed JSON. "
                 % (sum(1 for v in nfiles.values() if v == 0), len(nfiles), sum(1 for v in nfiles.values() if v != 0)))
        fh.write("ZT = coefficients in {-1,0,1}; Z = integers; Q = rationals "
                 "(a ZT scheme also counts for Z and Q, a Z scheme for Q). "
                 "Recipes: `base` = a published scheme (after permuting dimensions), `+` = direct sum along one dimension, "
                 "`(x)` = Kronecker product, `Strassen blocks` = Strassen's seven products on a 2x2 block partition with the listed block sizes; "
                 "operands are other rows of this table (or naive schemes for formats with a dimension 1). "
                 "`block recombination (submitted plan ...)` = a scheme submitted to this repository, built from the listed published "
                 "component schemes along a plan kept in `submissions/` (see `tools/recombine.py`); the operands are the component "
                 "formats with their ranks. "
                 "The name in brackets is the source of a base file: "
                 "perminov = Andrew Perminov's FastMatrixMultiplication collection (his own results and his copies of other authors' schemes), "
                 "avivorly = Aviv Orly, mmc = matmulcatalog (Benoit Chatain Lacelle and contributors), "
                 "gsidebottom = Greg Sidebottom, compxed = Bartosz Paprzycki. "
                 "Derived rows are credited to the authors of the base schemes they are built from; "
                 "schemes submitted to this repository are credited by name in this column and in `CONTRIBUTORS.md`. "
                 "Full base-file provenance, full sha256 and licence flags are in `table.csv`. "
                 "No optimality or priority claim is made.\n\n")
        fh.write("| Format | ZT | Z | Q | recipe / provenance | file | sha256 (first 16) | checked coefficients |\n")
        fh.write("|:--|--:|--:|--:|:--|:--|:--|--:|\n")
        for row in rows:
            fs = row["_files"]
            rec = "<br>".join("%s: %s" % (c["ring"], c["recipe"] + (" [%s]" % c["base"]["source"] if c.get("base") else "")
                                           + (" - %s" % c["credit"] if c.get("credit") else "")) for c in fs)
            fl = "<br>".join("`%s`%s" % (c["file"], "" if S.distributed(c, excl) else " *(rebuild)*") for c in fs)
            sh = "<br>".join("`%s`" % c["sha256"][:16] for c in fs)
            fh.write("| `%s` | %d | %d | %d | %s | %s | %s | %d |\n" % (
                row["format"], row["ZT"], row["Z"], row["Q"], rec, fl, sh, row["checked_coefficients"]))

    # ---- compare.csv
    def describe(c):
        """recipe plus where the base files come from"""
        srcs = sorted(set(srcname(x[0], x[1]) for x in c["leaves"]))
        return "%s [base files from: %s]" % (c["recipe"], ", ".join(srcs) or "naive")

    def why_higher(t, L):
        st = status.get(fmt(t), {})
        best = None
        for e in st.get("schemes", {}).get(L, []):
            if best is None or e["rank"] < best["rank"]:
                best = e
        if not best:
            return "public value has no scheme listed in the source's status.json"
        src = best.get("source", "")
        rel = os.path.join("dronperminov_FastMatrixMultiplication", "repo", src)
        ing = ingest.get(rel)
        if ing is None:
            return "source scheme %s (rank %d) not among ingested files" % (src, best["rank"])
        if ing["status"] == "valid":
            return ("source scheme %s verified at rank %s, ring %s; listed rank %d not reproduced"
                    % (src, ing.get("m"), ing.get("ring"), best["rank"]))
        return "source scheme %s: %s (%s)" % (src, ing["status"], ing.get("reason", ing.get("tried", "")))

    comp = []
    summ = {"cells": len(triples), "perminov": {L: {"lower": 0, "equal": 0, "higher": 0} for L in LEVELS},
            "lille": {"lower": 0, "equal": 0, "higher": 0, "missing": 0}, "lille_createdAt": lille_date,
            "below_all_public_files": {L: 0 for L in LEVELS},
            "mmc": {F: {"lower": 0, "equal": 0, "higher": 0, "missing": 0} for F in ("Z", "Q")}}
    for t in triples:
        r = {"format": fmt(t)}
        whys = []
        for L in LEVELS:
            ours = cell(L, t)["rank"]
            pubv = perm.get(t, {}).get(L)
            r["ours_" + L] = ours
            r["perminov_" + L] = pubv
            bp = pub.get((L, t))
            r["best_public_file_" + L] = bp[0] if bp else ""
            if bp and ours < bp[0]:
                r["derived_below_all_public_files_" + L] = "yes"
                summ["below_all_public_files"][L] += 1
            else:
                r["derived_below_all_public_files_" + L] = "no"
            if pubv is None:
                flag = "missing"
            elif ours < pubv:
                flag = "lower"
                whys.append("%s lower than Perminov by %d: %s" % (L, pubv - ours, describe(cell(L, t))))
            elif ours == pubv:
                flag = "equal"
            else:
                flag = "higher"
                whys.append("%s higher than Perminov by %d: %s" % (L, ours - pubv, why_higher(t, L)))
            r["flag_" + L] = flag
            if flag in summ["perminov"][L]:
                summ["perminov"][L][flag] += 1
        lv = lille.get(t)
        r["lille"] = lv
        ours = cell("Q", t)["rank"]
        if lv is None:
            flag = "missing"
        elif ours < lv:
            flag = "lower"
            whys.append("Q lower than Lille by %d: %s" % (lv - ours, describe(cell("Q", t))))
        elif ours == lv:
            flag = "equal"
        else:
            flag = "higher"
            whys.append("Q higher than Lille by %d: the Lille index lists %d but no explicit scheme of that rank over Q "
                        "was found among the ingested files" % (ours - lv, lv))
        r["flag_Q_vs_lille"] = flag
        summ["lille"][flag] += 1
        for F in ("Z", "Q"):
            mv = mmc.get((F, t))
            ours = cell(F, t)["rank"]
            r["mmc_" + F] = mv if mv is not None else ""
            flag = "missing" if mv is None else "lower" if ours < mv else "equal" if ours == mv else "higher"
            r["flag_%s_vs_mmc" % F] = flag
            summ["mmc"][F][flag] += 1
            if flag == "lower":
                whys.append("%s lower than MMC by %d" % (F, mv - ours))
            if flag == "higher":
                whys.append("%s higher than MMC by %d: MMC lists %d (its table also counts recipe-only stubs and operations outside "
                            "this closure, e.g. projections); no verified explicit file of that rank was ingested" % (F, ours - mv, mv))
        r["why"] = " | ".join(whys)
        comp.append(r)
    ccols = ["format"] + ["ours_" + L for L in LEVELS] + ["perminov_" + L for L in LEVELS] + \
            ["flag_" + L for L in LEVELS] + ["lille", "flag_Q_vs_lille", "mmc_Z", "flag_Z_vs_mmc", "mmc_Q", "flag_Q_vs_mmc"] + \
            ["best_public_file_" + L for L in LEVELS] + ["derived_below_all_public_files_" + L for L in LEVELS] + ["why"]
    with open(os.path.join(ROOT, "compare.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ccols)
        w.writeheader()
        w.writerows(comp)
    files = sorted(set(c["file"] for c in cells.values() if c["format"][0] >= 2))
    summ["distinct_files"] = len(files)
    summ["ops"] = {}
    for L in LEVELS:
        for t in triples:
            k = "%s|%s" % (L, fmt(t))
            op = "alias" if "alias" in plan[k] else plan[k]["recipe"]["op"]
            summ["ops"][L + ":" + op] = summ["ops"].get(L + ":" + op, 0) + 1
    summ["lic"] = {}
    for L in LEVELS:
        for t in triples:
            c = cell(L, t)
            summ["lic"]["%s:%d" % (L, c["lic"])] = summ["lic"].get("%s:%d" % (L, c["lic"]), 0) + 1
    json.dump(summ, open(os.path.join(ROOT, "work", "summary.json"), "w"), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
