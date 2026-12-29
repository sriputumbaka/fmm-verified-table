#!/usr/bin/env python3
"""Re-check every scheme file listed in table.csv from disk:
sha256 (of the uncompressed JSON) matches, the file passes check.py exactly,
and its format, rank and ring class agree with the table.  Also runs the
checker self-tests.

Files marked "rebuild-only" in table.csv are not distributed (see
REBUILD.md); they are checked when present (after tools/rebuild.py) and
counted as "not present" otherwise.  A missing file marked "included" is a
failure.
Usage: python3 -I tools/verify_table.py [--reference]     (single process)
"""
import csv
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import check as CHECK  # noqa: E402

ORDER = {"ZT": 0, "Z": 1, "Q": 2}


def sha256(path):
    return hashlib.sha256(CHECK.read_bytes(path)).hexdigest()


def self_test():
    t = os.path.join(ROOT, "tests")
    exp = {"2x2x2_m7_strassen.json": True, "2x2x2_m7_strassen.json.gz": True,
           "2x2x2_m7_rational_rescaled.json": True,
           "2x2x2_m7_CORRUPTED.json": False, "2x2x2_m7_CORRUPTED_rational.json": False}
    for name, want in exp.items():
        for mode in ("reference", "packed"):
            got = CHECK.check_file(os.path.join(t, name), mode)["valid"]
            if got != want:
                raise SystemExit("SELF-TEST FAILED: %s (%s) valid=%s, expected %s" % (name, mode, got, want))
    print("self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), "
          "rejects corrupted files, in both modes")


def main():
    mode = "reference" if "--reference" in sys.argv else "auto"
    self_test()
    want = {}  # file -> (sha, format, rank, set of levels)
    with open(os.path.join(ROOT, "table.csv")) as fh:
        for row in csv.DictReader(fh):
            for L in ("ZT", "Z", "Q"):
                f = row[L + "_file"]
                e = want.setdefault(f, {"sha": row[L + "_sha256"], "format": row["format"],
                                        "rank": int(row[L]), "levels": [],
                                        "dist": row.get(L + "_distribution", "included")})
                if e["sha"] != row[L + "_sha256"] or e["rank"] != int(row[L]) or e["format"] != row["format"]:
                    raise SystemExit("table.csv inconsistent for %s" % f)
                e["levels"].append(L)
    bad = 0
    total = 0
    checked_files = 0
    absent = 0
    t0 = time.time()
    log = open(os.path.join(ROOT, "verify_all.log"), "w")
    for f in sorted(want):
        e = want[f]
        path = os.path.join(ROOT, f)
        msg = None
        if e["dist"] == "rebuild-only" and not os.path.exists(path):
            absent += 1
            log.write("%s NOT PRESENT (rebuild-only)\n" % f)
            continue
        checked_files += 1
        try:
            if sha256(path) != e["sha"]:
                msg = "sha256 mismatch"
            else:
                res = CHECK.check_file(path, mode)
                total += res["checked"]
                if not res["valid"]:
                    msg = "INVALID (%d mismatches)" % res["mismatches"]
                elif "%dx%dx%d" % tuple(res["n"]) != e["format"] or res["m"] != e["rank"]:
                    msg = "format/rank differ from table"
                elif any(ORDER[res["ring"]] > ORDER[L] for L in e["levels"]):
                    msg = "ring class %s not allowed for column(s) %s" % (res["ring"], e["levels"])
                else:
                    log.write("%s VALID rank %d ring %s checked %d mode %s\n"
                              % (f, res["m"], res["ring"], res["checked"], res["mode"]))
        except (OSError, EOFError, ValueError, CHECK.SchemeError) as ex:
            msg = "error: %s" % ex
        if msg:
            bad += 1
            print("FAIL %s: %s" % (f, msg))
            log.write("%s FAIL %s\n" % (f, msg))
    summary = ("files in table: %d  checked: %d  failed: %d  rebuild-only, not present: %d  "
               "coefficients checked: %d  seconds: %d"
               % (len(want), checked_files, bad, absent, total, time.time() - t0))
    log.write(summary + "\n")
    print(summary)
    print("ALL PRESENT FILES VERIFIED" if bad == 0 else "VERIFICATION FAILED")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
