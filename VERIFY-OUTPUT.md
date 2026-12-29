# Output of the verification runs

## 2026-12-29, third update, after adding the fourteen schemes of the fourth and fifth submissions (`CHANGELOG.md`)

Run on 2026-12-29, macOS (arm64), Python 3.14.2, one process.

### `./verify_all.sh` on the distributed files

    $ ./verify_all.sh
    self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), rejects corrupted files, in both modes
    files in table: 1175  checked: 732  failed: 0  rebuild-only, not present: 443  coefficients checked: 763954363  seconds: 73
    ALL PRESENT FILES VERIFIED

Exit status 0. All 732 files in `schemes/` were read from disk; for each, the sha256 of the uncompressed JSON equals the
value in `table.csv`, the exact check passes, and format, rank and ring agree with the table. The 443 files that are not
distributed were not present and are reported as such.

### `./verify_all.sh` on the whole table, before the files that are not distributed were removed from `schemes/`

In this run `tools/materialise.py` had written all 1175 files, so `verify_all.sh` was run once on the whole table
(the files that are not distributed were then removed from `schemes/`, and the run above repeated on what is distributed):

    $ ./verify_all.sh
    self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), rejects corrupted files, in both modes
    files in table: 1175  checked: 1175  failed: 0  rebuild-only, not present: 0  coefficients checked: 1490591814  seconds: 250
    ALL PRESENT FILES VERIFIED

### The submitted schemes, `check.py --reference` (plain triple loop) on the files as submitted

Fourteen files were submitted in two batches (three and eleven); all fourteen are in the table.

    5x11x12_m453_Q.json.gz: VALID format 5x11x12 rank 453 ring Q checked 435600 mismatches 0 (reference)
    6x11x11_m488_Q.json.gz: VALID format 6x11x11 rank 488 ring Q checked 527076 mismatches 0 (reference)
    7x13x15_m898_Q.json.gz: VALID format 7x13x15 rank 898 ring Q checked 1863225 mismatches 0 (reference)
    5x13x15_m666_Q.json.gz: VALID format 5x13x15 rank 666 ring Q checked 950625 mismatches 0 (reference)
    5x14x15_m711_Q.json.gz: VALID format 5x14x15 rank 711 ring Q checked 1102500 mismatches 0 (reference)
    5x15x15_m759_Q.json.gz: VALID format 5x15x15 rank 759 ring Q checked 1265625 mismatches 0 (reference)
    5x9x12_m372_Q.json.gz: VALID format 5x9x12 rank 372 ring Q checked 291600 mismatches 0 (reference)
    5x9x14_m434_Q.json.gz: VALID format 5x9x14 rank 434 ring Q checked 396900 mismatches 0 (reference)
    6x14x14_m766_Q.json.gz: VALID format 6x14x14 rank 766 ring Q checked 1382976 mismatches 0 (reference)
    7x10x13_m611_Q.json.gz: VALID format 7x10x13 rank 611 ring Q checked 828100 mismatches 0 (reference)
    7x9x11_m476_Q.json.gz: VALID format 7x9x11 rank 476 ring Q checked 480249 mismatches 0 (reference)
    8x8x13_m552_Q.json.gz: VALID format 8x8x13 rank 552 ring Q checked 692224 mismatches 0 (reference)
    9x10x13_m755_Q.json.gz: VALID format 9x10x13 rank 755 ring Q checked 1368900 mismatches 0 (reference)
    9x13x13_m969_Q.json.gz: VALID format 9x13x13 rank 969 ring Q checked 2313441 mismatches 0 (reference)
    files: 14  valid: 14  invalid: 0

The files listed in the table are the canonical forms of these files (same products, rescaled per product; see the
submissions' READMEs); each listed file was checked again in the build (`tools/materialise.py` verifies every cell in
memory).

