# Findings in the upstream collections

While reading the public collections we checked every explicit scheme file with all dimensions at most 16 exactly
(35,549 files listed, 6,646 verified, see the counts at the end). This file lists what did not verify or needed special
handling. It is a factual record for the maintainers and users of those collections; most items are not errors.
Paths are inside the named repository at the named commit. Read on 2026-12-29.

Every item can be reproduced with a clone of the repository at that commit and

    python3 -I tools/check_upstream.py [--mod2] <path to the file>

which parses the file as data and runs the exact check of `check.py` for each index convention the loader recognises.

## 1. 39 files that verify modulo 2 only

* Repository: https://github.com/solven-eu/matmulcatalog_schemes, commit `2bcd58c76315e0d6a55ec136bbdd531a483121e2`
* Status: **correct as labelled.** Each file declares `"fields": ["F2"]` and lists `Z` and `Q` under `"fields_not"`. Our check
  agrees with both.
* Correction, 2 January 2027: version 1.0.0 of this file said that these files also carry `"z2": false`. They do not. The
  mistake was ours.
* What the checker reported: with the entries read as integers, the identity fails for the number of coefficients shown
  (of `(n1*n2)*(n2*n3)*(n3*n1)` in total), in the file's own index convention (`w` indexed `k*n1+i`). Reduced modulo 2, all 39 verify.
* Not used in the table.

| path | format | rank | coefficients that differ over Z | modulo 2 |
|:--|:--|--:|--:|:--|
| `schemes/known/section2/2x2x2-r7-alphatensor_F2-89207d8.json` | 2x2x2 | 7 | 24 of 64 | valid |
| `schemes/known/section2/alphatensor_F2-2x2x2_m7_a24.json` | 2x2x2 | 7 | 24 of 64 | valid |
| `schemes/known/section3/2x2x3-r11-alphatensor_F2-279f789.json` | 2x2x3 | 11 | 27 of 144 | valid |
| `schemes/known/section4/2x2x4-r14-alphatensor_F2-bc40a31.json` | 2x2x4 | 14 | 86 of 256 | valid |
| `schemes/known/section5/2x2x5-r18-alphatensor_F2-c719c84.json` | 2x2x5 | 18 | 76 of 400 | valid |
| `schemes/known/section6/2x2x6-r21-flips_mod2-fd5d719.json` | 2x2x6 | 21 | 254 of 576 | valid |
| `schemes/known/section3/2x3x3-r15-alphatensor_F2-0ef6ae7.json` | 2x3x3 | 15 | 79 of 324 | valid |
| `schemes/known/section4/2x3x4-r20-alphatensor_F2-6b333d5.json` | 2x3x4 | 20 | 98 of 576 | valid |
| `schemes/known/section5/2x3x5-r25-alphatensor_F2-99c8a99.json` | 2x3x5 | 25 | 135 of 900 | valid |
| `schemes/known/section6/2x3x6-r30-flips_mod2-5ac45f3.json` | 2x3x6 | 30 | 792 of 1296 | valid |
| `schemes/known/section4/2x4x4-r26-alphatensor_F2-515bd64.json` | 2x4x4 | 26 | 181 of 1024 | valid |
| `schemes/known/section5/2x4x5-r33-alphatensor_F2-734a5a4.json` | 2x4x5 | 33 | 237 of 1600 | valid |
| `schemes/known/section6/2x4x6-r39-flips_mod2-9d87733.json` | 2x4x6 | 39 | 1954 of 2304 | valid |
| `schemes/known/section5/2x5x5-r40-alphatensor_F2-b029645.json` | 2x5x5 | 40 | 325 of 2500 | valid |
| `schemes/known/section6/2x5x6-r48-flips_mod2-1d22f25.json` | 2x5x6 | 48 | 1598 of 3600 | valid |
| `schemes/known/section6/2x6x6-r56-flips_mod2-9616f06.json` | 2x6x6 | 56 | 3158 of 5184 | valid |
| `schemes/known/section3/3x3x3-r23-alphatensor_F2-3c9f5dd.json` | 3x3x3 | 23 | 130 of 729 | valid |
| `schemes/known/section4/3x3x4-r29-alphatensor_F2-718d01f.json` | 3x3x4 | 29 | 136 of 1296 | valid |
| `schemes/known/section5/3x3x5-r36-alphatensor_F2-a36eef6.json` | 3x3x5 | 36 | 308 of 2025 | valid |
| `schemes/known/section6/3x3x6-r42-flips_mod2-526f865.json` | 3x3x6 | 42 | 2008 of 2916 | valid |
| `schemes/known/section4/3x4x4-r38-alphatensor_F2-4b631ff.json` | 3x4x4 | 38 | 259 of 2304 | valid |
| `schemes/known/section5/3x4x5-r47-alphatensor_F2-6ff64e1.json` | 3x4x5 | 47 | 334 of 3600 | valid |
| `schemes/known/section6/3x4x6-r56-flips_mod2-ddbb30f.json` | 3x4x6 | 56 | 2421 of 5184 | valid |
| `schemes/known/section5/3x5x5-r58-alphatensor_F2-84728a0.json` | 3x5x5 | 58 | 539 of 5625 | valid |
| `schemes/known/section6/3x5x6-r71-flips_mod2-3c3b3e9.json` | 3x5x6 | 71 | 2557 of 8100 | valid |
| `schemes/known/section6/3x6x6-r86-flips_mod2-992a82d.json` | 3x6x6 | 86 | 2542 of 11664 | valid |
| `schemes/known/section4/4x4x4-r47-alphatensor_F2-258e5b7.json` | 4x4x4 | 47 | 465 of 4096 | valid |
| `schemes/known/section4/4x4x4-r47-flips_mod2-743622e.json` | 4x4x4 | 47 | 1588 of 4096 | valid |
| `schemes/known/section5/4x4x5-r60-flips_mod2-e7a8ee8.json` | 4x4x5 | 60 | 2502 of 6400 | valid |
| `schemes/known/section5/4x4x5-r63-alphatensor_F2-6dbc98d.json` | 4x4x5 | 63 | 560 of 6400 | valid |
| `schemes/known/section6/4x4x6-r74-flips_mod2-12cd074.json` | 4x4x6 | 74 | 4423 of 9216 | valid |
| `schemes/known/section5/4x5x5-r76-alphatensor_F2-d3a75ba.json` | 4x5x5 | 76 | 677 of 10000 | valid |
| `schemes/known/section6/4x5x6-r93-flips_mod2-ea7fe91.json` | 4x5x6 | 93 | 6071 of 14400 | valid |
| `schemes/known/section6/4x6x6-r116-flips_mod2-441489b.json` | 4x6x6 | 116 | 7251 of 20736 | valid |
| `schemes/known/section5/5x5x5-r95-flips_mod2-98639c2.json` | 5x5x5 | 95 | 1330 of 15625 | valid |
| `schemes/known/section5/5x5x5-r96-alphatensor_F2-cbdd8c3.json` | 5x5x5 | 96 | 1043 of 15625 | valid |
| `schemes/known/section6/5x5x6-r116-flips_mod2-6cd8a90.json` | 5x5x6 | 116 | 8368 of 22500 | valid |
| `schemes/known/section6/5x6x6-r144-flips_mod2-3b6a4ed.json` | 5x6x6 | 144 | 10327 of 32400 | valid |
| `schemes/known/section6/6x6x6-r164-flips_mod2-1efdbf3.json` | 6x6x6 | 164 | 15459 of 46656 | valid |

