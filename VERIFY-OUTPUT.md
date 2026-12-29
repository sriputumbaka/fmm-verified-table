# Output of the verification runs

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