### `tools/rebuild.py --offline --local-mirror` on the fourteen new files (and one of the old)

    $ python3 -I tools/rebuild.py --offline --local-mirror <mirror> --cache <cache> --out <dir> schemes/5x11x12_m453_Q.json.gz schemes/6x11x11_m488_Q.json.gz schemes/7x13x15_m898_Q.json.gz schemes/5x9x12_m372_Q.json.gz schemes/5x9x14_m434_Q.json.gz schemes/5x13x15_m666_Q.json.gz schemes/5x14x15_m711_Q.json.gz schemes/5x15x15_m759_Q.json.gz schemes/6x14x14_m766_Q.json.gz schemes/7x9x11_m476_Q.json.gz schemes/7x10x13_m611_Q.json.gz schemes/8x8x13_m552_Q.json.gz schemes/9x10x13_m755_Q.json.gz schemes/9x13x13_m969_Q.json.gz schemes/3x4x9_m80_Q.json.gz
    schemes/5x11x12_m453_Q.json.gz: REBUILT rank 453 ring Q, exact check passed (435600 coefficients), sha256 matches 56c3f7609612d0a00fc7c3e5a99abedcf1d96d407723f0412c49b433b293d19e; base files: 4 mirror; 1.0 s
    schemes/6x11x11_m488_Q.json.gz: REBUILT rank 488 ring Q, exact check passed (527076 coefficients), sha256 matches 57332501c4f17f91adfb338ac08894faa9827892bca5105cb81ff6768736bff3; base files: 2 mirror, 2 cached; 1.0 s
    schemes/7x13x15_m898_Q.json.gz: REBUILT rank 898 ring Q, exact check passed (1863225 coefficients), sha256 matches fd1592f8fbfece30d3b994e2f689c2fe0eb42f8041d6279b312758780ea776ec; base files: 8 mirror; 0.6 s
    schemes/5x9x12_m372_Q.json.gz: REBUILT rank 372 ring Q, exact check passed (291600 coefficients), sha256 matches dee445d2aa19b5f7d997e03fd201cdb9dd748f69af986b48f5733e615866cd51; base files: 2 mirror, 1 cached; 0.2 s
    schemes/5x9x14_m434_Q.json.gz: REBUILT rank 434 ring Q, exact check passed (396900 coefficients), sha256 matches 9957f358bb708de31b56b44859da571f19af8bb97241cc40a9fd66c2ac116b2d; base files: 2 mirror, 2 cached; 0.2 s
    schemes/5x13x15_m666_Q.json.gz: REBUILT rank 666 ring Q, exact check passed (950625 coefficients), sha256 matches df31850fa85a5898439c8fec6a6448e538b193d14d7f7e66d2e00a8a0bf5e20a; base files: 2 mirror, 2 cached; 0.2 s
    schemes/5x14x15_m711_Q.json.gz: REBUILT rank 711 ring Q, exact check passed (1102500 coefficients), sha256 matches ab575905eea528358a6f3b37794ae2bae2c7ab2c9d427c57f6fd77fdc7ffc6f0; base files: 1 mirror, 4 cached; 0.2 s
    schemes/5x15x15_m759_Q.json.gz: REBUILT rank 759 ring Q, exact check passed (1265625 coefficients), sha256 matches 6843b77b6a76a279a0fbd819bec9afdb1f4473d69c842c3dc14f562f417a3112; base files: 2 mirror, 3 cached; 0.4 s
    schemes/6x14x14_m766_Q.json.gz: REBUILT rank 766 ring Q, exact check passed (1382976 coefficients), sha256 matches 11b5c3da8df3a85330b895696c10dbd5f113f1ba1db1865c88bcd75270e8cbba; base files: 3 cached; 0.3 s
    schemes/7x9x11_m476_Q.json.gz: REBUILT rank 476 ring Q, exact check passed (480249 coefficients), sha256 matches fa74fbfa9bb01eb1e126aeeca3f2314fd8df099dfc452a56e12ef6f14a8f5ae3; base files: 2 mirror, 2 cached; 0.2 s
    schemes/7x10x13_m611_Q.json.gz: REBUILT rank 611 ring Q, exact check passed (828100 coefficients), sha256 matches a4ebb8e3341933f6abfad4426ba4a7d6ee253227b3296cc16ad352d3023a9382; base files: 4 cached; 0.2 s
    schemes/8x8x13_m552_Q.json.gz: REBUILT rank 552 ring Q, exact check passed (692224 coefficients), sha256 matches 6315853b05de2afba19a3abc0a6626539ce5a684c9dd8bba829b484256b7b08b; base files: 1 mirror, 2 cached; 0.2 s
    schemes/9x10x13_m755_Q.json.gz: REBUILT rank 755 ring Q, exact check passed (1368900 coefficients), sha256 matches a65bd225b0fc679935601d3714d284afdf3844a5bb0595fef909d1978c0b8a55; base files: 1 mirror, 3 cached; 0.4 s
    schemes/9x13x13_m969_Q.json.gz: REBUILT rank 969 ring Q, exact check passed (2313441 coefficients), sha256 matches 7e36a7965622ddee174f54b27481a64748e12f8f0be508e08766bcf5ee0632dd; base files: 6 cached; 0.5 s
    schemes/3x4x9_m80_Q.json.gz: REBUILT rank 80 ring Q, exact check passed (11664 coefficients), sha256 matches c97b43c045f075844ff423dc0253371fa9a8a35beeb864501362f2eed18e193e; base files: 1 mirror; 0.0 s
    requested: 15  rebuilt and matched: 15  failed: 0