Reproduce, for example:

    python3 -I tools/check_upstream.py --mod2 schemes/known/section2/2x2x2-r7-alphatensor_F2-89207d8.json
    -> [json-full] INVALID over Q: format 2x2x2 rank 7 ring ZT, 24 of 64 coefficients differ; modulo 2: VALID

## 2. One file with floating point entries

* Repository: https://github.com/solven-eu/matmulcatalog_schemes, commit `2bcd58c76315e0d6a55ec136bbdd531a483121e2`
* Path: `schemes/bud-bases/section7/fmm-lille_3x5x7_r79_a1513.json` (sha256 `d054b8ef8b7119db7e7ba7e7452ead615f1b42bf10d15a51c34654211bee9234`)
* The file declares `"field": "Q"` and `"fields": ["F2", "Q", "R", "C"]` for a 3x5x7 scheme with 79 products. Its coefficient
  lists contain the JSON numbers `0.3333333333333333` and `-0.3333333333333333`, which are not exact rationals.
* What the checker reported: `SchemeError: non-integral float entry -0.3333333333333333`. The file was rejected as not exact
  data and not checked further. We did not test whether it verifies when these entries are read as 1/3 and -1/3.
* Not used in the table.

Reproduce:

    python3 -I tools/check_upstream.py schemes/bud-bases/section7/fmm-lille_3x5x7_r79_a1513.json
    -> NOT EXACT DATA: SchemeError: non-integral float entry -0.3333333333333333

## 3. Two `.exp` files with irregular lines

* Repository: https://github.com/dronperminov/FastMatrixMultiplication, commit `bb85115ce90fbe1c11597a5a035ff69c70957aab` (copies of files of another author; the
  folder name gives the origin)
* `schemes/known/jakobmoosbauer_symmetric_flips/555m93_lifted.exp`: lines 40, 41 and 42 have unbalanced or misplaced
  parentheses (for example line 40: `(-a13 (-b13 + b33 - b53) (+c11 - ... - c45))`), and line 93 (`a33 b33 c33`) has none.
* `schemes/known/jakobmoosbauer_symmetric_flips/666m153_lifted.exp`: lines 38, 73, 97 and 100 wrap the whole product in one
  extra pair of parentheses with the first factor unparenthesised (for example line 38: `(-a55(+b56-b66)(-c65-c66))`).
* Status: **format irregularity only.** A strict parser that expects three parenthesised factors per line rejects these lines.
  Read with the parentheses dropped and the terms grouped by variable letter, both files verify exactly
  (5x5x5 with 93 products and 6x6x6 with 153 products, integer coefficients).
* Neither file is used in the table.

