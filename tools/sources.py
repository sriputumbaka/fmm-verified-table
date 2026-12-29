"""The upstream sources: where each one lives, the commit that was read, and
the terms it states.  Paths of base files in table.csv, rebuild.csv and
work/plan.json are written as  <local folder>/repo/<path inside the
repository>  (the layout of ext/ described in REBUILD.md)."""

SOURCES = {
    "dronperminov_FastMatrixMultiplication": {
        "tag": "perminov",
        "credit": "Andrew Perminov, FastMatrixMultiplication",
        "url": "https://github.com/dronperminov/FastMatrixMultiplication",
        "commit": "bb85115ce90fbe1c11597a5a035ff69c70957aab",
    },
    "avivorly_matmul-explicit-schemes": {
        "tag": "avivorly",
        "credit": "Aviv Orly, matmul-explicit-schemes",
        "url": "https://github.com/avivorly/matmul-explicit-schemes",
        "commit": "5409bc96ac7af970e59cacd66c7bc1a17c6e843f",
    },
    "solven-eu_matmulcatalog_schemes": {
        "tag": "mmc",
        "credit": "matmulcatalog (Benoit Chatain Lacelle and contributors)",
        "url": "https://github.com/solven-eu/matmulcatalog_schemes",
        "commit": "2bcd58c76315e0d6a55ec136bbdd531a483121e2",
    },
    "gsidebottom_mat_mul": {
        "tag": "gsidebottom",
        "credit": "Greg Sidebottom, mat_mul",
        "url": "https://github.com/gsidebottom/mat_mul",
        "commit": "a39a5b6cb900de9a6f461277a1b99b5418b37bcd",
    },
    "compxed_fmm-4x4x6": {
        "tag": "compxed",
        "credit": "Bartosz Paprzycki, fmm-4x4x6",
        "url": "https://github.com/compxed/fmm-4x4x6",
        "commit": "a275ea506180f52ed01badd5bd4354420a3bb2f1",
    },
    # read for the comparison only (no scheme file is taken from these)
    "solven-eu_matmulcatalog": {
        "tag": "mmc-main",
        "credit": "matmulcatalog (Benoit Chatain Lacelle and contributors)",
        "url": "https://github.com/solven-eu/matmulcatalog",
        "commit": "89514bcbd31d706e2e5df185ba8dbf8b131cb302",
    },
    "Sedoglavic_fmm_digest": {
        "tag": "lille-digest",
        "credit": "Alexandre Sedoglavic, fmm_digest",
        "url": "https://github.com/Sedoglavic/fmm_digest",
        "commit": "292ac448da19ffbcaa4df8a9a425dc78834e2d5a",
    },
}

# gsidebottom/mat_mul: only these 26 files (all dimensions <= 16) were read.
# Upstream path -> they are stored, gunzipped where needed, as
# ext/gsidebottom_mat_mul/unpacked/<file name without .gz>.
GSIDEBOTTOM_FILES = [
    "oblique/13x14x15_1643_rational/13x14x15_m1643_Q.json.gz",
    "oblique/base/3x4x7_m63_rational.json",
    "oblique/base/4x4x4_m48_201.json",
    "products/base/3x3x6_m40_DPS-accurate.json",
    "schemes/11x13x16_1444_dyadic/11x13x16_m1444_Q.json.gz",
    "schemes/12x13x13_1275_rational/12x13x13_m1275_Q.json.gz",
    "schemes/13x13x14_1477_rational/13x13x14_m1477_Q.json.gz",
    "schemes/13x13x15_1577_rational/13x13x15_m1577_Q.json.gz",
    "schemes/13x14x14_1538_rational/13x14x14_m1538_Q.json.gz",
    "schemes/13x14x14_1564_rational/13x14x14_m1564_Q.json.gz",
    "schemes/13x14x15_1645_rational/13x14x15_m1645_Q.json.gz",
    "schemes/13x14x16_1805_ternary/13x14x16_m1805_ZT.json.gz",
    "schemes/13x15x15_1762_rational/13x15x15_m1762_Q.json.gz",
    "schemes/13x15x15_1763_rational/13x15x15_m1763_Q.json.gz",
    "schemes/14x14x15_1715_rational/14x14x15_m1715_Q.json.gz",
    "schemes/14x15x15_1842_rational/14x15x15_m1842_Q.json.gz",
    "schemes/15x16x16_2200_rational/15x16x16_m2200_Q.json.gz",
    "schemes/15x16x16_2202_rational/15x16x16_m2202_Q.json.gz",
    "schemes/4x11x13_397_dyadic/4x11x13_m397_Q.json.gz",
    "schemes/4x11x14_426_integer/4x11x14_m426_Q.json.gz",
    "schemes/4x11x16_477_dyadic/4x11x16_m477_Q.json.gz",
    "schemes/4x13x14_498_dyadic/4x13x14_m498_Q.json.gz",
    "schemes/8x11x13_749_dyadic/8x11x13_m749_Q.json.gz",
    "schemes/9x11x11_705_dyadic/9x11x11_m705_Q.json.gz",
    "schemes/9x11x15_953_rational/9x11x15_m953_Q.json.gz",
    "schemes/9x11x16_987_dyadic/9x11x16_m987_Q.json.gz",
]


