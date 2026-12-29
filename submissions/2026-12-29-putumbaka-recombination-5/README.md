# Submission 2026-12-29 (fifth): eleven schemes by block recombination with a dual-basis extension

Submitted by Srikanth Putumbaka on 2026-12-29, after the first four submissions of the same day. Eleven rational matrix
multiplication schemes, each below the value previously in `table.md` for its format and ring; three of them replace
entries of the first submission of the same day (`5x13x15` 667, `8x8x13` 554, `9x13x13` 972). Every one is a plain
recombination of schemes published by other people; the credit for the component schemes belongs to their authors
(table below). No optimality or priority claim is made.

| format | ring | products | was in `table.md` | components (format:rank) |
|:--|:--|--:|--:|:--|
| `5x9x12` | Q | 372 | 377 | 2x3x3:15, 3x3x3:23, 3x3x6:40 |
| `5x9x14` | Q | 434 | 438 | 2x3x3:15, 2x3x4:20, 2x3x6:30, 3x3x4:29, 3x3x6:40 |
| `5x13x15` | Q | 666 | 667 (first submission; 671 before it) | 2x5x1:10, 2x5x4:32, 2x5x5:40, 3x5x4:47, 3x5x5:58 |
| `5x14x15` | Q | 711 | 712 | 2x5x2:18, 2x5x4:32, 2x5x6:47, 3x5x4:47, 3x5x6:68 |
| `5x15x15` | Q | 759 | 761 | 2x5x3:25, 2x5x4:32, 2x5x7:55, 3x5x4:47, 3x5x7:79 |
| `6x14x14` | Q | 766 | 768 | 3x4x4:38, 3x4x6:54, 3x6x3:40, 3x6x4:54, 3x6x6:80 |
| `7x9x11` | Q | 476 | 478 | 5x3x1:15, 5x3x2:25, 5x3x3:36, 6x3x2:30, 6x3x3:40 |
| `7x10x13` | Q | 611 | 613 | 5x4x2:32, 5x4x3:47, 5x5x2:40, 5x5x3:58 |
| `8x8x13` | Q | 552 | 554 (first submission; 556 before it) | 4x4x2:26, 4x4x4:48, 4x5x2:32 |
| `9x10x13` | Q | 755 | 756 | 6x3x1:18, 6x3x3:40, 6x3x4:54, 7x3x3:49, 7x3x4:63 |
| `9x13x13` | Q | 969 | 972 (first submission; 977 before it) | 6x3x2:30, 6x3x3:40, 6x3x4:54, 6x3x5:68, 7x3x4:63, 7x3x5:79 |

## Files

