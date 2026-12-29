#!/usr/bin/env python3
"""Ingest every explicit scheme file from the downloaded sources (data only),
verify each exactly with check.check_scheme, and append one JSON record per
file to work/ingest.jsonl.  Resumable.  Usage: python3 -I tools/ingest.py [procs]
"""
import json
import multiprocessing as mp
import os
import re
import signal
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import mmlib as M  # noqa: E402

EXT = os.path.join(ROOT, "ext")
OUT = os.path.join(ROOT, "work", "ingest.jsonl")
MAXDIM = 16
TIMEOUT = 1800
FMT_RE = re.compile(r"(?<!\d)(\d{1,2})x(\d{1,2})x(\d{1,2})(?!\d)")


def enumerate_files():
    """Yield (source, relpath-under-ext, note-or-None).  note != None means
    the file is skipped without parsing, for the stated reason."""
    P = "dronperminov_FastMatrixMultiplication/repo/schemes"
    for dp, dn, fn in os.walk(os.path.join(EXT, P)):
        dn.sort()
        names = set(fn)
        for f in sorted(fn):
            rel = os.path.relpath(os.path.join(dp, f), EXT)
            ext = f.rsplit(".", 1)[-1].lower()
            if dp == os.path.join(EXT, P) and f in ("status.json", "reduced_known.json"):
                continue
            if ext == "txt":
                stem = f[:-4]
                dup = (stem + ".json") in names
                yield ("perminov", rel, "skipped: .txt duplicate of sibling .json" if dup
                       else "skipped: .txt format not parsed (no sibling .json)")
                continue
            if ext == "m" and (f[:-2] + ".json") in names:
                yield ("perminov", rel, "skipped: .m duplicate of sibling .json")
                continue
            if ext == "npz":
                yield ("perminov", rel, "skipped: binary .npz not parsed")
                continue
            if ext in ("json", "m", "mpl", "exp"):
                yield ("perminov", rel, None)
            else:
                yield ("perminov", rel, "skipped: unknown extension")
    for src, sub in (("compxed", "compxed_fmm-4x4x6/repo/schemes"),
                     ("avivorly", "avivorly_matmul-explicit-schemes/repo"),
                     ("mmc", "solven-eu_matmulcatalog_schemes/repo")):
        for dp, dn, fn in os.walk(os.path.join(EXT, sub)):
            dn[:] = sorted(d for d in dn if d != ".git")
            for f in sorted(fn):
                if not f.endswith(".json") or f == "matmulcatalog-index.json":
                    continue
                rel = os.path.relpath(os.path.join(dp, f), EXT)
                mo = FMT_RE.search(f)
                if not mo:
                    yield (src, rel, "skipped: no format in file name")
                elif max(map(int, mo.groups())) > MAXDIM:
                    yield (src, rel, "skipped: a dimension exceeds 16 (from file name)")
                else:
                    yield (src, rel, None)


def enumerate_lille():
    d = os.path.join(EXT, "lille_site", "tensors")
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".mpl"):
                yield ("lille", os.path.relpath(os.path.join(d, f), EXT), None)


def enumerate_gsidebottom():
    d = os.path.join(EXT, "gsidebottom_mat_mul", "unpacked")
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".json"):
                yield ("gsidebottom", os.path.relpath(os.path.join(d, f), EXT), None)


class _Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise _Timeout()


def work(job):
    src, rel = job
    path = os.path.join(EXT, rel)
    rec = {"source": src, "path": rel, "size": os.path.getsize(path)}
    t0 = time.time()
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(TIMEOUT)
    try:
        rec["sha256"] = M.sha256_file(path)
        cands = M.load_candidates(path)
        tried = []
        ok = False
        for tag, dense in cands:
            n = dense["n"]
            if max(n) > MAXDIM:
                rec.update(status="skipped", reason="a dimension exceeds 16", n=n)
                ok = None
                break
            res = M.CHECK.check_scheme(dense)
            tried.append((tag, res["mismatches"]))
            if res["valid"]:
                rec.update(status="valid", convention=tag, n=res["n"], m=res["m"],
                           ring=res["ring"], zero_rows=res["zero_rows"], mode=res["mode"],
                           z2_flag=bool(dense.get("z2", False)))
                ok = True
                break
        if ok is False:
            d0 = cands[0][1]
            rec.update(status="invalid", n=d0.get("n"), m=d0.get("m"),
                       z2_flag=bool(d0.get("z2", False)), tried=tried)
        if ok is not None and cands:
            for k in ("fields", "field", "source"):
                v = cands[0][1].get(k)
                if isinstance(v, (str, list)) and len(str(v)) < 200:
                    rec["decl_" + k] = v
    except _Timeout:
        rec.update(status="error", reason="timeout after %ds" % TIMEOUT)
    except MemoryError:
        rec.update(status="error", reason="MemoryError")
    except M.LoadError as e:
        msg = str(e)
        if msg.startswith("skip: "):
            rec.update(status="skipped", reason=msg[6:300])
        else:
            rec.update(status="error", reason="LoadError: " + msg[:300])
    except Exception as e:  # malformed data must never stop the run
        rec.update(status="error", reason="%s: %s" % (type(e).__name__, str(e)[:300]))
    finally:
        signal.alarm(0)
    rec["seconds"] = round(time.time() - t0, 2)
    return rec


def main():
    procs = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    done = set()
    if os.path.exists(OUT):
        with open(OUT) as fh:
            for line in fh:
                done.add(json.loads(line)["path"])
    jobs = []
    with open(OUT, "a") as out:
        for src, rel, note in list(enumerate_files()) + list(enumerate_lille()) + list(enumerate_gsidebottom()):
            if rel in done:
                continue
            if note:
                out.write(json.dumps({"source": src, "path": rel, "status": "skipped", "reason": note}) + "\n")
            else:
                jobs.append((src, rel))
        out.flush()
        jobs.sort(key=lambda j: os.path.getsize(os.path.join(EXT, j[1])))
        print("jobs:", len(jobs), flush=True)
        t0 = time.time()
        with mp.Pool(procs, maxtasksperchild=50) as pool:
            for i, rec in enumerate(pool.imap_unordered(work, jobs, chunksize=1)):
                out.write(json.dumps(rec) + "\n")
                out.flush()
                if rec["status"] != "valid" or i % 250 == 0:
                    print(i, round(time.time() - t0), rec["status"], rec["path"], rec.get("reason", ""), flush=True)
    print("done", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