Every base file of the fourteen new files is in the mirror at the commits named in `README.md`. The eleven files of the
fifth submission are the first built from plans with `params` (`tools/recombine.py`, `_blocks_from_params`); every one
of them rebuilds, from the base files in the mirror, to the sha256 of the canonical form of the submitted file.

## 2026-12-29, second update, after adding the eleven schemes of the second and third submissions (`CHANGELOG.md`)

Run on 2026-12-29, macOS (arm64), Python 3.14.2, one process.

### `./verify_all.sh` on the distributed files

    $ ./verify_all.sh
    self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), rejects corrupted files, in both modes
    files in table: 1171  checked: 733  failed: 0  rebuild-only, not present: 438  coefficients checked: 764389963  seconds: 79
    ALL PRESENT FILES VERIFIED

Exit status 0. All 733 files in `schemes/` were read from disk; for each, the sha256 of the uncompressed JSON equals the
value in `table.csv`, the exact check passes, and format, rank and ring agree with the table. The 438 files that are not
distributed were not present and are reported as such.

### The submitted schemes, `check.py --reference` (plain triple loop) on the files as submitted

Thirteen files were submitted in two batches; `7x16x16` 1142 and `5x16x16` 862 of the first of them were superseded by
lower files of the second in the same update and are not in the table.

    11x13x16_m1431_Q.json.gz: VALID format 11x13x16 rank 1431 ring Q checked 5234944 mismatches 0 (reference)
    11x14x16_m1516_Q.json.gz: VALID format 11x14x16 rank 1516 ring Q checked 6071296 mismatches 0 (reference)
    11x12x12_m964_Q.json.gz: VALID format 11x12x12 rank 964 ring Q checked 2509056 mismatches 0 (reference)
    10x12x12_m896_Q.json.gz: VALID format 10x12x12 rank 896 ring Q checked 2073600 mismatches 0 (reference)
    7x16x16_m1142_Q.json.gz: VALID format 7x16x16 rank 1142 ring Q checked 3211264 mismatches 0 (reference)
    5x16x16_m862_Z.json.gz: VALID format 5x16x16 rank 862 ring Z checked 1638400 mismatches 0 (reference)
    files: 6  valid: 6  invalid: 0
    13x14x16_m1779_Q.json.gz: VALID format 13x14x16 rank 1779 ring Q checked 8479744 mismatches 0 (reference)
    13x13x16_m1680_Q.json.gz: VALID format 13x13x16 rank 1680 ring Q checked 7311616 mismatches 0 (reference)
    7x16x16_m1134_Q.json.gz: VALID format 7x16x16 rank 1134 ring Q checked 3211264 mismatches 0 (reference)
    12x12x13_m1134_Q.json.gz: VALID format 12x12x13 rank 1134 ring Q checked 3504384 mismatches 0 (reference)
    5x16x16_m858_Z.json.gz: VALID format 5x16x16 rank 858 ring Z checked 1638400 mismatches 0 (reference)
    6x13x14_m713_Q.json.gz: VALID format 6x13x14 rank 713 ring Q checked 1192464 mismatches 0 (reference)
    10x13x16_m1308_Q.json.gz: VALID format 10x13x16 rank 1308 ring Q checked 4326400 mismatches 0 (reference)
    files: 7  valid: 7  invalid: 0

The files listed in the table are the canonical forms of these files (same products, rescaled per product; see the
submissions' READMEs); each listed file was checked again in the build (`tools/materialise.py` verifies every cell in
memory).

