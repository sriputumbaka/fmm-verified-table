#!/usr/bin/env python3
"""Write the lists that go with a release, from work/cells.jsonl:

  rebuild.csv              one row per (file that is not distributed, base file)
  REBUILD.md               how to rebuild those files, and the list of them
  third-party-files.csv    one row per (distributed file, base file)
  THIRD-PARTY-NOTICES.md   sources, licences and the files derived from each

A scheme file is distributed only when every base file it is built from comes
from a publisher that states terms permitting redistribution (licence flag
"licensed-sources-only", see tools/sources.py and closure.licence_class) and
none of them is listed in distribution-exclusions.csv (files that are licensed
by their publisher but embed parts whose terms are not established).

Usage: python3 -I tools/release_lists.py
"""
import collections
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sources as S  # noqa: E402

LEVELS = ("ZT", "Z", "Q")
LIC_TXT = {0: "licensed-sources-only", 1: "uses third-party copy (origin terms not verified)",
           2: "uses a source with no stated licence"}


def group(local):
    """Finer source name used in the notices."""
    folder = local.split("/", 1)[0]
    p = local.split("/")
    if folder == "dronperminov_FastMatrixMultiplication":
        return "perminov:" + "/".join(p[3:5])
    if folder == "solven-eu_matmulcatalog_schemes":
        return "matmulcatalog_schemes:" + "/".join(p[2:4])
    if folder == "avivorly_matmul-explicit-schemes":
        return "avivorly:" + p[2]
    return S.SOURCES[folder]["tag"]


