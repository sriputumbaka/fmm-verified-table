#!/usr/bin/env python3
"""Run both exact modes of check.py (reference and packed) on every table
file for which the reference loop is cheap, and confirm they agree; also
corrupt one coefficient of each such file and confirm both modes reject it
with the same mismatch count.  Usage: python3 -I tools/crosscheck_modes.py"""
import json
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import check as C  # noqa: E402

random.seed(20261229)
n = agree = rejected = 0
skipped = 0
for f in sorted(os.listdir(os.path.join(ROOT, "schemes"))):
    path = os.path.join(ROOT, "schemes", f)
    raw = C.read_bytes(path)
    if len(raw) > 3_000_000:
        skipped += 1
        continue
    d = json.loads(raw.decode("utf-8"))
    a = C.check_scheme(d, "auto")
    if a["mode"] != "reference":
        skipped += 1
        continue
    b = C.check_scheme(d, "packed")
    n += 1
    if a["valid"] and b["valid"] and a["mismatches"] == b["mismatches"] == 0:
        agree += 1
    else:
        print("DISAGREE", f, a, b)
    key = random.choice("uvw")
    r = random.randrange(d["m"])
    c = random.randrange(len(d[key][r]))
    d[key][r][c] = 1 if d[key][r][c] == 0 else 0
    a = C.check_scheme(d, "reference")
    b = C.check_scheme(d, "packed")
    if (not a["valid"]) and (not b["valid"]) and a["mismatches"] == b["mismatches"]:
        rejected += 1
    else:
        print("CORRUPTION NOT HANDLED IDENTICALLY", f, key, r, c, a, b)
print("files cross-checked: %d  both modes valid: %d  corrupted copies rejected identically by both: %d  not cross-checked (dense/large): %d"
      % (n, agree, rejected, skipped))
