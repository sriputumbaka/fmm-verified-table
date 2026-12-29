# Submission 2026-12-29: eighteen schemes by block recombination

Submitted by Srikanth Putumbaka on 2026-12-29. Eighteen rational (one integer) matrix multiplication schemes, each
below the value previously in `table.md` for its format and ring. Every one is a plain recombination of schemes
published by other people; the credit for the component schemes belongs to their authors (table below). No optimality
or priority claim is made.

| format | ring | products | was in `table.md` | components (format:rank) |
|:--|:--|--:|--:|:--|
| `5x13x15` | Q | 667 | 671 | 2x5x4:32, 2x5x5:40, 3x5x2:25, 3x5x3:36, 3x5x4:47, 3x5x5:58 |
| `5x16x16` | Q | 863 | 865 | 2x4x4:26, 2x4x8:51, 3x4x4:38, 3x4x8:72 |
| `6x13x13` | Z | 675 | 682 (Z), 678 (Q) | 3x4x2:20, 3x4x3:29, 3x4x4:38, 3x4x5:47, 3x5x4:47, 3x5x5:58 |
| `7x9x13` | Q | 557 | 560 | 3x3x3:23, 3x3x4:29, 3x3x6:40, 4x3x3:29, 4x3x4:38, 4x3x6:54 |
| `7x9x15` | Q | 631 | 633 | 3x3x4:29, 3x3x5:36, 3x3x6:40, 4x3x3:29, 4x3x4:38, 4x3x5:47, 4x3x6:54 |
| `7x12x16` | Q | 868 | 872 | 3x4x4:38, 3x4x6:54, 4x4x4:48, 4x4x6:72 |
| `7x13x13` | Q | 790 | 794 | 3x4x4:38, 3x4x5:47, 3x5x4:47, 3x5x5:58, 4x4x1:16, 4x4x4:48, 4x4x5:61, 4x5x4:61, 4x5x5:76 |
| `7x13x14` | Q | 842 | 849 | 3x4x4:38, 3x4x6:54, 3x5x4:47, 3x5x6:68, 4x4x2:26, 4x4x4:48, 4x4x6:72, 4x5x4:61, 4x5x6:90 |
| `8x8x13` | Q | 554 | 556 | 4x4x2:26, 4x4x4:48, 4x5x2:32, 4x5x4:61 |
| `8x11x14` | Q | 796 | 798 | 4x3x2:20, 4x3x4:38, 4x4x4:48, 4x4x6:72 |
| `8x12x15` | Q | 902 | 904 | 3x4x8:72, 4x4x3:38, 4x4x4:48 |
| `9x11x13` | Q | 828 | 831 | 6x3x3:40, 6x3x4:54, 7x3x2:35, 7x3x3:49, 7x3x4:63 |
| `9x13x13` | Q | 972 | 977 | 6x3x4:54, 6x3x5:68, 7x3x1:21, 7x3x4:63, 7x3x5:79 |
| `10x11x12` | Q | 842 | 844 | 6x3x2:30, 6x3x3:40, 6x3x5:68, 6x4x3:54, 6x4x5:90 |
| `11x13x13` | Q | 1193 | 1195 | 6x4x3:54, 6x4x5:90, 6x5x3:68, 6x5x5:110, 7x4x2:45, 7x4x3:63, 7x4x5:104, 7x5x3:79, 7x5x5:127 |
| `11x13x14` | Q | 1264 | 1268 | 7x4x2:45, 7x4x3:63, 7x4x5:104, 7x5x3:79, 7x5x5:127 |
| `11x13x16` | Q | 1437 | 1441 | 2x6x8:74, 2x7x8:85, 6x4x3:54, 7x4x2:45, 7x4x3:63 |
| `13x13x16` | Q | 1689 | 1693 | 8x4x2:51, 8x4x3:72, 8x4x4:95, 8x4x5:118, 8x5x4:118, 8x5x5:144 |

## Files