### `tools/rebuild.py --offline --local-mirror` on the eleven new files (and one of the old)

    $ python3 -I tools/rebuild.py --offline --local-mirror <mirror> --cache <cache> --out <dir> schemes/10x12x12_m896_Q.json.gz schemes/11x12x12_m964_Q.json.gz schemes/11x13x16_m1431_Q.json.gz schemes/11x14x16_m1516_Q.json.gz schemes/5x16x16_m858_Z.json.gz schemes/6x13x14_m713_Q.json.gz schemes/7x16x16_m1134_Q.json.gz schemes/10x13x16_m1308_Q.json.gz schemes/12x12x13_m1134_Q.json.gz schemes/13x13x16_m1680_Q.json.gz schemes/13x14x16_m1779_Q.json.gz schemes/3x4x9_m80_Q.json.gz
    schemes/10x12x12_m896_Q.json.gz: REBUILT rank 896 ring Q, exact check passed (2073600 coefficients), sha256 matches 9ac2707199e3706fc34345d5351897f60baa96ed45c173a212c680cfe4e6e11d; base files: 2 mirror; 1.1 s
    schemes/11x12x12_m964_Q.json.gz: REBUILT rank 964 ring Q, exact check passed (2509056 coefficients), sha256 matches 8211e9927476b415f4fa387b72e5d52e63988736a5d89c98e52c808370c32f31; base files: 1 mirror, 2 cached; 1.2 s
    schemes/11x13x16_m1431_Q.json.gz: REBUILT rank 1431 ring Q, exact check passed (5234944 coefficients), sha256 matches b4382fec3d58c64f72e40cb8372449ecab40907ce78a159fad2e6695ef223960; base files: 3 mirror, 1 cached; 0.8 s
    schemes/11x14x16_m1516_Q.json.gz: REBUILT rank 1516 ring Q, exact check passed (6071296 coefficients), sha256 matches 5cba8492498226674545572d06098ac767bce6f894513bc413c561e7d7de2cd8; base files: 1 mirror, 2 cached; 0.8 s
    schemes/5x16x16_m858_Z.json.gz: REBUILT rank 858 ring Z, exact check passed (1638400 coefficients), sha256 matches 97494ef3904209cbfcae321b325f9fa6d1f065cf47d189fdc63460937e761fc0; base files: 4 mirror; 0.8 s
    schemes/6x13x14_m713_Q.json.gz: REBUILT rank 713 ring Q, exact check passed (1192464 coefficients), sha256 matches 9e303bcf8318bc7fde1741c4b310d16982dc39383c26704dc0ca2b17ef31d4b9; base files: 1 mirror, 3 cached; 0.6 s
    schemes/7x16x16_m1134_Q.json.gz: REBUILT rank 1134 ring Q, exact check passed (3211264 coefficients), sha256 matches c53dd34607442445ab9a95219912ace35947eb6cabb08fe5197aea650df2a5f6; base files: 1 mirror, 3 cached; 1.2 s
    schemes/10x13x16_m1308_Q.json.gz: REBUILT rank 1308 ring Q, exact check passed (4326400 coefficients), sha256 matches ccabab3128f593f02ba52013ee9f9431c44f470ff8c88ed083b60005b24e5594; base files: 3 mirror; 0.7 s
    schemes/12x12x13_m1134_Q.json.gz: REBUILT rank 1134 ring Q, exact check passed (3504384 coefficients), sha256 matches 3fcbf80ee3aa415aa5c4a7906284aaec09e79a1b013e4d525f977c03b6ae0525; base files: 3 cached; 1.4 s
    schemes/13x13x16_m1680_Q.json.gz: REBUILT rank 1680 ring Q, exact check passed (7311616 coefficients), sha256 matches e15849af78d0496b3b7201c4d56162cfd38ffeb516afcb09260a53685666f874; base files: 1 mirror, 5 cached; 1.1 s
    schemes/13x14x16_m1779_Q.json.gz: REBUILT rank 1779 ring Q, exact check passed (8479744 coefficients), sha256 matches 895a48c178400123450c1092689e386a8c2ae6695f8b5904c37f8fc1c3a2fd86; base files: 3 cached; 1.0 s
    schemes/3x4x9_m80_Q.json.gz: REBUILT rank 80 ring Q, exact check passed (11664 coefficients), sha256 matches c97b43c045f075844ff423dc0253371fa9a8a35beeb864501362f2eed18e193e; base files: 1 mirror; 0.0 s
    requested: 12  rebuilt and matched: 12  failed: 0

Every base file of the eleven new files is in the mirror at the commits named in `README.md`; the mirror used here also
held Perminov's `schemes/results/Q/3x4x8_m72_Q.json` (commit `28f5876c`, see the entry below), so the whole table,
including the three files of the first submission that use it, was rebuilt and verified in memory by
`tools/materialise.py` in this run.

