#!/usr/bin/env python3
"""Rebuild scheme files of the table that are not distributed here.

For each requested file this script
  1. fetches the base files it is built from, from their original location
     at the recorded commit (or copies them from a local mirror), and checks
     the sha256 of each one against rebuild.csv;
  2. applies the recipe of work/plan.json (permutation, direct sum, Kronecker
     product, Strassen block recombination, or block recombination along a
     submitted plan in submissions/, see tools/recombine.py) with the same
     code as the build;
  3. checks the result exactly with check.py;
  4. compares the sha256 of the resulting JSON with the value in rebuild.csv
     and table.csv, and only then writes schemes/<name>.json.gz.

The downloaded files are read as data by the parsers of tools/mmlib.py;
nothing in them is executed.  Only the Python standard library is used.

Usage:
  python3 -I tools/rebuild.py --list
  python3 -I tools/rebuild.py schemes/3x4x9_m80_Q.json.gz [more files ...]
  python3 -I tools/rebuild.py --all
Options:
  --local-mirror DIR  take base files from DIR instead of the network; DIR has
                      the layout of ext/ described in REBUILD.md
  --offline           never use the network (fail if a base file is missing)
  --cache DIR         where fetched base files and intermediate results are
                      kept (default: rebuild-cache/ next to this folder's
                      README.md)
  --out DIR           where the rebuilt files are written (default: schemes/)
Exit status 0 iff every requested file was rebuilt and matched.
"""
import csv
import gzip
import hashlib
import json
import os
import shutil
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import mmlib as M  # noqa: E402
import materialise as MAT  # noqa: E402

MAX_DOWNLOAD = 200 * 1024 * 1024


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def read_list():
    """rebuild.csv -> {file: {format, level, rank, ring, recipe, sha256, bases: [...]}}"""
    out = {}
    with open(os.path.join(ROOT, "rebuild.csv"), newline="") as fh:
        for row in csv.DictReader(fh):
            e = out.setdefault(row["file"], {
                "format": row["format"], "level": row["level"], "rank": int(row["rank"]),
                "ring": row["ring"], "recipe": row["recipe"], "sha256": row["sha256"], "bases": []})
            e["bases"].append({"local": row["base_local_path"], "raw_url": row["base_raw_url"],
                               "sha256": row["base_sha256"], "gunzip": row["base_upstream_gzip"] == "yes",
                               "upstream_path": row["base_path"]})
    return out


def safe_rel(p):
    parts = p.split("/")
    if p.startswith("/") or any(x in ("", ".", "..") for x in parts):
        raise SystemExit("refusing unsafe path %r" % p)
    return os.path.join(*parts)


