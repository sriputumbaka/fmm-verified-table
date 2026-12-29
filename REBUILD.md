# Files that are not distributed, and how to rebuild them

The table has 1175 scheme files. 732 are in `schemes/`. The other 443 are **not distributed**: each is built from at least one base file whose publisher states no licence, or which is a copy of a third party's file whose terms we could not establish, or which is licensed by its publisher but, by its own provenance record, embeds parts from such sources (`distribution-exclusions.csv` lists these 144 base files with the reason). For these we publish the rank, the recipe, the sha256 of the file, and the exact location and sha256 of every base file, so that anyone can fetch the base files from their original location and reconstruct the file. The ranks themselves are in `table.md` like all the others.

## Rebuild

    python3 -I tools/rebuild.py --list
    python3 -I tools/rebuild.py schemes/3x4x9_m80_Q.json.gz
    python3 -I tools/rebuild.py --all
    ./verify_all.sh

`tools/rebuild.py` downloads each base file from `raw.githubusercontent.com` at the commit recorded below, checks its sha256, applies the recipe (the same code as the build: permutation of the dimensions, direct sum, Kronecker product, Strassen block recombination, or block recombination along a submitted plan in `submissions/`, see `tools/recombine.py`), checks the result exactly with `check.py`, compares the sha256 of the resulting JSON with the expected value, and only then writes `schemes/<name>.json.gz`. Downloaded files are parsed as data; nothing in them is executed. Only the Python standard library is needed.

If you already hold clones of the sources, `--local-mirror DIR` takes the base files from `DIR` (layout below) and `--offline` forbids any download. Base files and intermediate results are kept in `rebuild-cache/`.

The files you rebuild are for your own use; whether you may pass them on depends on the terms of their base files.

## `rebuild.csv`

One row per pair (file, base file). Columns: `file`, `format`, `level` and `table_columns` (the columns of the table the file serves), `rank`, `ring`, `recipe`, `sha256` (of the uncompressed JSON of the file), `licence_flag`, `n_base_files`, and for each base file: `base_url` (repository), `base_commit`, `base_path` (path in the repository), `base_raw_url`, `base_sha256` (of the file content; of the decompressed content when `base_upstream_gzip` is `yes`), `base_terms` (the terms as we read them), `base_local_path` (its place in the mirror layout). An empty `base_sha256` means the base file was not in our mirror when the entry was added (it was published after the commit the table was built from; `base_commit` names the commit it was read from by the submitter) and its bytes were not recorded; for such a file `tools/rebuild.py` checks the scheme read from it against the canonical form recorded in the submission instead.

`third-party-files.csv` has the same columns for the files that are distributed.

## Mirror layout, and rebuilding the whole table from the sources

The build reads the sources from a folder `ext/`:

* `ext/dronperminov_FastMatrixMultiplication/repo/` - clone of https://github.com/dronperminov/FastMatrixMultiplication at commit `bb85115ce90fbe1c11597a5a035ff69c70957aab`
* `ext/avivorly_matmul-explicit-schemes/repo/` - clone of https://github.com/avivorly/matmul-explicit-schemes at commit `5409bc96ac7af970e59cacd66c7bc1a17c6e843f`
* `ext/solven-eu_matmulcatalog_schemes/repo/` - clone of https://github.com/solven-eu/matmulcatalog_schemes at commit `2bcd58c76315e0d6a55ec136bbdd531a483121e2`
* `ext/compxed_fmm-4x4x6/repo/` - clone of https://github.com/compxed/fmm-4x4x6 at commit `a275ea506180f52ed01badd5bd4354420a3bb2f1`
* `ext/solven-eu_matmulcatalog/repo/` - clone of https://github.com/solven-eu/matmulcatalog at commit `89514bcbd31d706e2e5df185ba8dbf8b131cb302`
* `ext/Sedoglavic_fmm_digest/repo/` - clone of https://github.com/Sedoglavic/fmm_digest at commit `292ac448da19ffbcaa4df8a9a425dc78834e2d5a`
* `ext/gsidebottom_mat_mul/unpacked/` - the 26 files of https://github.com/gsidebottom/mat_mul (commit `a39a5b6cb900de9a6f461277a1b99b5418b37bcd`) listed in `tools/sources.py`, gunzipped, each under its own file name
* `ext/lille_site/index.html` - the index page of https://fmm.univ-lille.fr/ (used for the comparison only), and optionally `ext/lille_site/tensors/<format>_tensor.mpl`

Then, with at most the number of processes you give to the first step:

    python3 -I tools/ingest.py 2        # parse and check every upstream file -> work/ingest.jsonl
    python3 -I tools/closure.py         # best recipe per format and ring     -> work/plan.json
    python3 -I tools/materialise.py     # write and check every file          -> schemes/, work/cells.jsonl
    python3 -I tools/report.py          # table.csv, table.md, compare.csv
    python3 -I tools/release_lists.py   # rebuild.csv, this file, the notices
    ./verify_all.sh

`materialise.py` writes all 1175 files, including the ones that are not distributed here.

## The 443 files

Flag 1 = built from a third-party copy whose origin terms we could not establish; flag 2 = built from a source that states no licence; flag 3 = built only from files licensed by their publisher, at least one of which embeds parts whose terms are not established. Full sha256 values and the base files are in `rebuild.csv`.