## 2026-12-29, after adding the eighteen submitted schemes (`CHANGELOG.md`)

Run on 2026-12-29, macOS (arm64), Python 3.14.2, one process.

### `./verify_all.sh` on the distributed files

    $ ./verify_all.sh
    self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), rejects corrupted files, in both modes
    files in table: 1171  checked: 738  failed: 0  rebuild-only, not present: 433  coefficients checked: 790835275  seconds: 97
    ALL PRESENT FILES VERIFIED

Exit status 0. All 738 files in `schemes/` were read from disk; for each, the sha256 of the uncompressed JSON equals the
value in `table.csv`, the exact check passes, and format, rank and ring agree with the table. The 433 files that are not
distributed were not present and are reported as such.

### The submitted schemes, `check.py --reference` (plain triple loop) on the files as submitted

Twenty-one files were submitted in three batches; `7x12x16` 870, `6x13x13` 676 and `5x13x15` 668 were superseded by
lower submissions in the same update and are not in the table.

    7x9x13_m557_Q.json.gz: VALID format 7x9x13 rank 557 ring Q checked 670761 mismatches 0 (reference)
    8x8x13_m554_Q.json.gz: VALID format 8x8x13 rank 554 ring Q checked 692224 mismatches 0 (reference)
    5x16x16_m863_Q.json.gz: VALID format 5x16x16 rank 863 ring Q checked 1638400 mismatches 0 (reference)
    7x12x16_m870_Q.json.gz: VALID format 7x12x16 rank 870 ring Q checked 1806336 mismatches 0 (reference)
    11x13x16_m1437_Q.json.gz: VALID format 11x13x16 rank 1437 ring Q checked 5234944 mismatches 0 (reference)
    files: 5  valid: 5  invalid: 0
    10x11x12_m842_Q.json.gz: VALID format 10x11x12 rank 842 ring Q checked 1742400 mismatches 0 (reference)
    11x13x13_m1193_Q.json.gz: VALID format 11x13x13 rank 1193 ring Q checked 3455881 mismatches 0 (reference)
    11x13x14_m1264_Q.json.gz: VALID format 11x13x14 rank 1264 ring Q checked 4008004 mismatches 0 (reference)
    5x13x15_m668_Q.json.gz: VALID format 5x13x15 rank 668 ring Q checked 950625 mismatches 0 (reference)
    6x13x13_m676_Z.json.gz: VALID format 6x13x13 rank 676 ring Z checked 1028196 mismatches 0 (reference)
    7x13x13_m790_Q.json.gz: VALID format 7x13x13 rank 790 ring Q checked 1399489 mismatches 0 (reference)
    7x13x14_m842_Q.json.gz: VALID format 7x13x14 rank 842 ring Q checked 1623076 mismatches 0 (reference)
    8x11x14_m796_Q.json.gz: VALID format 8x11x14 rank 796 ring Q checked 1517824 mismatches 0 (reference)
    8x12x15_m902_Q.json.gz: VALID format 8x12x15 rank 902 ring Q checked 2073600 mismatches 0 (reference)
    9x13x13_m972_Q.json.gz: VALID format 9x13x13 rank 972 ring Q checked 2313441 mismatches 0 (reference)
    files: 10  valid: 10  invalid: 0
    13x13x16_m1689_Q.json.gz: VALID format 13x13x16 rank 1689 ring Q checked 7311616 mismatches 0 (reference)
    5x13x15_m667_Q.json.gz: VALID format 5x13x15 rank 667 ring Q checked 950625 mismatches 0 (reference)
    6x13x13_m675_Z.json.gz: VALID format 6x13x13 rank 675 ring Z checked 1028196 mismatches 0 (reference)
    7x12x16_m868_Q.json.gz: VALID format 7x12x16 rank 868 ring Q checked 1806336 mismatches 0 (reference)
    7x9x15_m631_Q.json.gz: VALID format 7x9x15 rank 631 ring Q checked 893025 mismatches 0 (reference)
    9x11x13_m828_Q.json.gz: VALID format 9x11x13 rank 828 ring Q checked 1656369 mismatches 0 (reference)
    files: 6  valid: 6  invalid: 0

The files listed in the table are the canonical forms of these files (same products, rescaled per product; see the
submission's README); each listed file was checked again in the build (`tools/materialise.py` verifies every cell in
memory) and, for the distributed one, by `verify_all.sh` above.