* `plans.json` - one plan per format (the submitter's data, CC BY 4.0): the widths, the block counts per axis, the
  outer scheme over the blocks, the maps of each group of block rows, and the list of inner multiplications. The
  format of a plan is described at the top of `tools/recombine.py`.
* `components.json` - for every inner format the published scheme used: its base file in the mirror layout of
  `REBUILD.md`, how it is parsed, which symmetry brings it to the inner format, the sha256 of the base file where we
  hold it, and the sha256 of the component's canonical form (see below), which `tools/recombine.py` checks after
  reading the base file.

`python3 -I tools/rebuild.py schemes/<file>` rebuilds any of the eighteen files from the base files (`REBUILD.md`).

## Construction (the submitter's description)

Each outer axis is split into groups. A group of size k uses two k-row matrices X and Y with X Y^T = I. On an outer
factor F between groups i and j the transformed block is X_i F Y_j^T; each group can use its own pair of maps.
Applying these substitutions to the outer identity gives an identity for each triple of groups; zero blocks remove
inactive indices. When several outer terms have proportional first factors after cyclic rotation, their common factor
multiplies the concatenated columns of the other terms in a single rectangular inner multiplication, whose output
columns are routed back to the corresponding third factors. The search chose disjoint groups of calls by the reduction
in the sum of their table costs. Each inner multiplication is carried out with the published component scheme of its
format.

## Canonical form

Copies of one scheme published in different places differ by rescaling the three factors of a product by scalars
whose product is 1. To make the result independent of which copy a component is read from, `tools/recombine.py` puts
every component, and the result, in the canonical form in which `v` and `w` are primitive integer vectors whose first
non-zero entry is positive and `u` carries the remaining scalar. The files listed in the table are the canonical forms;
they equal the canonical forms of the files the submitter sent (checked for all eighteen), and differ from those files
only by such per-product rescalings.

## Components, base files and their terms

The submitter built the components from the copies in Perminov's collection (several at commit `acc86862`, before the
commit the table is built from), from the Smirnov 3x3x6 page of the Lille catalogue, from the AlphaEvolve 2x4x5 and the
Dumas-Pernet-Sedoglavic 4x4x4 files of matmulcatalog_schemes, from the 3x4x7 seed of compxed/fmm-4x4x6 and from
Perminov's 3x4x8 and 4x4x8 rational schemes. Where the table already holds the same scheme under a licence that is at
least as clear, the base file recorded below is that copy; every recorded base file was checked to equal the
submitter's component up to the rescaling described above, product by product and in the same order:

* `2x6x8:74` and `2x7x8:85`: Aviv Orly's original files (CC BY 4.0, provenance "no scheme inputs") instead of the
  copies in Perminov's `schemes/known/avivorly/`;
* `3x3x6:40` (Smirnov) and `3x4x7:63` (Dumas-Pernet-Sedoglavic): the copies in matmulcatalog_schemes `schemes/known/`
  instead of the Lille page and the compxed seed;
* `2x4x8:51`, `4x5x5:76`, `4x5x6:90`, `5x5x6:110`, `5x5x7:127`, `4x4x8:95`: the files at the table's commit
  `bb85115c` of Perminov's collection, which equal the copies the submitter read;