def fetch(base, ext_dir, mirror, offline):
    """Make ext_dir/<local path> exist with the recorded sha256.  Returns how
    it was obtained: 'cached', 'mirror' or 'download'."""
    rel = safe_rel(base["local"])
    dest = os.path.join(ext_dir, rel)
    if not base["sha256"]:
        # no sha256 recorded for this base file (rebuild.csv says why): the
        # recipe checks the canonical form of the scheme read from it instead
        if os.path.exists(dest):
            return "cached"
    elif os.path.exists(dest) and M.sha256_file(dest) == base["sha256"]:
        return "cached"
    data = None
    how = None
    if mirror:
        cands = [(os.path.join(mirror, rel), False)]
        folder = base["local"].split("/", 1)[0]
        cands.append((os.path.join(mirror, folder, "repo", safe_rel(base["upstream_path"])), base["gunzip"]))
        for path, gz in cands:
            if os.path.isfile(path):
                with open(path, "rb") as fh:
                    data = fh.read()
                if gz:
                    data = gzip.decompress(data)
                if not base["sha256"] or sha256_bytes(data) == base["sha256"]:
                    how = "mirror"
                    break
                data = None
    if data is None:
        if offline:
            raise SystemExit("base file not available offline: %s" % base["local"])
        url = base["raw_url"]
        if not url.startswith("https://raw.githubusercontent.com/"):
            raise SystemExit("unexpected URL %r" % url)
        req = urllib.request.Request(url, headers={"User-Agent": "rebuild.py"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = resp.read(MAX_DOWNLOAD + 1)
        if len(data) > MAX_DOWNLOAD:
            raise SystemExit("download too large: %s" % url)
        if base["gunzip"]:
            data = gzip.decompress(data)
        how = "download"
    got = sha256_bytes(data)
    if base["sha256"] and got != base["sha256"]:
        raise SystemExit("sha256 mismatch for base file %s\n  expected %s\n  got      %s"
                         % (base["local"], base["sha256"], got))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest + ".tmp", "wb") as fh:
        fh.write(data)
    os.replace(dest + ".tmp", dest)
    return how


def main(argv):
    mirror = None
    offline = False
    cache = os.path.join(ROOT, "rebuild-cache")
    out_dir = os.path.join(ROOT, "schemes")
    want = []
    do_all = do_list = False
    it = iter(argv)
    for a in it:
        if a == "--local-mirror":
            mirror = os.path.abspath(next(it))
        elif a == "--offline":
            offline = True
        elif a == "--cache":
            cache = os.path.abspath(next(it))
        elif a == "--out":
            out_dir = os.path.abspath(next(it))
        elif a == "--all":
            do_all = True
        elif a == "--list":
            do_list = True
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        elif a.startswith("-"):
            raise SystemExit("unknown option %s" % a)
        else:
            want.append(a)
    todo = read_list()
    if do_list:
        for f in sorted(todo):
            e = todo[f]
            print("%s  rank %d  %s  (%d base file%s)" % (f, e["rank"], e["recipe"], len(e["bases"]),
                                                       "" if len(e["bases"]) == 1 else "s"))
        print("%d files" % len(todo))
        return 0
    if do_all:
        want = sorted(todo)
    if not want:
        print(__doc__)
        return 2
    names = []
    for w in want:
        name = "schemes/" + os.path.basename(w)
        if not name.endswith(".gz"):
            name += ".gz"
        if name not in todo:
            raise SystemExit("%s is not in rebuild.csv (files distributed in schemes/ need no rebuild)" % w)
        names.append(name)

    ext_dir = os.path.join(cache, "ext")
    cells_dir = os.path.join(cache, "cells")
    os.makedirs(ext_dir, exist_ok=True)
    os.makedirs(cells_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    MAT.EXT = ext_dir
    MAT.CELLS = cells_dir
    with open(os.path.join(ROOT, "work", "plan.json")) as fh:
        plan = json.load(fh)
    B = MAT.Builder(plan)
    memo = {}
    bad = 0
    for name in names:
        e = todo[name]
        t0 = time.time()
        t = tuple(int(x) for x in e["format"].split("x"))
        try:
            leaves = B.leaves(e["level"], t, memo)
            listed = set((b["local"], b["sha256"]) for b in e["bases"])
            if set((p, h) for _, p, h in leaves) != listed:
                raise SystemExit("rebuild.csv and work/plan.json disagree on the base files of %s" % name)
            hows = [fetch(b, ext_dir, mirror, offline) for b in e["bases"]]
            dims, terms = B.get(e["level"], t)
            dense = M.to_dense(dims, terms)
            res = M.CHECK.check_scheme(dense)
            if not res["valid"]:
                raise SystemExit("rebuilt scheme FAILS the exact check (%d mismatches)" % res["mismatches"])
            if res["m"] != e["rank"] or tuple(res["n"]) != t:
                raise SystemExit("rebuilt scheme has format %s rank %d" % (res["n"], res["m"]))
            tmp = os.path.join(cache, "out.json.gz")
            M.dump_dense(dense, tmp)
            got = M.sha256_content(tmp)
            if got != e["sha256"]:
                os.remove(tmp)
                raise SystemExit("sha256 of the rebuilt file differs\n  expected %s\n  got      %s" % (e["sha256"], got))
            dest = os.path.join(out_dir, os.path.basename(name))
            shutil.move(tmp, dest)
            src = ", ".join("%d %s" % (hows.count(h), h) for h in ("download", "mirror", "cached") if h in hows)
            print("%s: REBUILT rank %d ring %s, exact check passed (%d coefficients), sha256 matches %s; "
                  "base files: %s; %.1f s" % (name, res["m"], res["ring"], res["checked"], got, src, time.time() - t0))
        except SystemExit as ex:
            bad += 1
            print("%s: FAILED: %s" % (name, ex))
        except Exception as ex:  # malformed data must not hide the other results
            bad += 1
            print("%s: FAILED: %s: %s" % (name, type(ex).__name__, ex))
    print("requested: %d  rebuilt and matched: %d  failed: %d" % (len(names), len(names) - bad, bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