* `plans.json` - one plan per format (the submitter's data, CC BY 4.0): the widths, the block counts per axis, the
  outer scheme over the blocks, the list of inner multiplications, and `params`, the parameters of the dual-basis
  extension described below. These plans carry `params` instead of the `packets` of the earlier submissions; the
  format of both is described at the top of `tools/recombine.py`, which gained the `params` form for this submission
  (the construction with `packets` is unchanged).
* `components.json` - for every inner format the published scheme used: its base file in the mirror layout of
  `REBUILD.md`, how it is parsed, which symmetry brings it to the inner format, the sha256 of the base file where we
  hold it, and the sha256 of the component's canonical form (see below), which `tools/recombine.py` checks after
  reading the base file. Three components are the naive scheme of a format with a dimension 1 (`2x5x1`, `5x3x1`,
  `6x3x1`); three are direct sums of two copies of one published scheme (`2x3x6`, `3x6x6`, `6x3x2`).

`python3 -I tools/rebuild.py schemes/<file>` rebuilds any of the eleven files from the base files (`REBUILD.md`). All
eleven were rebuilt from the local mirror for this update and their sha256 match the table.

## Construction (the submitter's description)

Each construction starts with an outer formula of format 2x3xk over the blocks: for ten of the plans an alignment of
the AlphaTensor 2x3x3 and 2x3x4 schemes (the `params` entry names, for information, the aligned pieces the submitter
started from), for `7x10x13` Perminov's 2x3x7 scheme of rank 35 (variant 2). Outer terms with proportional first
factors are grouped; each group gets one rectangular inner multiplication whose third dimension is the group size. The
groups of block rows are the consecutive blocks of the outer format (identity maps), so a full block of the first axis
adds two coordinates and a full block of the second axis three.

To extend one axis by extra coordinates, the submitter chose whole groups of calls whose second factors (when the
first axis is extended) or third factors (second axis) form a basis of the matrix space, stacked them as the rows of a
matrix B, and took the rows of the inverse transpose of B as the dual forms. Reshaped as matrices, the dual forms of
one group are all multiples of one vector: that vector supplies the extra row (or column) of the first factor of every
term of the group, scaled like the term's first factor, and the multipliers supply the extra column of each third
factor (or the extra row of each second factor). The dual-basis identity gives the required coefficients for the new
coordinate; only the selected groups pay for it, with an inner multiplication one larger on that axis. Each inner
multiplication is carried out with the published component scheme of its format; the result is permuted to ascending
dimensions. `tools/recombine.py` recomputes the dual forms exactly (`fractions.Fraction`) from the plan and checks the
proportionality the construction relies on.

## Canonical form

As for the earlier submissions: `tools/recombine.py` puts every component, and the result, in the canonical form in
which `v` and `w` are primitive integer vectors whose first non-zero entry is positive and `u` carries the remaining
scalar. The files listed in the table are the canonical forms; they equal the canonical forms of the files the
submitter sent (checked for all eleven), and differ from those files only by such per-product rescalings.

## Components, base files and their terms

Twenty-six of the forty components are the ones recorded in the earlier submissions (same base files, same symmetries,
same canonical sha256). For the fourteen others the base file was chosen among the copies in the mirror whose canonical
form equals the submitter's component, preferring copies whose publisher states a licence (`2x3x3` is Perminov's own
addition-reduced copy, MIT; `5x3x3` is matmulcatalog_schemes' derived copy, CC BY 4.0). Every base file is in the
mirror at the commits named in `README.md`, so every base file's sha256 is recorded. Every recorded base file was
checked to equal the submitter's component up to the rescaling described above.

| component | rank | base file (path in its repository) | source | terms as we read them |
|:--|--:|:--|:--|:--|
| `2x3x3` | 15 | `schemes/results/addition_reduced_ZT/2x3x3_m15_cr46_cn58_ZT_reduced.json` | perminov | MIT |
| `2x3x4` | 20 | `schemes/known/alpha_tensor/2x3x4_m20_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `2x3x6` | 30 | direct sum of two copies of `schemes/results/addition_reduced_ZT/2x3x3_m15_cr46_cn58_ZT_reduced.json` | perminov | MIT |
| `2x5x1`, `5x3x1`, `6x3x1` | 10, 15, 18 | naive scheme | - | - |
| `2x5x2` | 18 | `schemes/known/alpha_tensor/2x2x5_m18_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `2x5x3`, `5x3x2` | 25 | `schemes/known/alpha_tensor/2x3x5_m25_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `2x5x4`, `4x5x2`, `5x4x2` | 32 | `schemes/known/section5/2x4x5-r32-alphaevolve-6216e15.json` | mmc | imported third-party file (AlphaEvolve); terms of the origin not established |
| `2x5x5`, `5x5x2` | 40 | `schemes/results/ZT/2x5x5_m40_ZT.json` | perminov | MIT |
| `2x5x6` | 47 | `schemes/results/serendipitous_base/2x5x6_m47_5ec0a82ac73bd3bfcc87c60784674ec9d83c136c_Z.json` | perminov | MIT |
| `2x5x7` | 55 | `schemes/results/Z/2x5x7_m55_Z.json` | perminov | MIT |
| `3x3x3` | 23 | `schemes/known/alpha_tensor/3x3x3_m23_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x3x4` | 29 | `schemes/known/alpha_tensor/3x3x4_m29_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x3x6`, `3x6x3`, `6x3x3` | 40 | `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `3x6x6` | 80 | direct sum of two copies of `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `3x4x4` | 38 | `schemes/known/alpha_tensor/3x4x4_m38_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x6`, `3x6x4`, `6x3x4` | 54 | `schemes/results/ZT/3x4x6_m54_ZT.json` | perminov | MIT |
| `3x5x4`, `5x4x3` | 47 | `schemes/results/ZT/3x4x5_m47_ZT.json` | perminov | MIT |
| `3x5x5`, `5x5x3` | 58 | `schemes/known/alpha_tensor/3x5x5_m58_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x5x6`, `6x3x5` | 68 | `schemes/results/ZT/3x5x6_m68_ZT.json` | perminov | MIT |
| `3x5x7`, `7x3x5` | 79 | `schemes/results/Z/3x5x7_m79_Z.json` | perminov | MIT |
| `4x4x2` | 26 | `schemes/results/ZT/2x4x4_m26_ZT.json` | perminov | MIT |
| `4x4x4` | 48 | `schemes/known/section4/4x4x4-r48-dumas_pernet_sedoglavic_2025-929db4e.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `5x3x3` | 36 | `schemes/derived/section5/5x3x3-r36-derived-1a08c99.json` | mmc | CC BY 4.0 (the project's own data) |
| `6x3x2` | 30 | direct sum of two copies of `schemes/known/alpha_tensor/2x3x3_m15_ZT.json`, transposed | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `7x3x3` | 49 | `schemes/results/Z/3x3x7_m49_Z.json` | perminov | MIT |
| `7x3x4` | 63 | `schemes/known/section7/3x4x7-r63-dumas_pernet_sedoglavic_2025-ac0e1ad.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |

Every one of the eleven files uses at least one component whose terms are not established, so none of them is
distributed in `schemes/`; they are rebuild-only (`REBUILD.md`, `rebuild.csv`).