Reproduce:

    python3 -I tools/check_upstream.py schemes/known/jakobmoosbauer_symmetric_flips/555m93_lifted.exp
    -> [exp-c[k][i]] VALID over Q: format 5x5x5 rank 93 ring Z, 0 of 15625 coefficients differ

## 4. Maple files of the Lille catalogue: entries written as expressions

* Files: the `*_tensor.mpl` files of https://fmm.univ-lille.fr/ as copied in
  https://github.com/dronperminov/FastMatrixMultiplication, commit `bb85115ce90fbe1c11597a5a035ff69c70957aab`, folder `schemes/known/tensor/` (680 files with all dimensions at most 16)
* Some matrix entries are not plain numbers but unevaluated arithmetic, for example `-0+1`, `-(1*1-0*1)`, `1**2*0`, `1/8`.
  Our first parser, which accepted numbers only, rejected 46 files for this reason.
* Status: **format note, not an error.** Evaluated exactly (integer and rational arithmetic, no `eval`), all 680 files verify.

## 5. Lille catalogue, format 13x14x15: the index and the downloadable file differ

* The index page of https://fmm.univ-lille.fr/ (read 2026-12-29, sha256 of the page
  `9cfa357e2d950285c24540e8dce6f9f1b325156af1280ed7a41f3691dc4e297b`) lists rank 1643 for 13x14x15 and credits
  Sidebottom 2026 with a link to https://github.com/gsidebottom/mat_mul.
* The tensor file offered for that format, `13x14x15_tensor.mpl.bz2` (sha256 of the decompressed file
  `7723328782d8413b32ee910011238e7d1af104c52b89aa7dec9cf4cf4d3f9e85`), is a valid scheme with 1681 products.
* The scheme with 1643 products is in gsidebottom/mat_mul (`oblique/13x14x15_1643_rational/13x14x15_m1643_Q.json.gz`,
  commit `a39a5b6cb900de9a6f461277a1b99b5418b37bcd`); it verifies exactly and is the one the table uses.

Reproduce:

    python3 -I tools/check_upstream.py 13x14x15_tensor.mpl
    -> [mpl-C[k][i]] VALID over Q: format 13x14x15 rank 1681 ring Z, 0 of 7452900 coefficients differ

## 6. `fmm_digest` and the Lille index page list different ranks for 80 formats

* https://github.com/Sedoglavic/fmm_digest, commit `292ac448da19ffbcaa4df8a9a425dc78834e2d5a`, file `fmm_sota.json` (`createdAt` 2026-12-16), against the index
  page of https://fmm.univ-lille.fr/ read on 2026-12-29.
* For 80 formats with all dimensions at most 16 the index page lists a lower rank than the digest (for example 2x7x11:
  digest 120, page 117). In no format is the digest lower.
* Status: **the digest is an older snapshot.** `compare.csv` uses the page, and the digest only where the page has no row.

## 7. Files that were not checked, and why

Not problems of the sources; listed so that the counts are complete.

* matmulcatalog_schemes (commit `2bcd58c76315e0d6a55ec136bbdd531a483121e2`): 3 files with complex coefficients
  (`schemes/known/section4/4x4x4-r48-alphaevolve-a426d87.json`, `schemes/known/section7/3x4x7-r63-alphaevolve-0595447.json`,
  `schemes/known/section4/4x4x4-r48-kaporin_2024-8a17320.json`) are not schemes over Q; 4,138 files are recipe-only stubs
  with no coefficients; 47 are marked non-bilinear; 17 JSON files have no scheme keys.
* FastMatrixMultiplication: 1,908 `.m` and 255 `.txt` files have a sibling `.json` of the same name and were assumed to be
  duplicates of it; 2 binary `.npz` files were not parsed.
* compxed/fmm-4x4x6 (commit `a275ea506180f52ed01badd5bd4354420a3bb2f1`): `schemes/6x7x112_m3024_ZT.json` was skipped by our file-name pattern, which allows
  dimensions of at most two digits; it is outside the range of the table in any case.
* Files with a dimension above 16 were skipped by file name: 4,508 in avivorly/matmul-explicit-schemes, 111 in
  compxed/fmm-4x4x6, 17,873 in matmulcatalog_schemes.

## Counts

| source | verified | failed the exact check over Q | not exact data | skipped |
|:--|--:|--:|--:|--:|
| avivorly/matmul-explicit-schemes | 311 | 0 | 0 | 4,508 |
| compxed/fmm-4x4x6 | 24 | 0 | 0 | 112 |
| gsidebottom/mat_mul (26 files read) | 26 | 0 | 0 | 0 |
| fmm.univ-lille.fr (one file read directly) | 1 | 0 | 0 | 0 |
| solven-eu/matmulcatalog_schemes | 740 | 39 (item 1) | 1 (item 2) | 22,078 |
| dronperminov/FastMatrixMultiplication | 5,544 | 0 | 0 | 2,165 |
| total | 6,646 | 39 | 1 | 28,863 |

No file of FastMatrixMultiplication, matmul-explicit-schemes, fmm-4x4x6 or mat_mul that we parsed failed the exact check.
