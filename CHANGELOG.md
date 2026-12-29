# Changelog

## 2026-12-29 - eighteen derived schemes submitted by Srikanth Putumbaka

Eighteen schemes obtained by block recombination of published schemes (`submissions/2026-12-29-putumbaka-recombination/`),
each below the value previously in the table for its format and ring. All eighteen pass `check.py` in `--reference`
mode with 0 mismatches. Values are ZT / Z / Q.

| format | before | after | changed |
|:--|:--|:--|:--|
| `5x13x15` | 675 / 675 / 671 | 675 / 675 / **667** | Q |
| `5x16x16` | 865 / 865 / 865 | 865 / 865 / **863** | Q |
| `6x13x13` | 682 / 682 / 678 | 682 / **675** / **675** | Z, Q (the scheme is integer, not ZT) |
| `7x9x13` | 563 / 563 / 560 | 563 / 563 / **557** | Q |
| `7x9x15` | 638 / 638 / 633 | 638 / 638 / **631** | Q |
| `7x12x16` | 876 / 876 / 872 | 876 / 876 / **868** | Q |
| `7x13x13` | 798 / 798 / 794 | 798 / 798 / **790** | Q |
| `7x13x14` | 852 / 852 / 849 | 852 / 852 / **842** | Q |
| `8x8x13` | 559 / 559 / 556 | 559 / 559 / **554** | Q |
| `8x11x14` | 804 / 804 / 798 | 804 / 804 / **796** | Q |
| `8x12x15` | 914 / 914 / 904 | 914 / 914 / **902** | Q |
| `9x11x13` | 833 / 833 / 831 | 833 / 833 / **828** | Q |
| `9x13x13` | 986 / 986 / 977 | 986 / 986 / **972** | Q |
| `10x11x12` | 850 / 850 / 844 | 850 / 850 / **842** | Q |
| `11x13x13` | 1200 / 1200 / 1195 | 1200 / 1200 / **1193** | Q |
| `11x13x14` | 1292 / 1292 / 1268 | 1292 / 1292 / **1264** | Q |
| `11x13x16` | 1442 / 1441 / 1441 | 1442 / 1441 / **1437** | Q |
| `13x13x16` | 1711 / 1711 / 1693 | 1711 / 1711 / **1689** | Q |

* New recipe `block recombination (submitted plan ...)`: `tools/recombine.py` (standard library only) rebuilds such a
  file from the plan in `submissions/` and the published component schemes; `tools/materialise.py` and
  `tools/rebuild.py` call it. Components and results are put in a canonical form (see the submission's README), so the
  listed files are the canonical forms of the submitted files.
* `13x13x16_m1689_Q.json.gz` is distributed (all base files MIT). The other seventeen are rebuild-only (`REBUILD.md`):
  at least one base file is a copy of a third party's scheme whose terms are not established (AlphaTensor, AlphaEvolve,
  Smirnov, Dumas-Pernet-Sedoglavic copies), or the compxed 4x4x6 scheme.
* The base file `schemes/results/Q/3x4x8_m72_Q.json` of Perminov's collection (used by `5x16x16`, `8x12x15`,
  `13x13x16`) was published after the commit the table is built from and is not in our mirror; its sha256 is not
  recorded (`rebuild.csv`, `third-party-files.csv`), `tools/rebuild.py` fetches it from commit `28f5876c` and checks
  the canonical form of the scheme instead. These three files were not rebuilt from the published base file for this
  update; the other fifteen were rebuilt from the mirror and match. `tools/sources.py` gained `COMMIT_OVERRIDES` for
  this file.
* Files that left the table because a lower one replaced them: `7x9x13_m560_Q`, `8x8x13_m556_Q`, `7x12x16_m872_Q`,
  `5x13x15_m671_Q`, `7x13x13_m794_Q`, `8x11x14_m798_Q`, `7x13x14_m849_Q`, `10x11x12_m844_Q`, `8x12x15_m904_Q`,
  `9x13x13_m977_Q`, `11x13x13_m1195_Q`, `11x13x14_m1268_Q`, `7x9x15_m633_Q`, `9x11x13_m831_Q`, `13x13x16_m1693_Q`,
  `6x13x13_m678_Q` (five of them had been distributed in `schemes/`). Table: 1171 files, 738 distributed, 433 rebuild-only.
* `compare.csv` keeps the public tables as read at the commits named in `README.md`. The live Perminov table on
  2026-12-29 differs from that snapshot in two of these cells: `8x8x13` Q 556 (snapshot 559) and `8x12x15` Q 903
  (snapshot 904); the Lille index page read on 2026-12-29 lists `7x9x13` 562, `7x12x16` 878, `9x11x13` 835,
  `9x13x13` 981, `10x11x12` 849, `11x13x13` 1205, `11x13x14` 1292, `11x13x16` 1446 (snapshot: 560, 876, 831, 977,
  844, 1195, 1268, 1444). All eighteen entries are below both the snapshot and the live values.
* `CONTRIBUTORS.md` lists the entries; `table.md` carries the credit line in the recipe column.

## Version 1

Initial release: 680 formats, 1169 files, 742 distributed.