### `tools/rebuild.py --offline --local-mirror` on files of the new recipe (and one of the old)

    $ python3 -I tools/rebuild.py --offline --local-mirror <mirror> schemes/7x9x13_m557_Q.json.gz schemes/11x13x16_m1437_Q.json.gz schemes/6x13x13_m675_Z.json.gz schemes/10x11x12_m842_Q.json.gz schemes/7x12x16_m868_Q.json.gz schemes/5x16x16_m863_Q.json.gz schemes/3x4x9_m80_Q.json.gz
    schemes/7x9x13_m557_Q.json.gz: REBUILT rank 557 ring Q, exact check passed (670761 coefficients), sha256 matches 0cb182436ad3798830018967b2e34df570b919044e1b071221275319f219b672; base files: 5 mirror; 0.2 s
    schemes/11x13x16_m1437_Q.json.gz: REBUILT rank 1437 ring Q, exact check passed (5234944 coefficients), sha256 matches 9ad6bf453841651f9fd713a4a455ab3ecf7a8aec2634faa39ff171fd8fd532f4; base files: 4 mirror, 1 cached; 0.6 s
    schemes/6x13x13_m675_Z.json.gz: REBUILT rank 675 ring Z, exact check passed (1028196 coefficients), sha256 matches e2055bb98e3e1cf419a330cf92bc91fdcadcc7f5ec0b976dbfd1ec8ce1db979d; base files: 3 mirror, 2 cached; 0.4 s
    schemes/10x11x12_m842_Q.json.gz: REBUILT rank 842 ring Q, exact check passed (1742400 coefficients), sha256 matches bebb28595bdb9333c88a70a5b905a170d9b8ea52456e29e89a66a68277d28c8d; base files: 3 mirror, 2 cached; 0.5 s
    schemes/7x12x16_m868_Q.json.gz: REBUILT rank 868 ring Q, exact check passed (1806336 coefficients), sha256 matches 140ce47d9fef0a33a098fe3d5b6959d82fcc712432f644c7e79c7bb033b4094a; base files: 2 mirror, 2 cached; 0.8 s
    schemes/5x16x16_m863_Q.json.gz: FAILED: base file not available offline: dronperminov_FastMatrixMultiplication/repo/schemes/results/Q/3x4x8_m72_Q.json
    schemes/3x4x9_m80_Q.json.gz: REBUILT rank 80 ring Q, exact check passed (11664 coefficients), sha256 matches c97b43c045f075844ff423dc0253371fa9a8a35beeb864501362f2eed18e193e; base files: 1 mirror; 0.0 s
    requested: 7  rebuilt and matched: 6  failed: 1

`5x16x16_m863_Q.json.gz` fails offline because its base file `schemes/results/Q/3x4x8_m72_Q.json` of Perminov's
collection is not in the mirror (it was published after the commit the mirror holds); online, `rebuild.py` downloads it
from commit `28f5876c`. Rebuild test from the published base file for `5x16x16`, `8x12x15` and `13x13x16`: not run.
All fifteen other submitted files were rebuilt from the mirror during the build and their sha256 match the table.

## Version 1 (initial release, 1169 files)

Run on 2026-12-29, macOS (arm64), Python 3.14.2, one process.

## `./verify_all.sh` on the distributed files

    $ ./verify_all.sh
    self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), rejects corrupted files, in both modes
    files in table: 1169  checked: 742  failed: 0  rebuild-only, not present: 427  coefficients checked: 793775348  seconds: 87
    ALL PRESENT FILES VERIFIED

Exit status 0. All 742 files in `schemes/` were read from disk; for each, the sha256 of the uncompressed JSON equals the
value in `table.csv`, the exact check passes, and format, rank and ring agree with the table. The 427 files that are not
distributed were not present and are reported as such.