def main():
    plan = json.load(open(os.path.join(ROOT, "work", "plan.json")))["cells"]
    cells = {}
    for line in open(os.path.join(ROOT, "work", "cells.jsonl")):
        r = json.loads(line)
        if r["format"][0] >= 2:
            cells[r["key"]] = r
    # which table columns use each file
    cols = collections.defaultdict(list)
    for a in range(2, 17):
        for b in range(a, 17):
            for c in range(b, 17):
                for L in LEVELS:
                    k = "%s|%dx%dx%d" % (L, a, b, c)
                    while "alias" in plan[k]:
                        k = "%s|%dx%dx%d" % (plan[k]["alias"], a, b, c)
                    cols[cells[k]["file"]].append(L)
    files = sorted(cells.values(), key=lambda r: (r["format"], LEVELS.index(r["level"])))
    assert len(set(r["file"] for r in files)) == len(files)
    excl = S.exclusions()
    inc = [r for r in files if S.distributed(r, excl)]
    reb = [r for r in files if not S.distributed(r, excl)]

    def flag(r):
        return r["lic"] if r["lic"] else 3

    def flag_txt(r):
        if r["lic"] == 0 and not S.distributed(r, excl):
            return "uses a licensed file that embeds parts whose terms are not established"
        return LIC_TXT[r["lic"]]

    def base_rows(r):
        out = []
        for i, (_, local, sha) in enumerate(sorted(r["leaves"], key=lambda x: x[1]), 1):
            up = S.upstream(local)
            cls, terms = S.terms(local)
            if local in excl:
                cls, terms = 1, terms + "; not distributed here because " + excl[local]
            out.append({"base_no": i, "base_local_path": local, "base_source": up["credit"],
                        "base_url": up["url"], "base_commit": up["commit"], "base_path": up["path"],
                        "base_raw_url": up["raw_url"], "base_upstream_gzip": "yes" if up["gunzip"] else "no",
                        "base_sha256": sha, "base_terms": terms, "_cls": cls, "_group": group(local)})
        return out

    head = ["file", "format", "level", "table_columns", "rank", "ring", "recipe", "sha256", "licence_flag",
            "n_base_files"]
    bcols = ["base_no", "base_local_path", "base_source", "base_url", "base_commit", "base_path", "base_raw_url",
             "base_upstream_gzip", "base_sha256", "base_terms"]
    for name, rows in (("rebuild.csv", reb), ("third-party-files.csv", inc)):
        with open(os.path.join(ROOT, name), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=head + bcols, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                br = base_rows(r)
                for b in br:
                    row = {"file": r["file"], "format": "%dx%dx%d" % tuple(r["format"]), "level": r["level"],
                           "table_columns": "+".join(cols[r["file"]]), "rank": r["rank"], "ring": r["ring"],
                           "recipe": r["recipe"], "sha256": r["sha256"], "licence_flag": flag_txt(r),
                           "n_base_files": len(br)}
                    row.update(b)
                    w.writerow(row)
    for r in inc:
        assert all(b["_cls"] == 0 for b in base_rows(r)), r["file"]
    for r in reb:
        assert any(b["_cls"] > 0 for b in base_rows(r)), r["file"]

    # ------------------------------------------------------------ REBUILD.md
    o = []
    o.append("# Files that are not distributed, and how to rebuild them\n\n")
    o.append("The table has %d scheme files. %d are in `schemes/`. The other %d are **not distributed**: each is built from "
             "at least one base file whose publisher states no licence, or which is a copy of a third party's file whose "
             "terms we could not establish, or which is licensed by its publisher but, by its own provenance record, embeds "
             "parts from such sources (`distribution-exclusions.csv` lists these %d base files with the reason). For these we publish the rank, the recipe, the sha256 of the file, and the exact "
             "location and sha256 of every base file, so that anyone can fetch the base files from their original location "
             "and reconstruct the file. The ranks themselves are in `table.md` like all the others.\n\n" % (len(files), len(inc), len(reb), len(excl)))
    o.append("## Rebuild\n\n"
             "    python3 -I tools/rebuild.py --list\n"
             "    python3 -I tools/rebuild.py schemes/3x4x9_m80_Q.json.gz\n"
             "    python3 -I tools/rebuild.py --all\n"
             "    ./verify_all.sh\n\n"
             "`tools/rebuild.py` downloads each base file from `raw.githubusercontent.com` at the commit recorded below, checks its "
             "sha256, applies the recipe (the same code as the build: permutation of the dimensions, direct sum, Kronecker product, "
             "Strassen block recombination, or block recombination along a submitted plan in `submissions/`, see `tools/recombine.py`), "
             "checks the result exactly with `check.py`, compares the sha256 of the resulting JSON with "
             "the expected value, and only then writes `schemes/<name>.json.gz`. Downloaded files are parsed as data; nothing in them "
             "is executed. Only the Python standard library is needed.\n\n"
             "If you already hold clones of the sources, `--local-mirror DIR` takes the base files from `DIR` (layout below) and "
             "`--offline` forbids any download. Base files and intermediate results are kept in `rebuild-cache/`.\n\n"
             "The files you rebuild are for your own use; whether you may pass them on depends on the terms of their base files.\n\n")
    o.append("## `rebuild.csv`\n\n"
             "One row per pair (file, base file). Columns: `file`, `format`, `level` and `table_columns` (the columns of the table "
             "the file serves), `rank`, `ring`, `recipe`, `sha256` (of the uncompressed JSON of the file), `licence_flag`, "
             "`n_base_files`, and for each base file: `base_url` (repository), `base_commit`, `base_path` (path in the repository), "
             "`base_raw_url`, `base_sha256` (of the file content; of the decompressed content when `base_upstream_gzip` is `yes`), "
             "`base_terms` (the terms as we read them), `base_local_path` (its place in the mirror layout). An empty `base_sha256` means "
             "the base file was not in our mirror when the entry was added (it was published after the commit the table was built from; "
             "`base_commit` names the commit it was read from by the submitter) and its bytes were not recorded; for such a file "
             "`tools/rebuild.py` checks the scheme read from it against the canonical form recorded in the submission instead.\n\n"
             "`third-party-files.csv` has the same columns for the files that are distributed.\n\n")
    o.append("## Mirror layout, and rebuilding the whole table from the sources\n\n"
             "The build reads the sources from a folder `ext/`:\n\n")
    for folder in ("dronperminov_FastMatrixMultiplication", "avivorly_matmul-explicit-schemes",
                   "solven-eu_matmulcatalog_schemes", "compxed_fmm-4x4x6", "solven-eu_matmulcatalog",
                   "Sedoglavic_fmm_digest"):
        s = S.SOURCES[folder]
        o.append("* `ext/%s/repo/` - clone of %s at commit `%s`\n" % (folder, s["url"], s["commit"]))
    s = S.SOURCES["gsidebottom_mat_mul"]
    o.append("* `ext/gsidebottom_mat_mul/unpacked/` - the %d files of %s (commit `%s`) listed in `tools/sources.py`, "
             "gunzipped, each under its own file name\n" % (len(S.GSIDEBOTTOM_FILES), s["url"], s["commit"]))
    o.append("* `ext/lille_site/index.html` - the index page of https://fmm.univ-lille.fr/ (used for the comparison only), and "
             "optionally `ext/lille_site/tensors/<format>_tensor.mpl`\n\n")
    o.append("Then, with at most the number of processes you give to the first step:\n\n"
             "    python3 -I tools/ingest.py 2        # parse and check every upstream file -> work/ingest.jsonl\n"
             "    python3 -I tools/closure.py         # best recipe per format and ring     -> work/plan.json\n"
             "    python3 -I tools/materialise.py     # write and check every file          -> schemes/, work/cells.jsonl\n"
             "    python3 -I tools/report.py          # table.csv, table.md, compare.csv\n"
             "    python3 -I tools/release_lists.py   # rebuild.csv, this file, the notices\n"
             "    ./verify_all.sh\n\n"
             "`materialise.py` writes all %d files, including the ones that are not distributed here.\n\n" % len(files))
    o.append("## The %d files\n\n" % len(reb))
    o.append("Flag 1 = built from a third-party copy whose origin terms we could not establish; "
             "flag 2 = built from a source that states no licence; flag 3 = built only from files licensed by their publisher, "
             "at least one of which embeds parts whose terms are not established. Full sha256 values and the base files are in `rebuild.csv`.\n\n")
    o.append("| file | rank | ring | recipe | sha256 (first 16) | base files | flag |\n|:--|--:|:--|:--|:--|--:|--:|\n")
    for r in reb:
        o.append("| `%s` | %d | %s | %s | `%s` | %d | %d |\n" % (
            r["file"], r["rank"], r["ring"], r["recipe"], r["sha256"][:16], len(r["leaves"]), flag(r)))
    open(os.path.join(ROOT, "REBUILD.md"), "w").write("".join(o))

    # ------------------------------------------------- THIRD-PARTY-NOTICES.md
    by_group_inc = collections.defaultdict(set)
    by_group_reb = collections.defaultdict(set)
    base_inc = collections.defaultdict(set)
    for r in inc:
        for b in base_rows(r):
            by_group_inc[b["_group"]].add(r["file"])
            base_inc[b["_group"]].add(b["base_local_path"])
    for r in reb:
        for b in base_rows(r):
            by_group_reb[b["_group"]].add(r["file"])

    def merged(prefix):
        fs, bs, rb = set(), set(), set()
        for g in set(by_group_inc) | set(by_group_reb):
            if g == prefix or g.startswith(prefix):
                fs |= by_group_inc.get(g, set())
                bs |= base_inc.get(g, set())
                rb |= by_group_reb.get(g, set())
        return sorted(fs), sorted(bs), sorted(rb)

    def names(fs):
        return ", ".join("`%s`" % os.path.basename(f) for f in fs)

    P = S.SOURCES["dronperminov_FastMatrixMultiplication"]
    A = S.SOURCES["avivorly_matmul-explicit-schemes"]
    C = S.SOURCES["solven-eu_matmulcatalog_schemes"]
    G = S.SOURCES["gsidebottom_mat_mul"]
    X = S.SOURCES["compxed_fmm-4x4x6"]
    n = []
    n.append("# Third-party notices\n\n")
    n.append("The scheme files in `schemes/` are derived from scheme files published by other people. This file names each "
             "source, its licence, where it was read (URL and commit) and the files here that derive from it. The licence texts "
             "and notices are in `licenses/`. `third-party-files.csv` gives, for every distributed file, each base file with its "
             "path, commit and sha256.\n\n"
             "**Changes made.** No file of a source is distributed unchanged. Every file in `schemes/` was produced by "
             "re-encoding a source scheme in the full format described in `README.md` (expanding sparse or addition-reduced "
             "layouts, converting the index convention), permuting its three dimensions, and, where the recipe in `table.csv` "
             "says so, combining several schemes by direct sum, Kronecker product or Strassen block recombination. "
             "The recipe and the base files of each file are in `table.csv`.\n\n"
             "**Credit.** The schemes are the work of the authors named below and of the authors they name in turn. "
             "This repository makes no priority claim for any entry.\n\n")
    fs, bs, rb = merged("perminov:results")
    n.append("## 1. Andrew Perminov, FastMatrixMultiplication\n\n"
             "* URL: %s, commit `%s`\n"
             "* Licence: MIT License, Copyright (c) 2025 Andrew Perminov. Text: `licenses/perminov-FastMatrixMultiplication-LICENSE.txt`\n"
             "* Used here: %d files of the repository's own results (`schemes/results/`), from which %d distributed files derive.\n"
             "* The repository also holds copies of other authors' schemes under `schemes/known/`. That folder carries no licence "
             "file, so no file derived from it is distributed here (see `REBUILD.md`).\n\n"
             "Distributed files derived from it (%d):\n\n%s\n\n" % (P["url"], P["commit"], len(bs), len(fs), len(fs), names(fs)))
    fs, bs, rb = merged("avivorly:")
    folders = sorted(set(b.split("/")[2] for b in bs))
    n.append("## 2. Aviv Orly, matmul-explicit-schemes\n\n"
             "* URL: %s, commit `%s`\n"
             "* Licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. "
             "Text: `licenses/avivorly-matmul-explicit-schemes-LICENSE.txt`\n"
             "* Notices: the repository's NOTICE and the NOTICE of each folder we used (%s) are reproduced in `licenses/avivorly/`. "
             "They name the schemes of other authors that its files are built from, and state that a part taken from a named "
             "source stays under that source's own terms. Read them before reusing these files.\n"
             "* Only files that its PROVENANCE.tsv records as constructed without scheme inputs (`inputs` = `none`) are used "
             "for distributed files. Files derived from its other schemes, which are built from schemes of other authors, "
             "are not distributed here (see `REBUILD.md` and `distribution-exclusions.csv`).\n"
             "* Used here: %d files, from which %d distributed files derive.\n\n"
             "Distributed files derived from it (%d):\n\n%s\n\n"
             % (A["url"], A["commit"], ", ".join("`%s`" % f for f in folders), len(bs), len(fs), len(fs), names(fs)))
    fs, bs, rb = merged("matmulcatalog_schemes:")
    n.append("## 3. matmulcatalog_schemes (Benoit Chatain Lacelle and the matmulcatalog contributors)\n\n"
             "* URL: %s, commit `%s`. Attribute as: \"matmulcatalog (Benoit Chatain Lacelle and contributors), "
             "https://github.com/solven-eu/matmulcatalog\".\n"
             "* Licence of the project's own data (derived and constructed schemes, bud and margin bases): CC BY 4.0. "
             "Text: `licenses/matmulcatalog_schemes-LICENSE.txt`, notice: `licenses/matmulcatalog_schemes-NOTICE.txt`\n"
             "* Its imported third-party files (`schemes/known/`, `schemes/curated/`, files named `fmm-lille_*`) keep their own "
             "terms; no file derived from them is distributed here. Of its own data, only the files it constructs directly "
             "(`schemes/constructed/`, Hopcroft-Kerr constructions) are used for distributed files; files derived from its "
             "derived, bud-base and margin-base files used by the table are not distributed (`distribution-exclusions.csv`).\n"
             "* Used here: %d files of the project's own data, from which %d distributed files derive.\n\n"
             "Distributed files derived from it (%d):\n\n%s\n\n" % (C["url"], C["commit"], len(bs), len(fs), len(fs), names(fs)))
    fs, bs, rb = merged("gsidebottom")
    n.append("## 4. Greg Sidebottom, mat_mul\n\n"
             "* URL: %s, commit `%s`\n"
             "* Licence: Apache License, Version 2.0. Text: `licenses/gsidebottom-mat_mul-LICENSE.txt`. The repository has no NOTICE file.\n"
             "* Used here: %d of its scheme files, from which %d distributed files derive. The files here are modified forms of "
             "them (see \"Changes made\" above). Its file `oblique/13x14x15_1643_rational/13x14x15_m1643_Q.json.gz` "
             "says in its `note` field that it was obtained by deletions from a scheme of LITA in Perminov's collection; "
             "the file derived from it is not distributed here.\n"
             "* Its `*/base/` folders hold other authors' schemes kept as inputs; no file derived from them is distributed here.\n\n"
             "Distributed files derived from it (%d):\n\n%s\n\n" % (G["url"], G["commit"], len(bs), len(fs), len(fs), names(fs)))
    n.append("## Sources from which nothing is distributed\n\n"
             "The table also uses the following material. No file derived from it is in `schemes/`; the %d files concerned are "
             "listed in `REBUILD.md` with their recipes and hashes.\n\n" % len(reb))
    n.append("* Bartosz Paprzycki, fmm-4x4x6, %s, commit `%s`: the repository grants no licence.\n" % (X["url"], X["commit"]))
    n.append("* Alexandre Sedoglavic, FMM catalogue, https://fmm.univ-lille.fr/ : no licence stated. Its schemes were read as the "
             "copies in Perminov's `schemes/known/tensor/` and as the `fmm-lille_*` files of matmulcatalog_schemes.\n")
    n.append("* The copies of other authors' schemes in Perminov's `schemes/known/` (the origins are listed in that repository's "
             "README), in matmulcatalog_schemes `schemes/known/` and in gsidebottom/mat_mul `*/base/`: terms of the origins not "
             "established by us.\n\n")
    n.append("| group of base files | files in the table that depend on it (not distributed) |\n|:--|--:|\n")
    for g in sorted(by_group_reb):
        if not by_group_inc.get(g):
            n.append("| `%s` | %d |\n" % (g, len(by_group_reb[g])))
    n.append("\n## Rank values used for the comparison\n\n"
             "`compare.csv` quotes rank values (numbers only, no scheme data) from Perminov's `docs/ranks.md`, from the index page of "
             "fmm.univ-lille.fr and %s (commit `%s`), and from the comparison files of %s (commit `%s`).\n"
             % (S.SOURCES["Sedoglavic_fmm_digest"]["url"], S.SOURCES["Sedoglavic_fmm_digest"]["commit"],
                S.SOURCES["solven-eu_matmulcatalog"]["url"], S.SOURCES["solven-eu_matmulcatalog"]["commit"]))
    open(os.path.join(ROOT, "THIRD-PARTY-NOTICES.md"), "w").write("".join(n))
    print("files: %d  distributed: %d  rebuild-only: %d" % (len(files), len(inc), len(reb)))


if __name__ == "__main__":
    main()
