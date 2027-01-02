# Changelog

## 2027-01-02 - correction to FINDINGS.md, item 1

Item 1 said that 39 files of `solven-eu/matmulcatalog_schemes` carry `"z2": false`. They do not. They are labelled correctly:
`"fields": ["F2"]`, with `Z` and `Q` under `"fields_not"`. The table, the scheme files and the counts do not change.

## 2026-12-29 (third update) - fourteen more derived schemes submitted by Srikanth Putumbaka

Fourteen files were submitted in two further batches (`submissions/2026-12-29-putumbaka-recombination-4/`, three
files, and `submissions/2026-12-29-putumbaka-recombination-5/`, eleven files), all obtained by block recombination of
published schemes. Each replaces the entry previously in the table for its format and ring; three of them replace
entries of the first submission of the day (`5x13x15` 667, `8x8x13` 554, `9x13x13` 972). All fourteen pass `check.py`
in `--reference` mode with 0 mismatches (`VERIFY-OUTPUT.md`); all fourteen were rebuilt from the mirror by
`tools/rebuild.py` and match. Values are ZT / Z / Q.

| format | before | after | changed | submission |
|:--|:--|:--|:--|:--|
| `5x9x12` | 377 / 377 / 377 | 377 / 377 / **372** | Q | 5 |
| `5x9x14` | 441 / 441 / 438 | 441 / 441 / **434** | Q | 5 |
| `5x11x12` | 459 / 459 / 454 | 459 / 459 / **453** | Q | 4 |
| `5x13x15` | 675 / 675 / 667 | 675 / 675 / **666** | Q | 5 |
| `5x14x15` | 722 / 722 / 712 | 722 / 722 / **711** | Q | 5 |
| `5x15x15` | 761 / 761 / 761 | 761 / 761 / **759** | Q | 5 |
| `6x11x11` | 492 / 492 / 490 | 492 / 492 / **488** | Q | 4 |
| `6x14x14` | 777 / 777 / 768 | 777 / 777 / **766** | Q | 5 |
| `7x9x11` | 478 / 478 / 478 | 478 / 478 / **476** | Q | 5 |
| `7x10x13` | 614 / 613 / 613 | 614 / 613 / **611** | Q | 5 |
| `7x13x15` | 903 / 903 / 899 | 903 / 903 / **898** | Q | 4 |
| `8x8x13` | 559 / 559 / 554 | 559 / 559 / **552** | Q | 5 |
| `9x10x13` | 763 / 763 / 756 | 763 / 763 / **755** | Q | 5 |
| `9x13x13` | 986 / 986 / 972 | 986 / 986 / **969** | Q | 5 |

* The fourth submission uses the recipe of the earlier ones (`block recombination (submitted plan ...)`, plans with
  `packets`). The fifth submission's plans extend one axis of the outer block format by a dual basis (the submitter's
  construction, described in its README) and carry `params` instead of `packets`; `tools/recombine.py` gained this
  plan form (an exact matrix inverse and the extension of the block factors, `_blocks_from_params`). The construction
  with `packets` is unchanged, and the 23 earlier recombination entries still in the table rebuild to the same files
  (`tools/materialise.py` rebuilt and checked every file that is not distributed in this run; `table.csv` differs
  from the previous version in exactly the fourteen Q cells above). Every base file of both submissions is in the
  mirror at the commits the table is built from, so every base file's sha256 is recorded (`rebuild.csv`). Three
  components of the fifth submission are naive schemes of formats with a dimension 1, and two are direct sums of two
  copies of a published scheme.
* None of the fourteen files is distributed: each uses at least one component that is a copy of a third party's
  scheme whose terms are not established (AlphaTensor, AlphaEvolve, Smirnov, Dumas-Pernet-Sedoglavic copies), and
  `7x13x15` also uses the compxed 4x4x6 scheme, which grants no licence. All fourteen are rebuild-only (`REBUILD.md`).
* Files that left the table because a lower one replaced them: `5x9x14_m438_Q`, `5x11x12_m454_Q`, `5x13x15_m667_Q`,
  `5x14x15_m712_Q`, `6x11x11_m490_Q`, `6x14x14_m768_Q`, `7x13x15_m899_Q`, `8x8x13_m554_Q`, `9x10x13_m756_Q`,
  `9x13x13_m972_Q` (one of them had been distributed in `schemes/`: `5x11x12_m454_Q`). For `5x9x12`, `5x15x15`,
  `7x9x11` and `7x10x13` the Q column previously pointed to the integer file, so the table gains four files.
  Table: 1175 files, 732 distributed, 443 rebuild-only.
* `compare.csv` keeps the public tables as read at the commits named in `README.md`. The live Perminov table on
  2026-12-29 (ZT / Z / Q) reads `7x13x15` 903 / 903 / 899 (snapshot 909 / 909 / 899) and `8x8x13` 559 / 559 / 556
  (snapshot 559 / 559 / 559); for the other twelve formats it equals the snapshot: `5x9x12` 377 / 377 / 377, `5x9x14`
  441 / 441 / 438, `5x11x12` 459 / 459 / 454, `5x13x15` 675 / 675 / 671, `5x14x15` 722 / 722 / 712, `5x15x15`
  761 / 761 / 761, `6x11x11` 492 / 492 / 490, `6x14x14` 777 / 777 / 768, `7x9x11` 478 / 478 / 478, `7x10x13`
  614 / 613 / 613, `9x10x13` 763 / 763 / 756, `9x13x13` 986 / 986 / 977. All fourteen entries are below both the
  snapshot and the live values.