## `tools/rebuild.py`, base files downloaded from their original location

    $ python3 -I tools/rebuild.py schemes/3x4x9_m80_Q.json.gz schemes/4x8x12_m272_ZT.json.gz schemes/4x4x4_m48_Q.json.gz schemes/2x4x5_m32_Q.json.gz schemes/7x7x10_m344_Q.json.gz
    schemes/3x4x9_m80_Q.json.gz: REBUILT rank 80 ring Q, exact check passed (11664 coefficients), sha256 matches c97b43c045f075844ff423dc0253371fa9a8a35beeb864501362f2eed18e193e; base files: 1 download; 0.8 s
    schemes/4x8x12_m272_ZT.json.gz: REBUILT rank 272 ring ZT, exact check passed (147456 coefficients), sha256 matches d31dc02e5238433a12c7bc395880e78bfbf51d45f2898905e352952c32187478; base files: 1 download; 0.4 s
    schemes/4x4x4_m48_Q.json.gz: REBUILT rank 48 ring Q, exact check passed (4096 coefficients), sha256 matches e3159003e8edb1f34f5dce27af118394700074e7f612be54405685063125221e; base files: 1 download; 0.3 s
    schemes/2x4x5_m32_Q.json.gz: REBUILT rank 32 ring Q, exact check passed (1600 coefficients), sha256 matches d4afac828a02725bf29b9bb809852efc9f81100df2b5e6990c369505dfa897a2; base files: 1 download; 0.2 s
    schemes/7x7x10_m344_Q.json.gz: REBUILT rank 344 ring Q, exact check passed (240100 coefficients), sha256 matches 657166810201b52a79743d5720b4bc420b43293063935939c9b64a03022e4931; base files: 4 download, 1 cached; 1.4 s
    requested: 5  rebuilt and matched: 5  failed: 0

## `tools/rebuild.py`, base files taken from local clones (`--offline --local-mirror`)

Eight files, one of each kind of recipe and source:

    schemes/3x4x9_m80_Q.json.gz: REBUILT rank 80 ring Q, exact check passed (11664 coefficients), sha256 matches c97b43c045f075844ff423dc0253371fa9a8a35beeb864501362f2eed18e193e; base files: 1 mirror; 0.0 s
    schemes/4x8x12_m272_ZT.json.gz: REBUILT rank 272 ring ZT, exact check passed (147456 coefficients), sha256 matches d31dc02e5238433a12c7bc395880e78bfbf51d45f2898905e352952c32187478; base files: 1 mirror; 0.1 s
    schemes/2x5x11_m86_ZT.json.gz: REBUILT rank 86 ring ZT, exact check passed (12100 coefficients), sha256 matches 17074970d3e3d23aa09e7b7a08efe10a4a12c5cfbbd1b34f300af03e8470a565; base files: 1 mirror; 0.0 s
    schemes/4x4x4_m48_Q.json.gz: REBUILT rank 48 ring Q, exact check passed (4096 coefficients), sha256 matches e3159003e8edb1f34f5dce27af118394700074e7f612be54405685063125221e; base files: 1 mirror; 0.0 s
    schemes/2x4x5_m32_Q.json.gz: REBUILT rank 32 ring Q, exact check passed (1600 coefficients), sha256 matches d4afac828a02725bf29b9bb809852efc9f81100df2b5e6990c369505dfa897a2; base files: 1 mirror; 0.0 s
    schemes/7x7x10_m344_Q.json.gz: REBUILT rank 344 ring Q, exact check passed (240100 coefficients), sha256 matches 657166810201b52a79743d5720b4bc420b43293063935939c9b64a03022e4931; base files: 4 mirror, 1 cached; 0.1 s
    schemes/7x9x16_m664_Z.json.gz: REBUILT rank 664 ring Z, exact check passed (1016064 coefficients), sha256 matches 08768b3fb7f972f55186745e811596794d3a4d595d6e871a7b3fa23304da0eed; base files: 2 mirror; 0.1 s
    schemes/8x12x12_m720_Q.json.gz: REBUILT rank 720 ring Q, exact check passed (1327104 coefficients), sha256 matches 330b05d189efaeffdda24c87f0633c204e0cb5464994f040cffb9a779c55ff98; base files: 1 mirror, 1 cached; 0.1 s
    requested: 8  rebuilt and matched: 8  failed: 0

All 427 files (`--all --offline --local-mirror ...`), last line of the output:

    requested: 427  rebuilt and matched: 427  failed: 0

Every one of the 427 lines before it reports `REBUILT ... exact check passed ... sha256 matches`.

## `./verify_all.sh` with all files present

Run in a separate copy of this folder in which all 1169 files had been written by `tools/materialise.py`:

    self-test: accepts 2x2x2:7 (integer, gzip-compressed, and rescaled rational), rejects corrupted files, in both modes
    files in table: 1169  checked: 1169  failed: 0  rebuild-only, not present: 0  coefficients checked: 1480852896  seconds: 280
    ALL PRESENT FILES VERIFIED