# Base files read at a different commit of their repository than the one in
# SOURCES (files added to the collection after the commit the table was built
# from).  local path -> commit.
COMMIT_OVERRIDES = {
    "dronperminov_FastMatrixMultiplication/repo/schemes/results/Q/3x4x8_m72_Q.json":
        "28f5876c6f31eef50c03b5f72991104df2bd1dbb",
}


def upstream(local_path):
    """local base-file path -> dict(folder, url, commit, path, raw_url, gunzip).
    'gunzip' is True when the upstream file is gzip-compressed and the sha256
    we record is that of its decompressed content."""
    folder, _, rest = local_path.partition("/")
    src = SOURCES[folder]
    gunzip = False
    if folder == "gsidebottom_mat_mul":
        if not rest.startswith("unpacked/"):
            raise ValueError("unexpected path %r" % local_path)
        name = rest[len("unpacked/"):]
        hits = [p for p in GSIDEBOTTOM_FILES if p.rsplit("/", 1)[-1] in (name, name + ".gz")]
        if len(hits) != 1:
            raise ValueError("no upstream path known for %r" % local_path)
        path = hits[0]
        gunzip = path.endswith(".gz")
    else:
        if not rest.startswith("repo/"):
            raise ValueError("unexpected path %r" % local_path)
        path = rest[len("repo/"):]
    owner_repo = src["url"][len("https://github.com/"):]
    commit = COMMIT_OVERRIDES.get(local_path, src["commit"])
    return {"folder": folder, "tag": src["tag"], "credit": src["credit"], "url": src["url"],
            "commit": commit, "path": path, "gunzip": gunzip,
            "raw_url": "https://raw.githubusercontent.com/%s/%s/%s" % (owner_repo, commit, path)}


def terms(local_path):
    """(class, text): class 0 = the publisher states terms that permit
    redistribution of the file; 1 = third-party copy, terms of the origin not
    established; 2 = the origin states no licence.  Same rule as
    closure.licence_class."""
    import os
    import re
    folder = local_path.split("/", 1)[0]
    p = local_path
    if folder == "gsidebottom_mat_mul":
        if re.match(r"^\d+x\d+x\d+_m\d+_(Q|Z|ZT)\.json$", os.path.basename(p)):
            return 0, "Apache-2.0"
        return 1, "third-party scheme kept as an input in an Apache-2.0 repository; terms of the origin not established"
    if folder == "dronperminov_FastMatrixMultiplication":
        if "/schemes/results/" in p:
            return 0, "MIT"
        if "/known/tensor/" in p:
            return 2, "copy of a fmm.univ-lille.fr file; the origin states no licence"
        if "/known/compxed/" in p:
            return 2, "copy of a compxed/fmm-4x4x6 file; the origin grants no licence"
        return 1, "third-party copy; the folder carries no licence file; terms of the origin not established"
    if folder == "avivorly_matmul-explicit-schemes":
        return 0, "CC BY 4.0"
    if folder == "solven-eu_matmulcatalog_schemes":
        if "fmm-lille" in os.path.basename(p):
            return 2, "re-representation of a fmm.univ-lille.fr scheme; the origin states no licence"
        if any(("/schemes/%s/" % d) in p for d in ("derived", "constructed", "bud-bases", "margin-bases")):
            return 0, "CC BY 4.0 (project's own data)"
        return 1, "imported third-party file; terms of the origin not established"
    if folder == "compxed_fmm-4x4x6":
        return 2, "no licence granted"
    return 2, "no licence stated"


def exclusions():
    """Base files that are licensed by their publisher but embed, by their own
    provenance record, parts from sources whose terms are not established.
    Files derived from them are not distributed.  {local path: reason}"""
    import csv
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "distribution-exclusions.csv")
    with open(path, newline="") as fh:
        return {r["base_local_path"]: r["reason"] for r in csv.DictReader(fh)}


def distributed(cell, excl):
    """A table file is distributed iff every base file comes from a publisher
    stating terms that permit it (licence class 0) and none is excluded."""
    return cell["lic"] == 0 and not any(leaf[1] in excl for leaf in cell["leaves"])