* `CONTRIBUTORS.md` lists the entries; `table.md` carries the credit line in the recipe column.

## 2026-12-29 (second update) - eleven more derived schemes submitted by Srikanth Putumbaka

Thirteen files were submitted in two further batches (`submissions/2026-12-29-putumbaka-recombination-2/`, six files, and
`submissions/2026-12-29-putumbaka-recombination-3/`, seven files), all obtained by block recombination of published
schemes. Two of the second batch (`7x16x16` 1142 over Q and `5x16x16` 862 over Z) were superseded by lower files of the
third batch in the same update and are not listed; the eleven others replace the entries previously in the table for
their format and ring, three of which were entries of the first submission of the day (`13x13x16` 1689, `11x13x16`
1437, `5x16x16` 863). All thirteen submitted files pass `check.py` in `--reference` mode with 0 mismatches
(`VERIFY-OUTPUT.md`); all eleven listed files were rebuilt from the mirror by `tools/rebuild.py` and match. Values are
ZT / Z / Q.

| format | before | after | changed | submission |
|:--|:--|:--|:--|:--|
| `5x16x16` | 865 / 865 / 863 | 865 / **858** / **858** | Z, Q (the scheme is integer, not ZT) | 3 |
| `6x13x14` | 730 / 729 / 716 | 730 / 729 / **713** | Q | 3 |
| `7x16x16` | 1158 / 1158 / 1143 | 1158 / 1158 / **1134** | Q | 3 |
| `10x12x12` | 902 / 902 / 900 | 902 / 902 / **896** | Q | 2 |
| `10x13x16` | 1326 / 1320 / 1309 | 1326 / 1320 / **1308** | Q | 3 |
| `11x12x12` | 993 / 991 / 968 | 993 / 991 / **964** | Q | 2 |
| `11x13x16` | 1442 / 1441 / 1437 | 1442 / 1441 / **1431** | Q | 2 |
| `11x14x16` | 1540 / 1540 / 1520 | 1540 / 1540 / **1516** | Q | 2 |
| `12x12x13` | 1167 / 1167 / 1142 | 1167 / 1167 / **1134** | Q | 3 |
| `13x13x16` | 1711 / 1711 / 1689 | 1711 / 1711 / **1680** | Q | 3 |
| `13x14x16` | 1805 / 1805 / 1796 | 1805 / 1805 / **1779** | Q | 3 |

* Same recipe as the first submission (`block recombination (submitted plan ...)`, `tools/recombine.py`); no code
  changed. Every base file of the two new submissions is in the mirror at the commits the table is built from, so
  every base file's sha256 is recorded (`rebuild.csv`).
* None of the eleven files is distributed: each uses at least one component that is a copy of a third party's scheme
  whose terms are not established (AlphaTensor, AlphaEvolve, Smirnov, Dumas-Pernet-Sedoglavic copies), and `11x13x16`
  and `13x13x16` also use the compxed 4x4x6 scheme, which grants no licence. All eleven are rebuild-only (`REBUILD.md`).
* Files that left the table because a lower one replaced them: `5x16x16_m863_Q`, `6x13x14_m716_Q`, `7x16x16_m1143_Q`,
  `10x12x12_m900_Q`, `10x13x16_m1309_Q`, `11x12x12_m968_Q`, `11x13x16_m1437_Q`, `11x14x16_m1520_Q`, `12x12x13_m1142_Q`,
  `13x13x16_m1689_Q`, `13x14x16_m1796_Q` (five of them had been distributed in `schemes/`: `10x12x12_m900_Q`,
  `11x12x12_m968_Q`, `11x14x16_m1520_Q`, `13x13x16_m1689_Q`, `13x14x16_m1796_Q`). Table: 1171 files, 733 distributed,
  438 rebuild-only.
* `compare.csv` keeps the public tables as read at the commits named in `README.md`. The live Perminov table on
  2026-12-29 (ZT / Z / Q) reads `5x16x16` 865 / 865 / 864 (snapshot 865 / 865 / 865) and `13x14x16` 1806 / 1806 / 1796
  (snapshot 1805 / 1805 / 1796); for the other nine formats it equals the snapshot: `6x13x14` 730 / 729 / 716, `7x16x16`
  1158 / 1158 / 1143, `10x12x12` 902 / 902 / 900, `10x13x16` 1326 / 1320 / 1309, `11x12x12` 993 / 991 / 968, `11x13x16`
  1442 / 1441 / 1441, `11x14x16` 1540 / 1540 / 1520, `12x12x13` 1167 / 1167 / 1142, `13x13x16` 1711 / 1711 / 1693. All
  eleven entries are below both the snapshot and the live values.
* `CONTRIBUTORS.md` lists the entries; `table.md` carries the credit line in the recipe column.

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