| file | rank | ring | recipe | sha256 (first 16) | base files | flag |
|:--|--:|:--|:--|:--|--:|--:|
| `schemes/2x3x3_m15_ZT.json.gz` | 15 | ZT | base 3x3x2:15 | `fd7c3a9e9dd3426a` | 1 | 3 |
| `schemes/2x4x4_m26_ZT.json.gz` | 26 | ZT | base 4x4x2:26 | `eab62081582960ce` | 1 | 3 |
| `schemes/2x4x5_m32_Q.json.gz` | 32 | Q | base 2x4x5:32 | `d4afac828a02725b` | 1 | 1 |
| `schemes/2x4x14_m90_ZT.json.gz` | 90 | ZT | base 2x4x14:90 | `887506f931051cc9` | 1 | 3 |
| `schemes/2x5x5_m40_ZT.json.gz` | 40 | ZT | base 5x2x5:40 | `957ea1f7d338c553` | 1 | 3 |
| `schemes/2x5x11_m86_ZT.json.gz` | 86 | ZT | base 2x5x11:86 | `17074970d3e3d23a` | 1 | 1 |
| `schemes/2x7x8_m85_ZT.json.gz` | 85 | ZT | base 2x7x8:85 | `0d91803c1d05e0f9` | 1 | 1 |
| `schemes/2x7x10_m109_ZT.json.gz` | 109 | ZT | base 2x7x10:109 | `7755b9ae48d3ce2a` | 1 | 1 |
| `schemes/2x7x13_m140_ZT.json.gz` | 140 | ZT | base 2x7x13:140 | `b0d4febc631456e7` | 1 | 1 |
| `schemes/2x7x14_m150_ZT.json.gz` | 150 | ZT | base 2x7x14:150 | `c938c0cbceaa66f5` | 1 | 1 |
| `schemes/2x7x15_m161_ZT.json.gz` | 161 | ZT | base 2x7x15:161 | `154c72cc8828d774` | 1 | 1 |
| `schemes/2x7x16_m170_ZT.json.gz` | 170 | ZT | base 2x7x16:170 | `fe1f249d712303b9` | 1 | 1 |
| `schemes/2x8x8_m97_ZT.json.gz` | 97 | ZT | base 2x8x8:97 | `6fc10f1a450bc130` | 1 | 1 |
| `schemes/2x8x9_m109_ZT.json.gz` | 109 | ZT | base 2x8x9:109 | `2014a38881f4a2df` | 1 | 1 |
| `schemes/2x8x10_m124_ZT.json.gz` | 124 | ZT | base 2x8x10:124 | `94ddfca03af2c440` | 1 | 1 |
| `schemes/2x8x11_m136_ZT.json.gz` | 136 | ZT | base 2x8x11:136 | `bb29b3849a25b00a` | 1 | 1 |
| `schemes/2x8x11_m133_Z.json.gz` | 133 | Z | base 2x8x11:133 | `bfa7f34d1d29380e` | 1 | 1 |
| `schemes/2x8x12_m148_ZT.json.gz` | 148 | ZT | base 2x8x12:148 | `fe32219626dc1170` | 1 | 1 |
| `schemes/2x8x13_m160_ZT.json.gz` | 160 | ZT | base 2x8x13:160 | `1392d82d3f3d1079` | 1 | 1 |
| `schemes/2x8x14_m170_ZT.json.gz` | 170 | ZT | base 2x8x14:170 | `84eae5c390db3c04` | 1 | 1 |
| `schemes/2x8x15_m182_ZT.json.gz` | 182 | ZT | base 2x8x15:182 | `4bd8391e83582f00` | 1 | 1 |
| `schemes/2x8x16_m194_ZT.json.gz` | 194 | ZT | base 2x8x16:194 | `1abd9ce2671e5ce3` | 1 | 1 |
| `schemes/2x9x9_m123_ZT.json.gz` | 123 | ZT | base 2x9x9:123 | `1904d40c671ef90a` | 1 | 1 |
| `schemes/2x9x10_m136_Z.json.gz` | 136 | Z | base 2x9x10:136 | `9b7b65ffca2f3eec` | 1 | 1 |
| `schemes/2x9x12_m167_ZT.json.gz` | 167 | ZT | base 2x9x12:167 | `857d05fd220edbf0` | 1 | 1 |
| `schemes/2x9x13_m180_ZT.json.gz` | 180 | ZT | base 2x9x13:180 | `0122d59d17d0290d` | 1 | 1 |
| `schemes/2x9x14_m194_ZT.json.gz` | 194 | ZT | base 2x9x14:194 | `b7a523f65a6809f7` | 1 | 1 |
| `schemes/2x9x15_m207_ZT.json.gz` | 207 | ZT | base 2x9x15:207 | `bbb5f6509b75fb14` | 1 | 1 |
| `schemes/2x9x16_m218_ZT.json.gz` | 218 | ZT | base 2x9x16:218 | `c52aeacbe5b51e9b` | 1 | 1 |
| `schemes/2x10x10_m154_ZT.json.gz` | 154 | ZT | base 2x10x10:154 | `d9c5165cc324e36f` | 1 | 1 |
| `schemes/2x10x10_m151_Z.json.gz` | 151 | Z | base 2x10x10:151 | `9c0b122ccae7c348` | 1 | 1 |
| `schemes/2x10x11_m170_ZT.json.gz` | 170 | ZT | base 2x10x11:170 | `cf378ba0aeff4c90` | 1 | 1 |
| `schemes/2x10x11_m164_Z.json.gz` | 164 | Z | base 2x10x11:164 | `e84a974ee8487223` | 1 | 1 |
| `schemes/2x10x12_m184_ZT.json.gz` | 184 | ZT | base 2x10x12:184 | `986246bbf7c36c16` | 1 | 1 |
| `schemes/2x11x12_m203_ZT.json.gz` | 203 | ZT | base 2x11x12:203 | `07dae83f4906a92a` | 1 | 1 |
| `schemes/2x11x15_m256_ZT.json.gz` | 256 | ZT | base 2x11x15:256 | `14366564f5f5cdeb` | 1 | 1 |
| `schemes/2x11x16_m259_Z.json.gz` | 259 | Z | base 2x11x16:259 | `ec1355171ff73d78` | 1 | 1 |
| `schemes/2x12x14_m259_ZT.json.gz` | 259 | ZT | base 2x12x14:259 | `0adeea6e6915ceb6` | 1 | 1 |
| `schemes/2x12x15_m278_ZT.json.gz` | 278 | ZT | base 2x12x15:278 | `4bd646b670429a3b` | 1 | 1 |
| `schemes/2x12x15_m267_Z.json.gz` | 267 | Z | base 2x12x15:267 | `ff0c761bc08ef5d3` | 1 | 1 |
| `schemes/2x12x16_m295_ZT.json.gz` | 295 | ZT | base 2x12x16:295 | `07990071fa5d5099` | 1 | 1 |
| `schemes/2x13x13_m255_Z.json.gz` | 255 | Z | base 2x13x13:255 | `62af822be36f0e30` | 1 | 1 |
| `schemes/2x13x14_m280_ZT.json.gz` | 280 | ZT | base 2x13x14:280 | `3ecfc6a642e39d2f` | 1 | 1 |
| `schemes/2x13x14_m268_Z.json.gz` | 268 | Z | base 2x13x14:268 | `c08d4d7c733ddcae` | 1 | 1 |
| `schemes/2x13x15_m300_ZT.json.gz` | 300 | ZT | base 2x13x15:300 | `1c8b539f5afbd5e4` | 1 | 1 |
| `schemes/2x13x16_m318_ZT.json.gz` | 318 | ZT | base 2x13x16:318 | `cf438ab3d73ab553` | 1 | 1 |
| `schemes/2x14x14_m300_ZT.json.gz` | 300 | ZT | base 2x14x14:300 | `285c7b4900899f3a` | 1 | 1 |
| `schemes/2x14x14_m288_Z.json.gz` | 288 | Z | base 2x14x14:288 | `0c8f23c771c61748` | 1 | 1 |
| `schemes/2x14x15_m319_ZT.json.gz` | 319 | ZT | base 2x14x15:319 | `0aa4ae5f48a012c7` | 1 | 1 |
| `schemes/2x14x15_m306_Z.json.gz` | 306 | Z | base 2x14x15:306 | `9f436db1a70c0e77` | 1 | 1 |
| `schemes/2x14x16_m338_ZT.json.gz` | 338 | ZT | base 2x14x16:338 | `78cef4dfab1634e8` | 1 | 1 |
| `schemes/2x15x15_m343_ZT.json.gz` | 343 | ZT | base 2x15x15:343 | `ad53e6eca23732e7` | 1 | 1 |
| `schemes/2x15x16_m364_ZT.json.gz` | 364 | ZT | base 2x15x16:364 | `dd889fa488dafc49` | 1 | 1 |
| `schemes/2x16x16_m388_ZT.json.gz` | 388 | ZT | base 2x16x16:388 | `bc382683eabbbd77` | 1 | 1 |
| `schemes/3x3x6_m40_Q.json.gz` | 40 | Q | base 3x3x6:40 | `0bdd13dd4bfac689` | 1 | 3 |
| `schemes/3x3x8_m55_Q.json.gz` | 55 | Q | 2x3x3:15 + 3x3x6:40 | `8b95cae181cd4252` | 2 | 3 |
| `schemes/3x3x12_m80_Q.json.gz` | 80 | Q | 3x3x6:40 + 3x3x6:40 | `f88267fed647021a` | 1 | 3 |
| `schemes/3x3x13_m89_Q.json.gz` | 89 | Q | 1x3x3:9 + 3x3x12:80 | `18ced260c188b756` | 1 | 3 |
| `schemes/3x3x14_m95_Q.json.gz` | 95 | Q | 2x3x3:15 + 3x3x12:80 | `77f791a56dc44f57` | 2 | 3 |
| `schemes/3x3x15_m103_Q.json.gz` | 103 | Q | 3x3x3:23 + 3x3x12:80 | `b78997f1414bd510` | 2 | 3 |
| `schemes/3x3x16_m109_Q.json.gz` | 109 | Q | 3x3x4:29 + 3x3x12:80 | `a3507a2ad1b10e8d` | 2 | 3 |
| `schemes/3x4x7_m63_Q.json.gz` | 63 | Q | base 3x4x7:63 | `57ecc36ab0c51935` | 1 | 1 |
| `schemes/3x4x9_m80_Q.json.gz` | 80 | Q | base 3x4x9:80 | `c97b43c045f07584` | 1 | 2 |
| `schemes/3x4x10_m90_Q.json.gz` | 90 | Q | base 3x4x10:90 | `c143f6d3764e339f` | 1 | 2 |
| `schemes/3x4x11_m100_Q.json.gz` | 100 | Q | base 3x4x11:100 | `11c9f92b2cbb323e` | 1 | 2 |
| `schemes/3x4x13_m117_Q.json.gz` | 117 | Q | 3x4x6:54 + 3x4x7:63 | `6e1a8cd577859191` | 2 | 1 |
| `schemes/3x4x14_m126_Q.json.gz` | 126 | Q | 3x4x7:63 + 3x4x7:63 | `945df7f726ab004c` | 1 | 1 |
| `schemes/3x4x15_m134_Q.json.gz` | 134 | Q | base 3x4x15:134 | `9f7066fbfce9c509` | 1 | 2 |
| `schemes/3x4x16_m143_Q.json.gz` | 143 | Q | base 3x4x16:143 | `b4c270d24a309578` | 1 | 2 |
| `schemes/3x5x12_m134_Q.json.gz` | 134 | Q | base 3x5x12:134 | `86125256fd588f56` | 1 | 3 |
| `schemes/3x5x13_m146_Q.json.gz` | 146 | Q | base 3x5x13:146 | `7f11fa33bfe3f35e` | 1 | 3 |
| `schemes/3x5x15_m165_Q.json.gz` | 165 | Q | base 3x5x15:165 | `c26e6b93228a069a` | 1 | 2 |
| `schemes/3x6x6_m80_Q.json.gz` | 80 | Q | 3x3x6:40 + 3x3x6:40 | `2d4076c1a8f32e3b` | 1 | 3 |
| `schemes/3x6x7_m94_Q.json.gz` | 94 | Q | 3x3x6:40 + 3x4x6:54 | `ef3ac0c16123b018` | 2 | 3 |
| `schemes/3x6x9_m120_Q.json.gz` | 120 | Q | 3x3x6:40 + 3x6x6:80 | `9545180a19b06ba2` | 1 | 3 |
| `schemes/3x6x10_m134_Q.json.gz` | 134 | Q | 3x3x6:40 + 3x6x7:94 | `4152897ae6d49cbf` | 2 | 3 |
| `schemes/3x6x11_m148_Q.json.gz` | 148 | Q | 3x3x6:40 + 3x6x8:108 | `03589c6db7bdc35b` | 2 | 3 |
| `schemes/3x6x12_m160_Q.json.gz` | 160 | Q | 3x3x12:80 + 3x3x12:80 | `3d838eeb93b5c45a` | 1 | 3 |
| `schemes/3x6x13_m174_Q.json.gz` | 174 | Q | 3x3x6:40 + 3x6x10:134 | `ce623268b3d810c5` | 2 | 3 |
| `schemes/3x6x14_m188_Q.json.gz` | 188 | Q | 3x3x6:40 + 3x6x11:148 | `ae84a6963b6b61f9` | 2 | 3 |
| `schemes/3x6x15_m200_Q.json.gz` | 200 | Q | 3x3x6:40 + 3x6x12:160 | `724ef46220b18942` | 1 | 3 |
| `schemes/3x6x16_m214_Q.json.gz` | 214 | Q | 3x3x6:40 + 3x6x13:174 | `465a64555fe65b93` | 2 | 3 |
| `schemes/3x7x8_m126_Q.json.gz` | 126 | Q | 3x4x7:63 + 3x4x7:63 | `0aa96462ef22c974` | 1 | 1 |
| `schemes/3x7x10_m157_Q.json.gz` | 157 | Q | 3x4x7:63 + 3x6x7:94 | `77562ca7883ab955` | 3 | 1 |
| `schemes/3x7x11_m173_Q.json.gz` | 173 | Q | 3x5x7:79 + 3x6x7:94 | `2dfd0f782c620e04` | 3 | 3 |
| `schemes/3x7x12_m188_Q.json.gz` | 188 | Q | 3x3x12:80 + 3x4x12:108 | `94a2a7a411b08638` | 2 | 3 |
| `schemes/3x7x13_m203_Q.json.gz` | 203 | Q | base 3x7x13:203 | `a9f05e51269bd954` | 1 | 3 |
| `schemes/3x7x16_m240_ZT.json.gz` | 240 | ZT | base 3x7x16:240 | `43e2b08c99c4e4df` | 1 | 2 |
| `schemes/3x8x8_m145_Q.json.gz` | 145 | Q | 3x3x8:55 + 3x5x8:90 | `2bf0c7c27bb3b0d0` | 3 | 3 |
| `schemes/3x8x9_m162_ZT.json.gz` | 162 | ZT | base 3x8x9:162 | `a56ff115a34696f3` | 1 | 1 |
| `schemes/3x8x9_m160_Q.json.gz` | 160 | Q | base 3x8x9:160 | `9c8a41d349ac1615` | 1 | 2 |
| `schemes/3x8x11_m197_Q.json.gz` | 197 | Q | base 3x8x11:197 | `6479bc0fd504302f` | 1 | 3 |
| `schemes/3x8x12_m214_Q.json.gz` | 214 | Q | base 3x8x12:214 | `76b05b2b47dd2c50` | 1 | 3 |
| `schemes/3x8x13_m233_Q.json.gz` | 233 | Q | base 3x8x13:233 | `d8758a5144f28997` | 1 | 3 |
| `schemes/3x8x14_m250_Q.json.gz` | 250 | Q | base 3x8x14:250 | `e35d29053ba51fae` | 1 | 3 |
| `schemes/3x8x15_m268_Q.json.gz` | 268 | Q | base 3x8x15:268 | `a350d63b8531be27` | 1 | 3 |
| `schemes/3x8x16_m286_Q.json.gz` | 286 | Q | base 3x8x16:286 | `23e84eff00164312` | 1 | 3 |
| `schemes/3x9x9_m182_Q.json.gz` | 182 | Q | base 3x9x9:182 | `defc58492f2053e5` | 1 | 2 |
| `schemes/3x9x10_m200_Q.json.gz` | 200 | Q | base 3x9x10:200 | `0a8248d062fbd3d6` | 1 | 3 |
| `schemes/3x9x11_m221_Q.json.gz` | 221 | Q | base 3x9x11:221 | `84b4034ff0d541f5` | 1 | 2 |
| `schemes/3x9x12_m240_Q.json.gz` | 240 | Q | 3x3x12:80 + 3x6x12:160 | `687ee5650ba089b0` | 1 | 3 |
| `schemes/3x9x14_m280_Q.json.gz` | 280 | Q | base 3x9x14:280 | `64f5a6f231defb88` | 1 | 3 |
| `schemes/3x9x15_m299_Q.json.gz` | 299 | Q | base 3x9x15:299 | `9ef4c9fe26ed144e` | 1 | 2 |
| `schemes/3x9x16_m320_ZT.json.gz` | 320 | ZT | 2x3x16:80 + 3x7x16:240 | `feb1fd76f05adc7f` | 2 | 2 |
| `schemes/3x10x10_m223_Q.json.gz` | 223 | Q | base 3x10x10:223 | `479356aa1b0e1a50` | 1 | 3 |
| `schemes/3x10x11_m246_Q.json.gz` | 246 | Q | base 3x10x11:246 | `61ac577da7efad2d` | 1 | 3 |
| `schemes/3x10x12_m268_Q.json.gz` | 268 | Q | 3x3x12:80 + 3x7x12:188 | `af2bfbdf57ddb882` | 2 | 3 |
| `schemes/3x10x13_m290_Q.json.gz` | 290 | Q | base 3x10x13:290 | `d600a095cff97fe0` | 1 | 3 |
| `schemes/3x10x15_m330_Q.json.gz` | 330 | Q | 3x5x15:165 + 3x5x15:165 | `8ce91bbc76f2ad98` | 1 | 2 |
| `schemes/3x10x16_m351_ZT.json.gz` | 351 | ZT | 3x3x16:111 + 3x7x16:240 | `61d27a43f85fcd69` | 2 | 2 |
| `schemes/3x10x16_m349_Q.json.gz` | 349 | Q | 3x3x16:109 + 3x7x16:240 | `b5bd42cedeb2fa88` | 3 | 2 |
| `schemes/3x11x11_m271_Q.json.gz` | 271 | Q | base 3x11x11:271 | `b9b4bc416ae3b5b9` | 1 | 3 |
| `schemes/3x11x12_m294_Q.json.gz` | 294 | Q | base 3x11x12:294 | `2af877ea5808ce81` | 1 | 3 |
| `schemes/3x11x13_m319_Q.json.gz` | 319 | Q | base 3x11x13:319 | `2600445aa0d03741` | 1 | 3 |
| `schemes/3x11x14_m343_Q.json.gz` | 343 | Q | base 3x11x14:343 | `4e3f712a9cbea42b` | 1 | 3 |
| `schemes/3x11x15_m365_Q.json.gz` | 365 | Q | 3x5x15:165 + 3x6x15:200 | `e7bb4b61015b1851` | 2 | 2 |
| `schemes/3x11x16_m386_ZT.json.gz` | 386 | ZT | 3x4x16:146 + 3x7x16:240 | `2ff21895b61eb32f` | 2 | 2 |
| `schemes/3x11x16_m383_Q.json.gz` | 383 | Q | base 3x11x16:383 | `f59d12b152b0d330` | 1 | 2 |
| `schemes/3x12x12_m320_Q.json.gz` | 320 | Q | 3x3x12:80 + 3x9x12:240 | `d247a371c389d7a6` | 1 | 3 |
| `schemes/3x12x13_m348_Q.json.gz` | 348 | Q | 3x6x13:174 + 3x6x13:174 | `7f3190431bffd91a` | 2 | 3 |
| `schemes/3x12x14_m374_Q.json.gz` | 374 | Q | base 3x12x14:374 | `ad19eb7256365798` | 1 | 3 |
| `schemes/3x12x15_m400_Q.json.gz` | 400 | Q | 3x6x15:200 + 3x6x15:200 | `5c5f29ce742dc5ee` | 1 | 3 |
| `schemes/3x12x16_m420_ZT.json.gz` | 420 | ZT | 3x5x16:180 + 3x7x16:240 | `5145b70f25ce7c05` | 2 | 2 |
| `schemes/3x13x13_m377_Q.json.gz` | 377 | Q | base 3x13x13:377 | `ffb421fb22a06a06` | 1 | 3 |
| `schemes/3x13x14_m406_Q.json.gz` | 406 | Q | base 3x13x14:406 | `d2e168f440c8bec7` | 1 | 3 |
| `schemes/3x13x15_m433_Q.json.gz` | 433 | Q | 3x3x15:103 + 3x10x15:330 | `f712701fef9f0646` | 3 | 2 |
| `schemes/3x13x16_m456_ZT.json.gz` | 456 | ZT | 3x6x16:216 + 3x7x16:240 | `3a4fd1b996677e40` | 2 | 2 |
| `schemes/3x13x16_m454_Q.json.gz` | 454 | Q | 3x6x16:214 + 3x7x16:240 | `7707c8f3d59b53d9` | 3 | 2 |
| `schemes/3x14x14_m437_Q.json.gz` | 437 | Q | base 3x14x14:437 | `562f7cea91ba3d52` | 1 | 3 |
| `schemes/3x14x15_m464_Q.json.gz` | 464 | Q | base 3x14x15:464 | `bba52680bf058869` | 1 | 2 |
| `schemes/3x14x16_m480_ZT.json.gz` | 480 | ZT | 3x7x16:240 + 3x7x16:240 | `d1cd518a3d6442a9` | 1 | 2 |
| `schemes/3x15x15_m498_Z.json.gz` | 498 | Z | base 3x15x15:498 | `af30f2b14c514cd3` | 1 | 1 |
| `schemes/3x15x15_m495_Q.json.gz` | 495 | Q | 3x5x15:165 + 3x10x15:330 | `0210a6af2b88b9cd` | 1 | 2 |
| `schemes/3x15x16_m528_ZT.json.gz` | 528 | ZT | 1x3x16:48 + 3x14x16:480 | `1ba8962475c3c4b5` | 1 | 2 |
| `schemes/3x15x16_m526_Q.json.gz` | 526 | Q | 3x4x16:143 + 3x11x16:383 | `8a543c33b43e64d0` | 2 | 2 |
| `schemes/3x16x16_m560_ZT.json.gz` | 560 | ZT | 2x3x16:80 + 3x14x16:480 | `0f0cfed36ed99e46` | 2 | 2 |
| `schemes/4x4x4_m48_Q.json.gz` | 48 | Q | base 4x4x4:48 | `e3159003e8edb1f3` | 1 | 1 |
| `schemes/4x4x5_m61_ZT.json.gz` | 61 | ZT | base 5x4x4:61 | `a56727650013eb50` | 1 | 3 |
| `schemes/4x4x6_m72_Q.json.gz` | 72 | Q | base 4x4x6:72 | `272d5b42d592556c` | 1 | 2 |
| `schemes/4x4x9_m104_Q.json.gz` | 104 | Q | base 4x4x9:104 | `51bcfebfed1c5583` | 1 | 1 |
| `schemes/4x4x13_m152_Q.json.gz` | 152 | Q | 4x4x4:48 + 4x4x9:104 | `9d9ed0e207589e84` | 2 | 1 |
| `schemes/4x4x16_m187_Q.json.gz` | 187 | Q | base 4x4x16:187 | `14a48c4c94c5d8a9` | 1 | 2 |
| `schemes/4x5x7_m104_ZT.json.gz` | 104 | ZT | base 4x5x7:104 | `6f70c9a9b62ca641` | 1 | 3 |
| `schemes/4x6x15_m261_Q.json.gz` | 261 | Q | base 4x6x15:261 | `0555be41ba52d75f` | 1 | 1 |
| `schemes/4x7x9_m184_Q.json.gz` | 184 | Q | base 4x7x9:184 | `bfa695b5d351a2bf` | 1 | 2 |
| `schemes/4x7x10_m203_Q.json.gz` | 203 | Q | Strassen blocks 2+2, 3+4, 5+5: 3 x 2x3x5:25 + 4 x 2x4x5:32 | `cadbbe8016b14093` | 2 | 1 |
| `schemes/4x8x9_m206_Q.json.gz` | 206 | Q | base 4x9x8:206 | `08eb04daa9167110` | 1 | 3 |
| `schemes/4x8x10_m224_ZT.json.gz` | 224 | ZT | base 4x8x10:224 | `d8b9ed7ecddd6891` | 1 | 1 |
| `schemes/4x8x11_m252_Q.json.gz` | 252 | Q | Strassen blocks 2+2, 4+4, 5+6: 3 x 2x4x5:32 + 4 x 2x4x6:39 | `76943e5b4915442a` | 2 | 1 |
| `schemes/4x8x12_m272_ZT.json.gz` | 272 | ZT | base 4x8x12:272 | `d31dc02e5238433a` | 1 | 2 |
| `schemes/4x8x13_m296_Z.json.gz` | 296 | Z | base 4x8x13:296 | `8ef5cc5350c9567e` | 1 | 3 |
| `schemes/4x8x15_m336_ZT.json.gz` | 336 | ZT | base 4x8x15:336 | `f101f199ba839427` | 1 | 1 |
| `schemes/4x9x9_m225_ZT.json.gz` | 225 | ZT | 2x3x3:15 (x) 2x3x3:15 | `78e29fcee565f287` | 1 | 3 |
| `schemes/4x9x12_m300_ZT.json.gz` | 300 | ZT | 2x3x3:15 (x) 2x3x4:20 | `552098e7714680ba` | 2 | 3 |
| `schemes/4x10x10_m280_ZT.json.gz` | 280 | ZT | 2x2x2:7 (x) 2x5x5:40 | `c603e3d46b5b38af` | 2 | 3 |
| `schemes/4x10x11_m308_ZT.json.gz` | 308 | ZT | Strassen blocks 2+2, 5+5, 5+6: 3 x 2x5x5:40 + 4 x 2x5x6:47 | `5394895f55e519ba` | 2 | 3 |
| `schemes/4x10x11_m307_Z.json.gz` | 307 | Z | base 4x10x11:307 | `028f1194ca7dd9fc` | 1 | 3 |
| `schemes/4x11x11_m336_Z.json.gz` | 336 | Z | base 4x11x11:336 | `99d1514d2188cdb5` | 1 | 1 |
| `schemes/4x11x12_m356_ZT.json.gz` | 356 | ZT | base 4x11x12:356 | `8c4c706b8c795029` | 1 | 1 |
| `schemes/4x11x13_m396_Q.json.gz` | 396 | Q | base 4x11x13:396 | `7c2ef5fd7c4c8370` | 1 | 3 |
| `schemes/4x11x15_m453_ZT.json.gz` | 453 | ZT | base 4x11x15:453 | `5a516770e21ea6f3` | 1 | 1 |
| `schemes/4x12x15_m486_ZT.json.gz` | 486 | ZT | base 4x12x15:486 | `ab6748d195324f3f` | 1 | 1 |
| `schemes/4x12x15_m480_Q.json.gz` | 480 | Q | 2x3x3:15 (x) 2x4x5:32 | `81325c5d5c0a9558` | 2 | 1 |
| `schemes/4x13x15_m533_ZT.json.gz` | 533 | ZT | base 4x13x15:533 | `02833614e64608f1` | 1 | 1 |
| `schemes/4x13x15_m531_Z.json.gz` | 531 | Z | base 4x13x15:531 | `4c1a917287f3e1f1` | 1 | 1 |
| `schemes/4x13x16_m552_Z.json.gz` | 552 | Z | base 4x13x16:552 | `b06c1979463a26a0` | 1 | 1 |
| `schemes/4x14x15_m568_ZT.json.gz` | 568 | ZT | base 4x14x15:568 | `7c06d6249adddb2b` | 1 | 1 |
| `schemes/4x14x15_m554_Z.json.gz` | 554 | Z | base 4x14x15:554 | `4901fbfcf8a170b6` | 1 | 1 |
| `schemes/4x14x16_m595_ZT.json.gz` | 595 | ZT | base 4x14x16:595 | `d74021fb76947651` | 1 | 1 |
| `schemes/4x14x16_m581_Z.json.gz` | 581 | Z | base 4x14x16:581 | `eb84781c61ccf6e2` | 1 | 1 |
| `schemes/4x15x15_m582_Z.json.gz` | 582 | Z | base 4x15x15:582 | `5d833bae219355b8` | 1 | 1 |
| `schemes/5x6x11_m236_Q.json.gz` | 236 | Q | Strassen blocks 2+3, 3+3, 6+5: 2 x 2x3x5:25 + 1 x 2x3x6:30 + 1 x 3x3x5:36 + 3 x 3x3x6:40 | `ee5a58028b6d020d` | 4 | 3 |
| `schemes/5x6x12_m250_Q.json.gz` | 250 | Q | Strassen blocks 2+3, 3+3, 6+6: 3 x 2x3x6:30 + 4 x 3x3x6:40 | `55afe7c9d9b93e1d` | 2 | 3 |
| `schemes/5x6x14_m297_Q.json.gz` | 297 | Q | 2x5x6:47 + 5x6x12:250 | `b001b8815476549e` | 3 | 3 |
| `schemes/5x7x12_m296_Q.json.gz` | 296 | Q | Strassen blocks 2+3, 3+4, 6+6: 1 x 2x3x6:30 + 2 x 2x4x6:39 + 2 x 3x3x6:40 + 2 x 3x4x6:54 | `869c649de195c74a` | 4 | 3 |
| `schemes/5x7x14_m349_Q.json.gz` | 349 | Q | Strassen blocks 2+3, 3+4, 7+7: 1 x 2x3x7:35 + 2 x 2x4x7:45 + 2 x 3x3x7:49 + 2 x 3x4x7:63 | `d9f0d3ada1eb7af7` | 4 | 1 |
| `schemes/5x7x15_m375_Q.json.gz` | 375 | Q | 3x5x7:79 + 5x7x12:296 | `8c516a80761e9755` | 5 | 3 |
| `schemes/5x7x16_m398_Q.json.gz` | 398 | Q | Strassen blocks 2+3, 3+4, 8+8: 1 x 2x3x8:40 + 2 x 2x4x8:51 + 2 x 3x3x8:55 + 2 x 3x4x8:73 | `bc32266394f4f80f` | 5 | 3 |
| `schemes/5x8x10_m284_Q.json.gz` | 284 | Q | Strassen blocks 2+3, 4+4, 5+5: 3 x 2x4x5:32 + 4 x 3x4x5:47 | `6692f6e455bf0751` | 2 | 1 |
| `schemes/5x8x11_m312_Q.json.gz` | 312 | Q | Strassen blocks 2+3, 4+4, 5+6: 1 x 2x4x5:32 + 2 x 2x4x6:39 + 2 x 3x4x5:47 + 2 x 3x4x6:54 | `d3d77d08cca363a6` | 4 | 1 |
| `schemes/5x8x13_m362_Q.json.gz` | 362 | Q | base 5x8x13:362 | `a2c9437a869207b6` | 1 | 3 |
| `schemes/5x8x14_m387_Q.json.gz` | 387 | Q | Strassen blocks 2+3, 4+4, 7+7: 3 x 2x4x7:45 + 4 x 3x4x7:63 | `23291a892c43f7cd` | 2 | 1 |
| `schemes/5x8x15_m419_Q.json.gz` | 419 | Q | Strassen blocks 2+3, 4+4, 7+8: 1 x 2x4x7:45 + 2 x 2x4x8:51 + 2 x 3x4x7:63 + 2 x 3x4x8:73 | `1a5ac9534939eeb4` | 4 | 1 |
| `schemes/5x9x9_m288_Q.json.gz` | 288 | Q | base 5x9x9:288 | `b7621b9750775752` | 1 | 3 |
| `schemes/5x9x12_m372_Q.json.gz` | 372 | Q | block recombination (submitted plan 5x9x12, outer 2x3x12 blocks, 16 calls): 2x3x3:15 + 3x3x3:23 + 3x3x6:40 | `dee445d2aa19b5f7` | 3 | 1 |
| `schemes/5x9x13_m411_Q.json.gz` | 411 | Q | Strassen blocks 2+3, 4+5, 6+7: 1 x 2x4x7:45 + 1 x 2x5x6:47 + 1 x 2x5x7:55 + 1 x 3x4x6:54 + 1 x 3x4x7:63 + 1 x 3x5x6:68 + 1 x 3x5x7:79 | `5c4e981e686b8d12` | 7 | 1 |
| `schemes/5x9x14_m434_Q.json.gz` | 434 | Q | block recombination (submitted plan 5x9x14, outer 2x3x14 blocks, 16 calls): 2x3x3:15 + 2x3x4:20 + 2x3x6:30 + 3x3x4:29 + 3x3x6:40 | `9957f358bb708de3` | 4 | 1 |
| `schemes/5x9x16_m494_Q.json.gz` | 494 | Q | base 5x9x16:494 | `d41dfbb79ad8b4b6` | 1 | 3 |
| `schemes/5x10x10_m352_ZT.json.gz` | 352 | ZT | Strassen blocks 2+3, 5+5, 5+5: 3 x 2x5x5:40 + 4 x 3x5x5:58 | `f86d6f41481b37b8` | 2 | 3 |
| `schemes/5x10x13_m448_ZT.json.gz` | 448 | ZT | base 5x10x13:448 | `0d0c3cfb6216a9ee` | 1 | 3 |
| `schemes/5x10x15_m517_Z.json.gz` | 517 | Z | base 5x10x15:517 | `b3ea3b6ebd6962c9` | 1 | 3 |
| `schemes/5x11x11_m424_Q.json.gz` | 424 | Q | base 5x11x11:424 | `356d51fbf21b176b` | 1 | 3 |
| `schemes/5x11x12_m453_Q.json.gz` | 453 | Q | block recombination (submitted plan 5x11x12, outer 2x2x11 blocks, 10 calls): 2x6x5:47 + 2x6x6:56 + 3x6x3:40 + 3x6x4:54 | `56c3f7609612d0a0` | 4 | 1 |
| `schemes/5x11x15_m568_Q.json.gz` | 568 | Q | base 5x11x15:568 | `c03cdd5bbf1db819` | 1 | 3 |
| `schemes/5x11x16_m606_Z.json.gz` | 606 | Z | base 5x11x16:606 | `5086c9f9b76442c8` | 1 | 3 |
| `schemes/5x12x12_m488_Q.json.gz` | 488 | Q | base 5x12x12:488 | `93e605b4a3202f5f` | 1 | 3 |
| `schemes/5x12x16_m647_Q.json.gz` | 647 | Q | base 5x12x16:647 | `c5ea81745b6d1ee7` | 1 | 3 |
| `schemes/5x13x15_m666_Q.json.gz` | 666 | Q | block recombination (submitted plan 5x13x15, outer 2x3x13 blocks, 16 calls): 2x5x1:10 + 2x5x4:32 + 2x5x5:40 + 3x5x4:47 + 3x5x5:58 | `df31850fa85a5898` | 4 | 1 |
| `schemes/5x13x16_m717_ZT.json.gz` | 717 | ZT | base 5x13x16:717 | `11149aaef0c114f7` | 1 | 1 |
| `schemes/5x14x15_m711_Q.json.gz` | 711 | Q | block recombination (submitted plan 5x14x15, outer 2x3x14 blocks, 16 calls): 2x5x2:18 + 2x5x4:32 + 2x5x6:47 + 3x5x4:47 + 3x5x6:68 | `ab575905eea52835` | 5 | 1 |
| `schemes/5x14x16_m767_ZT.json.gz` | 767 | ZT | base 5x14x16:767 | `9ec4a62d006194df` | 1 | 1 |
| `schemes/5x14x16_m762_Z.json.gz` | 762 | Z | base 5x14x16:762 | `9f032739a4422b6f` | 1 | 3 |
| `schemes/5x15x15_m759_Q.json.gz` | 759 | Q | block recombination (submitted plan 5x15x15, outer 2x3x15 blocks, 16 calls): 2x5x3:25 + 2x5x4:32 + 2x5x7:55 + 3x5x4:47 + 3x5x7:79 | `6843b77b6a76a279` | 5 | 1 |
| `schemes/5x15x16_m804_Z.json.gz` | 804 | Z | base 5x15x16:804 | `c8105e5a918b3d78` | 1 | 3 |
| `schemes/5x16x16_m865_ZT.json.gz` | 865 | ZT | base 5x16x16:865 | `c76b1f5e40cb0735` | 1 | 1 |
| `schemes/5x16x16_m858_Z.json.gz` | 858 | Z | block recombination (submitted plan 5x16x16, outer 2x4x16 blocks, 27 calls): 2x4x2:14 + 2x4x4:26 + 3x4x2:20 + 3x4x4:38 | `97494ef3904209cb` | 4 | 1 |
| `schemes/6x6x6_m151_Q.json.gz` | 151 | Q | base 6x6x6:151 | `caa3d61029d96d2a` | 1 | 2 |
| `schemes/6x6x10_m247_Q.json.gz` | 247 | Q | Strassen blocks 3+3, 3+3, 4+6: 3 x 3x3x4:29 + 4 x 3x3x6:40 | `75c240b6caf2811a` | 2 | 3 |
| `schemes/6x6x11_m268_Q.json.gz` | 268 | Q | Strassen blocks 3+3, 3+3, 5+6: 3 x 3x3x5:36 + 4 x 3x3x6:40 | `30775865839938ae` | 2 | 3 |
| `schemes/6x6x12_m280_Q.json.gz` | 280 | Q | 2x2x2:7 (x) 3x3x6:40 | `f32d091871e3a367` | 2 | 3 |
| `schemes/6x6x14_m329_ZT.json.gz` | 329 | ZT | base 6x6x14:329 | `ea3b30361745b734` | 1 | 2 |
| `schemes/6x6x15_m365_ZT.json.gz` | 365 | ZT | 1x6x6:36 + 6x6x14:329 | `980bed15ca3d5562` | 1 | 2 |
| `schemes/6x6x15_m360_Q.json.gz` | 360 | Q | 3x6x6:80 + 6x6x12:280 | `a1b1c8498bf46fd4` | 2 | 3 |
| `schemes/6x6x16_m385_ZT.json.gz` | 385 | ZT | 2x6x6:56 + 6x6x14:329 | `c913f341a44c6e2a` | 2 | 2 |
| `schemes/6x7x11_m318_Q.json.gz` | 318 | Q | Strassen blocks 3+3, 3+4, 5+6: 1 x 3x3x5:36 + 2 x 3x3x6:40 + 2 x 3x4x5:47 + 2 x 3x4x6:54 | `334f6d43c197330e` | 4 | 3 |
| `schemes/6x7x12_m336_Q.json.gz` | 336 | Q | Strassen blocks 3+3, 3+4, 6+6: 3 x 3x3x6:40 + 4 x 3x4x6:54 | `d94e8f11d244601c` | 2 | 3 |
| `schemes/6x7x13_m369_Q.json.gz` | 369 | Q | base 6x7x13:369 | `4fa565599a3810ae` | 1 | 3 |
| `schemes/6x7x14_m399_Q.json.gz` | 399 | Q | Strassen blocks 3+3, 3+4, 7+7: 3 x 3x3x7:49 + 4 x 3x4x7:63 | `a751369640efaaaf` | 2 | 1 |
| `schemes/6x7x16_m457_Q.json.gz` | 457 | Q | Strassen blocks 3+3, 3+4, 8+8: 3 x 3x3x8:55 + 4 x 3x4x8:73 | `42b48d242c0732b9` | 3 | 3 |
| `schemes/6x8x9_m296_ZT.json.gz` | 296 | ZT | base 6x8x9:296 | `e889edf5777f7aaa` | 1 | 2 |
| `schemes/6x8x11_m356_ZT.json.gz` | 356 | ZT | base 6x8x11:356 | `efce730b3cbe522c` | 1 | 1 |
| `schemes/6x8x13_m414_Q.json.gz` | 414 | Q | Strassen blocks 3+3, 4+4, 6+7: 3 x 3x4x6:54 + 4 x 3x4x7:63 | `9fee4e6a7400c941` | 2 | 1 |
| `schemes/6x8x14_m441_Q.json.gz` | 441 | Q | 2x2x2:7 (x) 3x4x7:63 | `47c6304019143c98` | 2 | 1 |
| `schemes/6x8x15_m480_Q.json.gz` | 480 | Q | 2x4x5:32 (x) 3x2x3:15 | `236972b2af70d9cf` | 2 | 1 |
| `schemes/6x8x16_m509_Q.json.gz` | 509 | Q | Strassen blocks 3+3, 4+4, 7+9: 3 x 3x4x7:63 + 4 x 3x4x9:80 | `8995d2d6ee46ce0f` | 2 | 2 |
| `schemes/6x10x10_m395_Q.json.gz` | 395 | Q | base 6x10x10:395 | `62f462d7fe05879b` | 1 | 2 |
| `schemes/6x10x15_m588_Q.json.gz` | 588 | Q | base 6x10x15:588 | `408e1b32eb05d7d9` | 1 | 3 |
| `schemes/6x10x16_m618_Q.json.gz` | 618 | Q | base 6x10x16:618 | `214de791d51e05e8` | 1 | 3 |
| `schemes/6x11x11_m492_ZT.json.gz` | 492 | ZT | base 6x11x11:492 | `a92a555cfed8a0f9` | 1 | 1 |
| `schemes/6x11x11_m488_Q.json.gz` | 488 | Q | block recombination (submitted plan 6x11x11, outer 2x2x11 blocks, 10 calls): 5x3x5:58 + 5x3x6:68 + 6x3x3:40 + 6x3x4:54 | `57332501c4f17f91` | 4 | 1 |
| `schemes/6x11x13_m572_ZT.json.gz` | 572 | ZT | base 6x11x13:572 | `0dc611f1a3d3ee23` | 1 | 1 |
| `schemes/6x11x13_m570_Q.json.gz` | 570 | Q | base 6x11x13:570 | `4cacb70bd079a268` | 1 | 3 |
| `schemes/6x11x14_m617_ZT.json.gz` | 617 | ZT | base 6x11x14:617 | `86e3c88595799c38` | 1 | 1 |
| `schemes/6x11x14_m602_Q.json.gz` | 602 | Q | base 6x11x14:602 | `eb286e8b04e41785` | 1 | 3 |
| `schemes/6x11x15_m652_Q.json.gz` | 652 | Q | base 6x11x15:652 | `0f46aa9c748740c8` | 1 | 3 |
| `schemes/6x11x16_m674_Q.json.gz` | 674 | Q | base 6x11x16:674 | `4730c8946493d7ce` | 1 | 3 |
| `schemes/6x12x12_m560_Q.json.gz` | 560 | Q | 6x6x12:280 + 6x6x12:280 | `80f98b8ac608734e` | 2 | 3 |
| `schemes/6x12x13_m614_Q.json.gz` | 614 | Q | base 6x12x13:614 | `259e259f8d3026d7` | 1 | 3 |
| `schemes/6x12x14_m654_ZT.json.gz` | 654 | ZT | base 6x12x14:654 | `2b55223c3906dc6b` | 1 | 1 |
| `schemes/6x12x16_m734_Q.json.gz` | 734 | Q | base 6x12x16:734 | `76b38fdee3fc54a8` | 1 | 3 |
| `schemes/6x13x13_m675_Z.json.gz` | 675 | Z | block recombination (submitted plan 6x13x13, outer 2x3x13 blocks, 16 calls): 3x4x2:20 + 3x4x3:29 + 3x4x4:38 + 3x4x5:47 + 3x5x4:47 + 3x5x5:58 | `e2055bb98e3e1cf4` | 5 | 1 |
| `schemes/6x13x14_m713_Q.json.gz` | 713 | Q | block recombination (submitted plan 6x13x14, outer 2x4x14 blocks, 33 calls): 3x3x2:15 + 3x3x6:40 + 3x4x2:20 + 3x4x6:54 | `9e303bcf8318bc7f` | 4 | 1 |
| `schemes/6x13x15_m757_Q.json.gz` | 757 | Q | base 6x13x15:757 | `92ba911ef6d2d40c` | 1 | 3 |
| `schemes/6x14x14_m766_Q.json.gz` | 766 | Q | block recombination (submitted plan 6x14x14, outer 2x3x14 blocks, 16 calls): 3x4x4:38 + 3x4x6:54 + 3x6x3:40 + 3x6x4:54 + 3x6x6:80 | `11b5c3da8df3a853` | 3 | 1 |
| `schemes/6x14x15_m812_Q.json.gz` | 812 | Q | base 6x14x15:812 | `61549f80e90c39f1` | 1 | 3 |
| `schemes/6x14x16_m858_Q.json.gz` | 858 | Q | base 6x14x16:858 | `94c10d2c84f49374` | 1 | 3 |
| `schemes/6x15x15_m855_Q.json.gz` | 855 | Q | base 6x15x15:855 | `ad568565f2754b22` | 1 | 2 |
| `schemes/6x15x16_m912_Z.json.gz` | 912 | Z | base 6x15x16:912 | `ec1d0348f084046a` | 1 | 3 |
| `schemes/7x7x7_m246_Q.json.gz` | 246 | Q | base 7x7x7:246 | `d2a293cb72d2fca3` | 1 | 3 |
| `schemes/7x7x8_m274_Q.json.gz` | 274 | Q | base 7x7x8:274 | `c52821f985ea62b6` | 1 | 3 |
| `schemes/7x7x9_m314_ZT.json.gz` | 314 | ZT | base 7x7x9:314 | `fbb4df10b4590d84` | 1 | 1 |
| `schemes/7x7x10_m344_Q.json.gz` | 344 | Q | Strassen blocks 3+4, 3+4, 4+6: 1 x 3x3x6:40 + 2 x 3x4x4:38 + 2 x 3x4x6:54 + 1 x 4x4x4:48 + 1 x 4x4x6:72 | `657166810201b52a` | 5 | 2 |
| `schemes/7x7x11_m375_Q.json.gz` | 375 | Q | Strassen blocks 3+4, 3+4, 5+6: 1 x 3x3x6:40 + 2 x 3x4x5:47 + 2 x 3x4x6:54 + 1 x 4x4x5:61 + 1 x 4x4x6:72 | `72fce897c6b50b9a` | 5 | 2 |
| `schemes/7x7x12_m400_Q.json.gz` | 400 | Q | Strassen blocks 3+4, 3+4, 6+6: 1 x 3x3x6:40 + 4 x 3x4x6:54 + 2 x 4x4x6:72 | `db5664e7616547ae` | 3 | 2 |
| `schemes/7x7x13_m439_Q.json.gz` | 439 | Q | base 7x7x13:439 | `4e6e4a24bcf82b73` | 1 | 3 |
| `schemes/7x7x14_m471_Q.json.gz` | 471 | Q | Strassen blocks 3+4, 3+4, 7+7: 1 x 3x3x7:49 + 4 x 3x4x7:63 + 2 x 4x4x7:85 | `1b5d9426b2b6dccf` | 3 | 1 |
| `schemes/7x7x16_m496_ZT.json.gz` | 496 | ZT | base 7x7x16:496 | `9847ad74e42023d1` | 1 | 2 |
| `schemes/7x8x8_m306_Q.json.gz` | 306 | Q | Strassen blocks 3+4, 4+4, 4+4: 3 x 3x4x4:38 + 4 x 4x4x4:48 | `14a3d4af8b314e28` | 2 | 1 |
| `schemes/7x8x11_m422_Z.json.gz` | 422 | Z | base 7x8x11:422 | `549c221b12060774` | 1 | 3 |
| `schemes/7x8x11_m421_Q.json.gz` | 421 | Q | Strassen blocks 3+4, 4+4, 5+6: 1 x 3x4x5:47 + 2 x 3x4x6:54 + 2 x 4x4x5:61 + 2 x 4x4x6:72 | `ab64986f60467bc1` | 4 | 2 |
| `schemes/7x8x12_m450_Q.json.gz` | 450 | Q | Strassen blocks 3+4, 4+4, 6+6: 3 x 3x4x6:54 + 4 x 4x4x6:72 | `49badc3c9402438a` | 2 | 2 |
| `schemes/7x8x13_m494_Q.json.gz` | 494 | Q | Strassen blocks 3+4, 4+4, 6+7: 1 x 3x4x6:54 + 2 x 3x4x7:63 + 2 x 4x4x6:72 + 2 x 4x4x7:85 | `439199f3dd7c8b11` | 4 | 2 |
| `schemes/7x8x14_m527_Q.json.gz` | 527 | Q | base 7x8x14:527 | `c11b56ee4b7142a7` | 1 | 3 |
| `schemes/7x8x15_m570_ZT.json.gz` | 570 | ZT | base 7x8x15:570 | `67cad1c3a5321367` | 1 | 1 |
| `schemes/7x9x9_m393_Q.json.gz` | 393 | Q | base 7x9x9:393 | `ed7c3d02e616bd92` | 1 | 3 |
| `schemes/7x9x11_m476_Q.json.gz` | 476 | Q | block recombination (submitted plan 7x9x11, outer 2x3x7 blocks, 16 calls): 5x3x1:15 + 5x3x2:25 + 5x3x3:36 + 6x3x2:30 + 6x3x3:40 | `fa74fbfa9bb01eb1` | 4 | 1 |
| `schemes/7x9x13_m557_Q.json.gz` | 557 | Q | block recombination (submitted plan 7x9x13, outer 2x3x4 blocks, 16 calls): 3x3x3:23 + 3x3x4:29 + 3x3x6:40 + 4x3x3:29 + 4x3x4:38 + 4x3x6:54 | `0cb182436ad37988` | 5 | 1 |
| `schemes/7x9x14_m599_ZT.json.gz` | 599 | ZT | base 7x9x14:599 | `8a9d6607d61e9ce8` | 1 | 1 |
| `schemes/7x9x14_m590_Q.json.gz` | 590 | Q | base 7x9x14:590 | `e8554285a337218f` | 1 | 3 |
| `schemes/7x9x15_m638_ZT.json.gz` | 638 | ZT | base 7x9x15:638 | `bcaf6d2b3d376e99` | 1 | 1 |
| `schemes/7x9x15_m631_Q.json.gz` | 631 | Q | block recombination (submitted plan 7x9x15, outer 2x3x15 blocks, 16 calls): 3x3x4:29 + 3x3x5:36 + 3x3x6:40 + 4x3x3:29 + 4x3x4:38 + 4x3x5:47 + 4x3x6:54 | `774af7e6b2b69517` | 6 | 1 |
| `schemes/7x9x16_m666_ZT.json.gz` | 666 | ZT | 2x7x16:170 + 7x7x16:496 | `4fa3167c9d46d0b0` | 2 | 2 |
| `schemes/7x9x16_m664_Z.json.gz` | 664 | Z | 2x7x16:168 + 7x7x16:496 | `08768b3fb7f972f5` | 2 | 2 |
| `schemes/7x9x16_m662_Q.json.gz` | 662 | Q | base 7x9x16:662 | `f26aa775f9245df5` | 1 | 3 |
| `schemes/7x10x11_m521_Q.json.gz` | 521 | Q | base 7x10x11:521 | `5dc909bb14289049` | 1 | 3 |
| `schemes/7x10x13_m613_Z.json.gz` | 613 | Z | base 7x10x13:613 | `f1c2925f776f7ef7` | 1 | 3 |
| `schemes/7x10x13_m611_Q.json.gz` | 611 | Q | block recombination (submitted plan 7x10x13, outer 2x3x7 blocks, 16 calls): 5x4x2:32 + 5x4x3:47 + 5x5x2:40 + 5x5x3:58 | `a4ebb8e3341933f6` | 4 | 1 |
| `schemes/7x10x16_m736_ZT.json.gz` | 736 | ZT | 3x7x16:240 + 7x7x16:496 | `ee0d4341db2a5973` | 2 | 2 |
| `schemes/7x11x11_m574_Q.json.gz` | 574 | Q | base 11x11x7:574 | `607ca8b93d644ac0` | 1 | 3 |
| `schemes/7x11x12_m617_Q.json.gz` | 617 | Q | base 11x7x12:617 | `eaef71cd35013de8` | 1 | 3 |
| `schemes/7x11x13_m672_Q.json.gz` | 672 | Q | base 7x11x13:672 | `60fbdbdf61661f8d` | 1 | 3 |
| `schemes/7x11x14_m712_Q.json.gz` | 712 | Q | base 7x11x14:712 | `b0a2246b95a8da03` | 1 | 3 |
| `schemes/7x11x15_m769_ZT.json.gz` | 769 | ZT | base 7x11x15:769 | `f0418d21c0add4e4` | 1 | 1 |
| `schemes/7x11x15_m764_Q.json.gz` | 764 | Q | base 7x11x15:764 | `544db1568708ac5c` | 1 | 3 |
| `schemes/7x11x16_m818_ZT.json.gz` | 818 | ZT | base 7x11x16:818 | `4e63f7c77bedd4e0` | 1 | 1 |
| `schemes/7x12x12_m660_Q.json.gz` | 660 | Q | Strassen blocks 3+4, 6+6, 6+6: 3 x 3x6x6:80 + 4 x 4x6x6:105 | `c449a5e871f440ba` | 2 | 3 |
| `schemes/7x12x13_m717_Q.json.gz` | 717 | Q | base 7x12x13:717 | `5303c94c2d821d53` | 1 | 3 |
| `schemes/7x12x14_m777_ZT.json.gz` | 777 | ZT | base 7x12x14:777 | `86e08c538cc38450` | 1 | 1 |
| `schemes/7x12x14_m765_Q.json.gz` | 765 | Q | base 7x12x14:765 | `e6f68cf8d7fdb2f1` | 1 | 3 |
| `schemes/7x12x16_m868_Q.json.gz` | 868 | Q | block recombination (submitted plan 7x12x16, outer 2x3x16 blocks, 16 calls): 3x4x4:38 + 3x4x6:54 + 4x4x4:48 + 4x4x6:72 | `140ce47d9fef0a33` | 4 | 2 |
| `schemes/7x13x13_m790_Q.json.gz` | 790 | Q | block recombination (submitted plan 7x13x13, outer 2x3x4 blocks, 16 calls): 3x4x4:38 + 3x4x5:47 + 3x5x4:47 + 3x5x5:58 + 4x4x1:16 + 4x4x4:48 + 4x4x5:61 + 4x5x4:61 + 4x5x5:76 | `9203839137092416` | 6 | 1 |
| `schemes/7x13x14_m842_Q.json.gz` | 842 | Q | block recombination (submitted plan 7x13x14, outer 2x3x4 blocks, 16 calls): 3x4x4:38 + 3x4x6:54 + 3x5x4:47 + 3x5x6:68 + 4x4x2:26 + 4x4x4:48 + 4x4x6:72 + 4x5x4:61 + 4x5x6:90 | `e3bac6c92a4b23f6` | 9 | 2 |
| `schemes/7x13x15_m898_Q.json.gz` | 898 | Q | block recombination (submitted plan 7x13x15, outer 2x3x15 blocks, 16 calls): 3x4x4:38 + 3x4x7:63 + 3x5x4:47 + 3x5x7:79 + 4x4x4:48 + 4x4x6:72 + 4x5x4:61 + 4x5x7:104 | `fd1592f8fbfece30` | 8 | 2 |
| `schemes/7x13x16_m956_ZT.json.gz` | 956 | ZT | 6x7x16:460 + 7x7x16:496 | `be356df8f70da832` | 2 | 2 |
| `schemes/7x13x16_m953_Q.json.gz` | 953 | Q | 6x7x16:457 + 7x7x16:496 | `d605f8128de178ea` | 4 | 2 |
| `schemes/7x14x14_m905_Q.json.gz` | 905 | Q | base 7x14x14:905 | `9281063ba534e951` | 1 | 3 |
| `schemes/7x14x16_m992_ZT.json.gz` | 992 | ZT | 7x7x16:496 + 7x7x16:496 | `fad435123f5eb8b7` | 1 | 2 |
| `schemes/7x15x15_m1030_ZT.json.gz` | 1030 | ZT | base 7x15x15:1030 | `92928f1c007ca87c` | 1 | 1 |
| `schemes/7x15x15_m1028_Z.json.gz` | 1028 | Z | base 7x15x15:1028 | `1aef09119a8cfcf3` | 1 | 3 |
| `schemes/7x15x16_m1077_Z.json.gz` | 1077 | Z | base 7x15x16:1077 | `b458d6c9ce36c9d5` | 1 | 3 |
| `schemes/7x16x16_m1134_Q.json.gz` | 1134 | Q | block recombination (submitted plan 7x16x16, outer 2x4x16 blocks, 27 calls): 3x4x2:20 + 3x4x4:38 + 4x4x2:26 + 4x4x4:48 | `c53dd34607442445` | 4 | 1 |
| `schemes/8x8x8_m336_ZT.json.gz` | 336 | ZT | base 8x8x8:336 | `f5071201eeb50125` | 1 | 1 |
| `schemes/8x8x9_m388_Q.json.gz` | 388 | Q | Strassen blocks 4+4, 4+4, 4+5: 3 x 4x4x4:48 + 4 x 4x4x5:61 | `da623c5d427a0f3a` | 2 | 1 |
| `schemes/8x8x10_m427_ZT.json.gz` | 427 | ZT | 2x2x2:7 (x) 4x4x5:61 | `966d39d2347fc8f7` | 2 | 3 |
| `schemes/8x8x11_m471_Q.json.gz` | 471 | Q | Strassen blocks 4+4, 4+4, 5+6: 3 x 4x4x5:61 + 4 x 4x4x6:72 | `d3134f82292864f5` | 2 | 2 |
| `schemes/8x8x12_m504_Q.json.gz` | 504 | Q | base 8x8x12:504 | `314dcb557e9425d9` | 1 | 2 |
| `schemes/8x8x13_m552_Q.json.gz` | 552 | Q | block recombination (submitted plan 8x8x13, outer 2x3x8 blocks, 16 calls): 4x4x2:26 + 4x4x4:48 + 4x5x2:32 | `6315853b05de2afb` | 3 | 1 |
| `schemes/8x8x15_m626_ZT.json.gz` | 626 | ZT | base 8x8x15:626 | `ded1330e55a9576c` | 1 | 1 |
| `schemes/8x8x15_m624_Z.json.gz` | 624 | Z | base 8x8x15:624 | `bdba8ac0c85e789c` | 1 | 3 |
| `schemes/8x8x16_m665_ZT.json.gz` | 665 | ZT | base 8x8x16:665 | `7d1a6d4cf3d58128` | 1 | 1 |
| `schemes/8x9x9_m430_Q.json.gz` | 430 | Q | base 8x9x9:430 | `7fee3c89561eebaa` | 1 | 2 |
| `schemes/8x9x12_m560_Q.json.gz` | 560 | Q | base 8x9x12:560 | `9b1e83863387aea2` | 1 | 1 |
| `schemes/8x10x11_m585_Q.json.gz` | 585 | Q | base 8x10x11:585 | `0b0b0be9c980f071` | 1 | 3 |
| `schemes/8x10x12_m622_Q.json.gz` | 622 | Q | base 8x10x12:622 | `0cab77e6455cd477` | 1 | 3 |
| `schemes/8x10x13_m684_ZT.json.gz` | 684 | ZT | base 8x10x13:684 | `8262225262b76781` | 1 | 1 |
| `schemes/8x10x13_m683_Q.json.gz` | 683 | Q | base 8x10x13:683 | `87892541b064ef87` | 1 | 3 |
| `schemes/8x10x14_m724_ZT.json.gz` | 724 | ZT | base 8x10x14:724 | `8f081dc9588ba4dd` | 1 | 1 |
| `schemes/8x11x11_m640_Q.json.gz` | 640 | Q | base 8x11x11:640 | `58bb49bc31aff5c6` | 1 | 3 |
| `schemes/8x11x12_m685_ZT.json.gz` | 685 | ZT | base 8x11x12:685 | `8c407029933bbb39` | 1 | 1 |
| `schemes/8x11x13_m737_Q.json.gz` | 737 | Q | base 8x11x13:737 | `1cb2a2c6702e086f` | 1 | 3 |
| `schemes/8x11x14_m796_Q.json.gz` | 796 | Q | block recombination (submitted plan 8x11x14, outer 2x3x4 blocks, 16 calls): 4x3x2:20 + 4x3x4:38 + 4x4x4:48 + 4x4x6:72 | `fae7188d53797da5` | 4 | 2 |
| `schemes/8x11x15_m840_Q.json.gz` | 840 | Q | base 8x11x15:840 | `3fc5a9ebaad7495b` | 1 | 3 |
| `schemes/8x11x16_m905_ZT.json.gz` | 905 | ZT | base 8x11x16:905 | `206f1c23a9504ecf` | 1 | 1 |
| `schemes/8x11x16_m900_Z.json.gz` | 900 | Z | base 8x11x16:900 | `591f961012391a86` | 1 | 3 |
| `schemes/8x12x12_m720_Q.json.gz` | 720 | Q | 2x3x3:15 (x) 4x4x4:48 | `330b05d189efaeff` | 2 | 1 |
| `schemes/8x12x14_m856_ZT.json.gz` | 856 | ZT | base 8x12x14:856 | `9866d468d420bd82` | 1 | 1 |
| `schemes/8x12x15_m902_Q.json.gz` | 902 | Q | block recombination (submitted plan 8x12x15, outer 2x3x4 blocks, 18 calls): 3x4x8:72 + 4x4x3:38 + 4x4x4:48 | `99375b5b6c44c8b7` | 3 | 1 |
| `schemes/8x13x13_m867_Q.json.gz` | 867 | Q | base 8x13x13:867 | `a6301a3d023b07a5` | 1 | 3 |
| `schemes/8x13x14_m929_Q.json.gz` | 929 | Q | base 8x13x14:929 | `c2ed31ac7f07fc82` | 1 | 3 |
| `schemes/8x13x16_m1056_ZT.json.gz` | 1056 | ZT | base 8x13x16:1056 | `0b0071e367b37288` | 1 | 1 |
| `schemes/8x13x16_m1044_Q.json.gz` | 1044 | Q | base 8x13x16:1044 | `434ce68e3a68c9d4` | 1 | 3 |
| `schemes/8x14x14_m1000_Q.json.gz` | 1000 | Q | base 8x14x14:1000 | `4be5daf9f74f8350` | 1 | 3 |
| `schemes/8x14x15_m1056_Q.json.gz` | 1056 | Q | base 8x14x15:1056 | `f598aee0f627a402` | 1 | 3 |
| `schemes/8x15x15_m1134_ZT.json.gz` | 1134 | ZT | base 8x15x15:1134 | `e1f9fc0c7e3b31d5` | 1 | 1 |
| `schemes/8x15x15_m1122_Q.json.gz` | 1122 | Q | base 8x15x15:1122 | `3834585691f86f72` | 1 | 3 |
| `schemes/8x15x16_m1176_ZT.json.gz` | 1176 | ZT | base 8x15x16:1176 | `ec392ca6cbf57054` | 1 | 1 |
| `schemes/8x16x16_m1248_ZT.json.gz` | 1248 | ZT | base 8x16x16:1248 | `d89578aa618febc3` | 1 | 1 |
| `schemes/9x9x10_m534_Q.json.gz` | 534 | Q | base 9x9x10:534 | `1eb201351c20fb1f` | 1 | 1 |
| `schemes/9x9x11_m576_Q.json.gz` | 576 | Q | base 9x9x11:576 | `d46a002a6f6c9811` | 1 | 1 |
| `schemes/9x9x12_m600_Q.json.gz` | 600 | Q | 3x3x2:15 (x) 3x3x6:40 | `75daee85f449a7b6` | 2 | 3 |
| `schemes/9x9x13_m672_Q.json.gz` | 672 | Q | base 9x9x13:672 | `9433b4ec3d194d66` | 1 | 3 |
| `schemes/9x10x10_m596_Q.json.gz` | 596 | Q | base 9x10x10:596 | `12b6c3ecb3fb32c0` | 1 | 3 |
| `schemes/9x10x11_m654_ZT.json.gz` | 654 | ZT | base 9x10x11:654 | `2d60399173a53c90` | 1 | 1 |
| `schemes/9x10x11_m640_Q.json.gz` | 640 | Q | base 9x10x11:640 | `d0b14b48498f2bf2` | 1 | 1 |
| `schemes/9x10x13_m763_ZT.json.gz` | 763 | ZT | base 9x10x13:763 | `91b260c200cadc27` | 1 | 1 |
| `schemes/9x10x13_m755_Q.json.gz` | 755 | Q | block recombination (submitted plan 9x10x13, outer 2x3x10 blocks, 16 calls): 6x3x1:18 + 6x3x3:40 + 6x3x4:54 + 7x3x3:49 + 7x3x4:63 | `a65bd225b0fc6799` | 4 | 1 |
| `schemes/9x10x14_m814_ZT.json.gz` | 814 | ZT | base 9x10x14:814 | `72ab481bc24388e3` | 1 | 1 |
| `schemes/9x10x16_m920_ZT.json.gz` | 920 | ZT | base 9x10x16:920 | `e06d5b72a0b99050` | 1 | 1 |
| `schemes/9x11x11_m716_ZT.json.gz` | 716 | ZT | base 9x11x11:716 | `f46d0b52fa165a12` | 1 | 1 |
| `schemes/9x11x11_m702_Q.json.gz` | 702 | Q | base 9x11x11:702 | `58674cbc39d25b41` | 1 | 1 |
| `schemes/9x11x12_m756_ZT.json.gz` | 756 | ZT | base 9x11x12:756 | `ab4339eeda88b69b` | 1 | 1 |
| `schemes/9x11x13_m833_ZT.json.gz` | 833 | ZT | base 9x11x13:833 | `359504b3c61d9fa3` | 1 | 1 |
| `schemes/9x11x13_m828_Q.json.gz` | 828 | Q | block recombination (submitted plan 9x11x13, outer 2x3x11 blocks, 16 calls): 6x3x3:40 + 6x3x4:54 + 7x3x2:35 + 7x3x3:49 + 7x3x4:63 | `e36de826b2dab4ab` | 5 | 1 |
| `schemes/9x11x14_m890_ZT.json.gz` | 890 | ZT | base 9x11x14:890 | `355a836fce2acaa2` | 1 | 1 |
| `schemes/9x11x15_m948_Q.json.gz` | 948 | Q | base 9x11x15:948 | `ab61b9040dbd42e6` | 1 | 3 |
| `schemes/9x12x12_m800_Q.json.gz` | 800 | Q | 3x2x4:20 (x) 3x6x3:40 | `0049b9be22a46baf` | 2 | 3 |
| `schemes/9x12x14_m954_ZT.json.gz` | 954 | ZT | base 9x12x14:954 | `b4dfef8de265d5fb` | 1 | 1 |
| `schemes/9x13x13_m969_Q.json.gz` | 969 | Q | block recombination (submitted plan 9x13x13, outer 2x3x13 blocks, 16 calls): 6x3x2:30 + 6x3x3:40 + 6x3x4:54 + 6x3x5:68 + 7x3x4:63 + 7x3x5:79 | `7e36a7965622ddee` | 6 | 1 |
| `schemes/9x13x14_m1040_ZT.json.gz` | 1040 | ZT | base 9x13x14:1040 | `f9d8115f2fde1e5e` | 1 | 1 |
| `schemes/9x13x15_m1099_Q.json.gz` | 1099 | Q | base 9x13x15:1099 | `fdbff2a8c772ea64` | 1 | 3 |
| `schemes/9x14x14_m1120_ZT.json.gz` | 1120 | ZT | base 9x14x14:1120 | `664914b3218d9592` | 1 | 1 |
| `schemes/9x14x16_m1256_ZT.json.gz` | 1256 | ZT | base 9x14x16:1256 | `d610775046950c52` | 1 | 1 |
| `schemes/9x14x16_m1242_Q.json.gz` | 1242 | Q | base 9x14x16:1242 | `78aee3b897e2aaf1` | 1 | 3 |
| `schemes/9x15x15_m1269_ZT.json.gz` | 1269 | ZT | base 9x15x15:1269 | `a2d195a42f3f2602` | 1 | 1 |
| `schemes/9x15x16_m1318_Q.json.gz` | 1318 | Q | base 9x15x16:1318 | `8c91342ba93c8d76` | 1 | 3 |
| `schemes/10x10x12_m762_Q.json.gz` | 762 | Q | base 10x10x12:762 | `a973e68de916db05` | 1 | 3 |
| `schemes/10x11x11_m792_ZT.json.gz` | 792 | ZT | base 10x11x11:792 | `490cec3746ea44fb` | 1 | 3 |
| `schemes/10x11x12_m842_Q.json.gz` | 842 | Q | block recombination (submitted plan 10x11x12, outer 2x3x4 blocks, 16 calls): 6x3x2:30 + 6x3x3:40 + 6x3x5:68 + 6x4x3:54 + 6x4x5:90 | `bebb28595bdb9333` | 5 | 1 |
| `schemes/10x11x13_m923_ZT.json.gz` | 923 | ZT | base 10x11x13:923 | `516a953bee4d44eb` | 1 | 3 |
| `schemes/10x12x12_m896_Q.json.gz` | 896 | Q | block recombination (submitted plan 10x12x12, outer 2x4x10 blocks, 24 calls): 6x3x1:18 + 6x3x2:30 + 6x3x3:40 | `9ac2707199e3706f` | 2 | 1 |
| `schemes/10x13x14_m1150_ZT.json.gz` | 1150 | ZT | base 10x13x14:1150 | `3ca90cb857dee5f1` | 1 | 1 |
| `schemes/10x13x16_m1308_Q.json.gz` | 1308 | Q | block recombination (submitted plan 10x13x16, outer 2x4x13 blocks, 27 calls): 5x4x2:32 + 5x4x3:47 + 5x4x4:61 | `ccabab3128f593f0` | 3 | 1 |
| `schemes/10x14x16_m1393_Q.json.gz` | 1393 | Q | base 10x14x16:1393 | `286bdc552e16ad51` | 1 | 3 |
| `schemes/10x15x15_m1389_ZT.json.gz` | 1389 | ZT | base 10x15x15:1389 | `d901d80b82a2faf1` | 1 | 1 |
| `schemes/10x15x16_m1484_ZT.json.gz` | 1484 | ZT | base 10x15x16:1484 | `57ad4337d779268a` | 1 | 1 |
| `schemes/11x11x11_m863_Q.json.gz` | 863 | Q | base 11x11x11:863 | `798c00d4e2229335` | 1 | 3 |
| `schemes/11x11x12_m906_Q.json.gz` | 906 | Q | base 11x11x12:906 | `508ecb9d8412bfb8` | 1 | 3 |
| `schemes/11x11x13_m1011_Q.json.gz` | 1011 | Q | base 11x11x13:1011 | `e338d54315bad366` | 1 | 3 |
| `schemes/11x11x14_m1084_Q.json.gz` | 1084 | Q | base 11x11x14:1084 | `61114b5689c4d014` | 1 | 3 |
| `schemes/11x11x15_m1157_Q.json.gz` | 1157 | Q | base 11x11x15:1157 | `eadd5959249e690d` | 1 | 3 |
| `schemes/11x11x16_m1224_Q.json.gz` | 1224 | Q | base 11x11x16:1224 | `90facdc779cfe675` | 1 | 1 |
| `schemes/11x12x12_m993_ZT.json.gz` | 993 | ZT | base 11x12x12:993 | `81936e7a28aeb588` | 1 | 1 |
| `schemes/11x12x12_m964_Q.json.gz` | 964 | Q | block recombination (submitted plan 11x12x12, outer 2x4x11 blocks, 24 calls): 6x3x2:30 + 6x3x3:40 + 6x3x4:54 | `8211e9927476b415` | 3 | 1 |
| `schemes/11x12x13_m1058_Q.json.gz` | 1058 | Q | base 11x12x13:1058 | `5189b374adf53454` | 1 | 3 |
| `schemes/11x12x14_m1165_ZT.json.gz` | 1165 | ZT | base 11x12x14:1165 | `b9c20db6b25246a3` | 1 | 1 |
| `schemes/11x12x14_m1138_Q.json.gz` | 1138 | Q | base 11x12x14:1138 | `8485733422f5c996` | 1 | 3 |
| `schemes/11x12x15_m1217_Q.json.gz` | 1217 | Q | base 11x12x15:1217 | `b00b0f8963418b3d` | 1 | 3 |
| `schemes/11x13x13_m1200_ZT.json.gz` | 1200 | ZT | base 11x13x13:1200 | `7c0f95b7516c7c9b` | 1 | 3 |
| `schemes/11x13x13_m1193_Q.json.gz` | 1193 | Q | block recombination (submitted plan 11x13x13, outer 2x3x4 blocks, 16 calls): 6x4x3:54 + 6x4x5:90 + 6x5x3:68 + 6x5x5:110 + 7x4x2:45 + 7x4x3:63 + 7x4x5:104 + 7x5x3:79 + 7x5x5:127 | `f3eebcf57b924ca1` | 9 | 1 |
| `schemes/11x13x14_m1264_Q.json.gz` | 1264 | Q | block recombination (submitted plan 11x13x14, outer 2x3x4 blocks, 16 calls): 7x4x2:45 + 7x4x3:63 + 7x4x5:104 + 7x5x3:79 + 7x5x5:127 | `ff8d67387cdd4d56` | 5 | 1 |
| `schemes/11x13x15_m1362_ZT.json.gz` | 1362 | ZT | base 11x13x15:1362 | `4f5683a143cf85c3` | 1 | 1 |
| `schemes/11x13x15_m1340_Q.json.gz` | 1340 | Q | base 11x13x15:1340 | `0e043d497f804c5e` | 1 | 3 |
| `schemes/11x13x16_m1442_ZT.json.gz` | 1442 | ZT | base 11x13x16:1442 | `c77b2cf6661ced57` | 1 | 1 |
| `schemes/11x13x16_m1441_Z.json.gz` | 1441 | Z | base 11x13x16:1441 | `115e6819e7394b45` | 1 | 1 |
| `schemes/11x13x16_m1431_Q.json.gz` | 1431 | Q | block recombination (submitted plan 11x13x16, outer 2x4x11 blocks, 24 calls): 6x4x3:54 + 6x4x4:72 + 7x4x2:45 + 7x4x3:63 | `b4382fec3d58c64f` | 4 | 2 |
| `schemes/11x14x14_m1367_ZT.json.gz` | 1367 | ZT | base 11x14x14:1367 | `6dcd1667d9f09b38` | 1 | 1 |
| `schemes/11x14x14_m1351_Q.json.gz` | 1351 | Q | base 11x14x14:1351 | `e9e62c79ac4f8bb8` | 1 | 3 |
| `schemes/11x14x15_m1429_Q.json.gz` | 1429 | Q | base 11x14x15:1429 | `aa332adf53b75f70` | 1 | 3 |
| `schemes/11x14x16_m1540_ZT.json.gz` | 1540 | ZT | base 11x14x16:1540 | `66ffb9b59462ba12` | 1 | 1 |
| `schemes/11x14x16_m1516_Q.json.gz` | 1516 | Q | block recombination (submitted plan 11x14x16, outer 2x4x11 blocks, 24 calls): 7x4x2:45 + 7x4x3:63 + 7x4x4:85 | `5cba849249822667` | 3 | 1 |
| `schemes/11x15x15_m1547_ZT.json.gz` | 1547 | ZT | base 11x15x15:1547 | `12d5cba85dbe0edc` | 1 | 1 |
| `schemes/11x15x15_m1528_Q.json.gz` | 1528 | Q | base 11x15x15:1528 | `22821423217e53b2` | 1 | 3 |
| `schemes/11x15x16_m1629_ZT.json.gz` | 1629 | ZT | base 11x15x16:1629 | `afebdbe824ab5351` | 1 | 1 |
| `schemes/11x16x16_m1740_ZT.json.gz` | 1740 | ZT | base 11x16x16:1740 | `24935921736da01a` | 1 | 1 |
| `schemes/11x16x16_m1714_Q.json.gz` | 1714 | Q | base 11x16x16:1714 | `9b9dfc70dc2d17af` | 1 | 3 |
| `schemes/12x12x12_m1038_Q.json.gz` | 1038 | Q | base 12x12x12:1038 | `9443e177c5026e17` | 1 | 3 |
| `schemes/12x12x13_m1134_Q.json.gz` | 1134 | Q | block recombination (submitted plan 12x12x13, outer 2x4x13 blocks, 27 calls): 6x3x2:30 + 6x3x3:40 + 6x3x4:54 | `3fcbf80ee3aa415a` | 3 | 1 |
| `schemes/12x12x14_m1226_Q.json.gz` | 1226 | Q | base 12x12x14:1226 | `99a36fcd78c147f6` | 1 | 3 |
| `schemes/12x12x15_m1320_ZT.json.gz` | 1320 | ZT | base 12x12x15:1320 | `4d9e23f70735097b` | 1 | 1 |
| `schemes/12x12x15_m1280_Q.json.gz` | 1280 | Q | 2x4x5:32 (x) 6x3x3:40 | `f18d6e3efa59f734` | 2 | 1 |
| `schemes/12x13x13_m1265_Q.json.gz` | 1265 | Q | base 12x13x13:1265 | `76d54eea5a3389ac` | 1 | 3 |
| `schemes/12x13x14_m1373_ZT.json.gz` | 1373 | ZT | base 12x13x14:1373 | `54470b9e83579e72` | 1 | 1 |
| `schemes/12x13x14_m1352_Q.json.gz` | 1352 | Q | base 12x13x14:1352 | `25b5311fcdfd65ca` | 1 | 3 |
| `schemes/12x13x15_m1448_ZT.json.gz` | 1448 | ZT | base 12x13x15:1448 | `2d9df2eec8bfeb1e` | 1 | 1 |
| `schemes/12x13x15_m1415_Q.json.gz` | 1415 | Q | base 12x13x15:1415 | `b80b1bed28522c79` | 1 | 3 |
| `schemes/12x13x16_m1517_ZT.json.gz` | 1517 | ZT | base 12x13x16:1517 | `2f59ab9c8db990f6` | 1 | 1 |
| `schemes/12x14x14_m1472_ZT.json.gz` | 1472 | ZT | base 12x14x14:1472 | `7391307bf10755e1` | 1 | 1 |
| `schemes/12x14x14_m1442_Q.json.gz` | 1442 | Q | base 12x14x14:1442 | `d71a55b942fe173d` | 1 | 3 |
| `schemes/12x14x15_m1528_Q.json.gz` | 1528 | Q | base 12x14x15:1528 | `bdd7567af40c407a` | 1 | 3 |
| `schemes/12x15x15_m1638_ZT.json.gz` | 1638 | ZT | base 12x15x15:1638 | `e8b7a5ec1059c88c` | 1 | 1 |
| `schemes/12x15x15_m1600_Q.json.gz` | 1600 | Q | 2x5x5:40 (x) 6x3x3:40 | `667558879ae8155e` | 2 | 3 |
| `schemes/12x16x16_m1824_ZT.json.gz` | 1824 | ZT | base 12x16x16:1824 | `dcf948b751d9f6c7` | 1 | 1 |
| `schemes/13x13x13_m1379_Q.json.gz` | 1379 | Q | base 13x13x13:1379 | `b45797b0ef00e4bd` | 1 | 1 |
| `schemes/13x13x15_m1591_ZT.json.gz` | 1591 | ZT | base 13x13x15:1591 | `e8fad7f729d6c0d8` | 1 | 1 |
| `schemes/13x13x15_m1568_Q.json.gz` | 1568 | Q | base 13x13x15:1568 | `56135295223c2147` | 1 | 3 |
| `schemes/13x13x16_m1680_Q.json.gz` | 1680 | Q | block recombination (submitted plan 13x13x16, outer 2x4x13 blocks, 27 calls): 6x4x2:39 + 6x4x3:54 + 6x4x4:72 + 7x4x2:45 + 7x4x3:63 + 7x4x4:85 | `e15849af78d0496b` | 6 | 2 |
| `schemes/13x14x15_m1643_Q.json.gz` | 1643 | Q | base 13x14x15:1643 | `2f0b7282fc19153f` | 1 | 3 |
| `schemes/13x14x16_m1779_Q.json.gz` | 1779 | Q | block recombination (submitted plan 13x14x16, outer 2x4x13 blocks, 27 calls): 7x4x2:45 + 7x4x3:63 + 7x4x4:85 | `895a48c178400123` | 3 | 1 |
| `schemes/13x16x16_m2000_ZT.json.gz` | 2000 | ZT | base 13x16x16:2000 | `7071001b7407f34f` | 1 | 1 |
| `schemes/14x14x14_m1586_Q.json.gz` | 1586 | Q | base 14x14x14:1586 | `15dd37f164e3d39a` | 1 | 1 |
| `schemes/14x14x15_m1709_Q.json.gz` | 1709 | Q | base 14x14x15:1709 | `9ea39a7ca821dc0a` | 1 | 1 |
| `schemes/14x14x16_m1939_ZT.json.gz` | 1939 | ZT | base 14x14x16:1939 | `871059a56a5803ae` | 1 | 1 |
| `schemes/14x15x15_m1894_ZT.json.gz` | 1894 | ZT | base 14x15x15:1894 | `fb13bc64ad9d79c0` | 1 | 1 |
| `schemes/14x15x15_m1836_Q.json.gz` | 1836 | Q | base 14x15x15:1836 | `9de7078844a1497d` | 1 | 1 |
| `schemes/14x15x16_m2032_ZT.json.gz` | 2032 | ZT | base 14x15x16:2032 | `535718b22f3031cb` | 1 | 1 |
| `schemes/14x16x16_m2142_ZT.json.gz` | 2142 | ZT | base 14x16x16:2142 | `65af8a095d47bfea` | 1 | 1 |
| `schemes/14x16x16_m2110_Q.json.gz` | 2110 | Q | base 14x16x16:2110 | `0711ff228ace5da9` | 1 | 1 |
| `schemes/15x15x15_m1977_Q.json.gz` | 1977 | Q | base 15x15x15:1977 | `15c75fcfa88ed9f2` | 1 | 1 |
| `schemes/15x15x16_m2105_Q.json.gz` | 2105 | Q | base 15x15x16:2105 | `bf0c213b1d3b12a4` | 1 | 1 |
| `schemes/15x16x16_m2274_ZT.json.gz` | 2274 | ZT | base 15x16x16:2274 | `fdb8c745d9b8c77f` | 1 | 1 |
| `schemes/15x16x16_m2173_Q.json.gz` | 2173 | Q | base 15x16x16:2173 | `7ed5e06ea0b4b298` | 1 | 1 |
| `schemes/16x16x16_m2352_ZT.json.gz` | 2352 | ZT | base 16x16x16:2352 | `4dc55095439474e6` | 1 | 1 |
| `schemes/16x16x16_m2228_Q.json.gz` | 2228 | Q | base 16x16x16:2228 | `77015f18b45a3ae3` | 1 | 1 |
