# Verified table of upper bounds for small matrix multiplication rank

Author: Srikanth Putumbaka

Cite as: S. Putumbaka, Verified table of upper bounds for small matrix multiplication rank, v1.0.0 (2026). DOI 10.5281/zenodo.25777012

## What this is

For every format `n1 x n2 x n3` with `2 <= n1 <= n2 <= n3 <= 16` (680 formats) the table gives the smallest number of
multiplications for which there is an **explicit scheme file that passes an exact check**, in three coefficient classes:
`ZT` (coefficients -1, 0, 1), `Z` (integers), `Q` (rationals). A ZT scheme also counts for Z and Q.

These are **upper bounds only** on the rank of the matrix multiplication tensor. **No optimality claim and no priority
claim is made.** Every entry comes from schemes published by other people, either directly or by a plain derivation
(sum, product, block recombination); **derived entries are credited to the authors of their base schemes.**

## Files

* `table.md`, `table.csv` - the table: rank per ring, recipe, scheme file, sha256, number of coefficients checked,
  licence flag, whether the file is distributed, and the base files of every entry.
* `schemes/` - 732 explicit scheme files, gzip-compressed JSON in the "full format" (keys `n`, `m`, `z2`, `u`, `v`, `w`;
  `w` is indexed `k*n1+i`, i.e. C transposed). The sha256 values in the tables are those of the uncompressed JSON.
* `REBUILD.md`, `rebuild.csv`, `tools/rebuild.py` - the other 443 files of the table are not distributed, because the terms
  of at least one of their base files, or of a part embedded in one, do not clearly permit it
  (`distribution-exclusions.csv` lists the licensed base files excluded for the second reason). They are listed with rank, recipe, sha256 and the exact
  origin of every base file, and are rebuilt and verified locally with one command.
* `compare.csv` - the table next to three public tables, with flags.
* `check.py` - the exact checker (Python standard library only). `verify_all.sh` - re-checks every file of the table.
  `VERIFY-OUTPUT.md` - the output of the last run.
* `THIRD-PARTY-NOTICES.md`, `third-party-files.csv`, `licenses/` - sources, licences and notices.
* `FINDINGS.md` - what did not verify, or needed special handling, in the public collections.
* `CONTRIBUTING.md`, `CONTRIBUTORS.md` - how to submit a scheme, and who did. `submissions/` - the plans and
  component lists of submitted derived schemes (`tools/recombine.py` rebuilds them). `CHANGELOG.md` - what changed when.
* `tools/` - the scripts that build the table. `work/plan.json`, `work/cells.jsonl` - the recipe of every cell and the
  record of every file written. `tests/` - test files for the checker.

## How every entry is verified

A scheme with `m` products is three matrices `u`, `v`, `w`. It is correct exactly when, for all index triples `(a, b, c)`,

    sum_r u[r][a] * v[r][b] * w[r][c]  =  1 if (a, b, c) = (i*n2+j, j*n3+k, k*n1+i),  0 otherwise.

`check.py` evaluates this identity for **all** `(n1*n2)*(n2*n3)*(n3*n1)` triples with exact integer arithmetic
(rationals are cleared by the common denominator of each matrix; Python integers do not overflow). No floating point,
no sampling, no modular reduction. Dense schemes are summed in a packed form whose exactness is proved in the source
comment; `--reference` forces the plain triple loop. The checker accepts Strassen's 2x2x2 scheme and rejects corrupted
copies (`tests/`).

No cell is listed without such a file. The build verifies each scheme in memory before writing it. `verify_all.sh`
re-reads every file present, compares its sha256 with the table, and checks it again.

## How to re-run

    ./verify_all.sh                                   # every file in schemes/, one process
    python3 -I check.py schemes/3x3x3_m23_ZT.json.gz  # one file
    python3 -I check.py --reference schemes/10x11x12_m844_Q.json.gz

    python3 -I tools/rebuild.py --all                 # fetch the base files and rebuild the files not distributed
    ./verify_all.sh                                   # now checks all 1175 files

Python 3.9 or later; nothing to install. Last run of `verify_all.sh` on the distributed files: `files in table: 1175  checked: 732  failed: 0  rebuild-only, not present: 443  coefficients checked: 763954363  seconds: 73`.
Rebuilding the whole table from the sources is described in `REBUILD.md`.

## How the table is built

1. **Ingest.** Every explicit scheme file with all dimensions at most 16 found in the sources below is parsed as data and
   checked exactly; 6,646 files passed. Files that fail are not used (`FINDINGS.md`).
2. **Closure.** For each format and ring, the best bound reachable from the verified schemes (and the naive schemes) by:
   (a) the six permutations of the dimensions; (b) direct sums along one dimension, `<n,m,p1+p2> <= <n,m,p1> + <n,m,p2>`;
   (c) Kronecker products; (d) Strassen's seven products on a 2x2 block partition with unequal block sizes.
   Formats are processed by increasing volume, so the result is the fixed point of these four rules.