* `6x3x2:30`: the direct sum of two copies of the AlphaTensor 2x3x3:15 scheme (Perminov's copy), transposed.

`3x4x8:72` (`schemes/results/Q/3x4x8_m72_Q.json`, MIT) was added to Perminov's collection after commit `bb85115c`;
the submitter read it at commit `28f5876c`. It is not in our mirror, and its bytes were not fetched for this update, so
`components.json` and `rebuild.csv` record no sha256 for that base file; `tools/rebuild.py` downloads it from that
commit and checks the scheme read from it against the recorded canonical form. The three files that use it
(`5x16x16`, `8x12x15`, `13x13x16`) were therefore not rebuilt from the published base file for this update; they are
the canonical forms of the submitted files, which pass the exact check, and the recombination code reproduces them
from the submitter's copy of the component. The other fifteen were rebuilt from the mirror and match.

| component | rank | base file (path in its repository) | source | terms as we read them |
|:--|--:|:--|:--|:--|
| `2x4x4` | 26 | `schemes/results/ZT/2x4x4_m26_ZT.json` | perminov | MIT |
| `2x4x8` | 51 | `schemes/results/ZT/2x4x8_m51_ZT.json` | perminov | MIT |
| `2x5x4` | 32 | `schemes/known/section5/2x4x5-r32-alphaevolve-6216e15.json` | mmc | imported third-party file (AlphaEvolve); terms of the origin not established |
| `2x5x5` | 40 | `schemes/results/ZT/2x5x5_m40_ZT.json` | perminov | MIT |
| `2x6x8` | 74 | `r12/2x6x8-r74.json` | avivorly | CC BY 4.0 |
| `2x7x8` | 85 | `r12/2x7x8-r85.json` | avivorly | CC BY 4.0 |
| `3x3x3` | 23 | `schemes/known/alpha_tensor/3x3x3_m23_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x3x4` | 29 | `schemes/known/alpha_tensor/3x3x4_m29_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x3x5` | 36 | `schemes/known/alpha_tensor/3x3x5_m36_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x3x6` | 40 | `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `3x4x1`, `3x5x1`, `4x4x1`, `7x3x1` | 12, 15, 16, 21 | naive scheme | - | - |
| `3x4x2`, `4x3x2` | 20 | `schemes/known/alpha_tensor/2x3x4_m20_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x3`, `4x3x3` | 29 | `schemes/known/alpha_tensor/3x3x4_m29_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x4`, `4x3x4`, `4x4x3` | 38 | `schemes/known/alpha_tensor/3x4x4_m38_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x5`, `3x5x4`, `4x3x5` | 47 | `schemes/results/ZT/3x4x5_m47_ZT.json` | perminov | MIT |
| `3x4x6`, `4x3x6`, `6x3x4`, `6x4x3` | 54 | `schemes/results/ZT/3x4x6_m54_ZT.json` | perminov | MIT |
| `3x4x8`, `8x4x3` | 72 | `schemes/results/Q/3x4x8_m72_Q.json` (commit `28f5876c`) | perminov | MIT |
| `3x5x2` | 25 | `schemes/known/alpha_tensor/2x3x5_m25_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x5x3` | 36 | `schemes/known/alpha_tensor/3x3x5_m36_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x5x5` | 58 | `schemes/known/alpha_tensor/3x5x5_m58_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x5x6`, `6x3x5`, `6x5x3` | 68 | `schemes/results/ZT/3x5x6_m68_ZT.json` | perminov | MIT |
| `4x4x2` | 26 | `schemes/results/ZT/2x4x4_m26_ZT.json` | perminov | MIT |
| `4x4x4` | 48 | `schemes/known/section4/4x4x4-r48-dumas_pernet_sedoglavic_2025-929db4e.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `4x4x5`, `4x5x4` | 61 | `schemes/results/naive_addition_reduced_ZT/4x4x5_m61_c452_ZT.json` | perminov | MIT |
| `4x4x6` | 72 | `schemes/4x4x6_m72_Q.json` | compxed | no licence granted |
| `4x4x8`, `8x4x4` | 95 | `schemes/results/Q/4x4x8_m95_Q.json` | perminov | MIT |
| `4x5x2` | 32 | `schemes/known/section5/2x4x5-r32-alphaevolve-6216e15.json` | mmc | imported third-party file (AlphaEvolve); terms of the origin not established |
| `4x5x5` | 76 | `schemes/results/naive_addition_reduced_ZT/4x5x5_m76_c528_ZT.json` | perminov | MIT |
| `4x5x6`, `6x4x5` | 90 | `schemes/results/ZT/4x5x6_m90_ZT.json` | perminov | MIT |
| `6x3x2` | 30 | direct sum of two copies of `schemes/known/alpha_tensor/2x3x3_m15_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `6x3x3` | 40 | `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `6x5x5` | 110 | `schemes/results/ZT/5x5x6_m110_ZT.json` | perminov | MIT |
| `7x3x2` | 35 | `schemes/results/ZT/2x3x7_m35_ZT.json` | perminov | MIT |
| `7x3x3` | 49 | `schemes/results/Z/3x3x7_m49_Z.json` | perminov | MIT |
| `7x3x4`, `7x4x3` | 63 | `schemes/known/section7/3x4x7-r63-dumas_pernet_sedoglavic_2025-ac0e1ad.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `7x3x5`, `7x5x3` | 79 | `schemes/results/Z/3x5x7_m79_Z.json` | perminov | MIT |
| `7x4x2` | 45 | `schemes/results/ZT/2x4x7_m45_ZT.json` | perminov | MIT |
| `7x4x5` | 104 | `schemes/results/ZT/4x5x7_m104_ZT.json` | perminov | MIT |
| `7x5x5` | 127 | `schemes/results/ZT/5x5x7_m127_ZT.json` | perminov | MIT |
| `8x4x2` | 51 | `schemes/results/ZT/2x4x8_m51_ZT.json` | perminov | MIT |
| `8x4x5`, `8x5x4` | 118 | `schemes/results/ZT/4x5x8_m118_ZT.json` | perminov | MIT |
| `8x5x5` | 144 | `schemes/results/ZT/5x5x8_m144_ZT.json` | perminov | MIT |

perminov = Andrew Perminov, FastMatrixMultiplication; avivorly = Aviv Orly, matmul-explicit-schemes; mmc =
matmulcatalog_schemes (Benoit Chatain Lacelle and contributors); compxed = Bartosz Paprzycki, fmm-4x4x6. Repository
URLs and commits are in `README.md` and `THIRD-PARTY-NOTICES.md`.

## Distribution

Only `13x13x16_m1689_Q.json.gz` is built solely from files whose publisher states terms that permit redistribution
(MIT); it is in `schemes/`. The other seventeen use at least one copy of a third party's scheme whose terms are not
established, or the compxed 4x4x6 scheme (no licence granted), and are listed in `REBUILD.md` with their recipe and
sha256.