3. **Materialise.** Each cell is written as an explicit file and checked.
4. **Submissions.** A scheme submitted to the repository (`CONTRIBUTING.md`) replaces the cell of its format and ring when
   it is lower and passes the exact check. Submitted derived schemes are kept as plans in `submissions/` and are rebuilt
   from the published component schemes by `tools/recombine.py`; such rows carry the submitter's name in `table.md`.

When two recipes give the same rank, the build prefers the one whose base files come from sources with a stated licence,
so a cell can show a derivation even though a published file of the same rank exists; `compare.csv` lists the best
published file per format. Other constructions (restriction of a larger scheme, other outer schemes, merging of products,
change of basis) are not implemented, so lower ranks published as recipes only are not in the table.

## Comparison with the public tables (read 2026-12-29)

| compared with | ours lower | equal | ours higher |
|:--|--:|--:|--:|
| Perminov `docs/ranks.md`, ZT | 19 | 661 | 0 |
| Perminov `docs/ranks.md`, Z | 21 | 659 | 0 |
| Perminov `docs/ranks.md`, Q | 60 | 620 | 0 |
| Lille index (website; digest where the page has no row), against our Q | 181 | 499 | 0 |
| matmulcatalog comparison file, Z | 243 | 437 | 0 |
| matmulcatalog comparison file, Q | 312 | 368 | 0 |

"Lower" does not mean new. Most differences exist because one public table has not yet absorbed files published
elsewhere. The stricter count is the number of cells where our verified file is below **every** explicit public file we
read for that format: ZT 18, Z 20, Q 48 cells. All of them are plain derivations (sums, Kronecker products, Strassen
blocks, and the block recombinations submitted on 2026-12-29 in three batches, see `CHANGELOG.md`) from published schemes,
listed in `compare.csv` (columns `derived_below_all_public_files_*`). Other people may already have published the same
derivations in places we did not read. The public tables are compared as read at the commits below; later changes to
them are noted in `CHANGELOG.md`.

The tables compared, as read on 2026-12-29:

| table | location | commit |
|:--|:--|:--|
| Perminov, `docs/ranks.md` | github.com/dronperminov/FastMatrixMultiplication | `bb85115ce90fbe1c11597a5a035ff69c70957aab` |
| Lille catalogue, index page | fmm.univ-lille.fr | page sha256 `9cfa357e2d950285c24540e8dce6f9f1b325156af1280ed7a41f3691dc4e297b` |
| Lille catalogue, digest `fmm_sota.json` | github.com/Sedoglavic/fmm_digest | `292ac448da19ffbcaa4df8a9a425dc78834e2d5a` |
| matmulcatalog, `docs/comparison/` | github.com/solven-eu/matmulcatalog | `89514bcbd31d706e2e5df185ba8dbf8b131cb302` |

## Sources and credit

| source | location | commit read | terms |
|:--|:--|:--|:--|
| Andrew Perminov, FastMatrixMultiplication - own results, and a collection of other authors' schemes (AlphaTensor, AlphaEvolve, Kauers-Moosbauer flip graphs, Kauers et al. meta flip graphs, LITA, and the contributors named in its README) | github.com/dronperminov/FastMatrixMultiplication | `bb85115ce90fbe1c11597a5a035ff69c70957aab` | MIT |
| Aviv Orly, matmul-explicit-schemes | github.com/avivorly/matmul-explicit-schemes | `5409bc96ac7af970e59cacd66c7bc1a17c6e843f` | CC BY 4.0 |
| Benoit Chatain Lacelle and contributors, matmulcatalog_schemes | github.com/solven-eu/matmulcatalog_schemes | `2bcd58c76315e0d6a55ec136bbdd531a483121e2` | CC BY 4.0 for the project's own data |
| Greg Sidebottom, mat_mul | github.com/gsidebottom/mat_mul | `a39a5b6cb900de9a6f461277a1b99b5418b37bcd` | Apache-2.0 |
| Bartosz Paprzycki, fmm-4x4x6 | github.com/compxed/fmm-4x4x6 | `a275ea506180f52ed01badd5bd4354420a3bb2f1` | no licence granted |
| Alexandre Sedoglavic, FMM catalogue | fmm.univ-lille.fr, github.com/Sedoglavic/fmm_digest | `292ac448da19ffbcaa4df8a9a425dc78834e2d5a` | no licence stated |

Every row of `table.csv` names the base files it is built from, and `THIRD-PARTY-NOTICES.md` lists, per source, the
files here that derive from it. The credit for every entry belongs to the authors of those schemes.
If an attribution is wrong or incomplete, please open an issue.

## Licence

Code (`check.py`, `verify_all.sh`, `tools/`, `tests/`): MIT, see `LICENSE`. The tables and our own contribution to the
derived scheme files: CC BY 4.0, see `LICENSE-DATA`. The underlying schemes remain under the licences of their sources,
see `THIRD-PARTY-NOTICES.md`.

Copyright 2026 Srikanth Putumbaka.
