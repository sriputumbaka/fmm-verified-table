# Submission 2026-12-29 (fourth): three schemes by block recombination

Submitted by Srikanth Putumbaka on 2026-12-29, after the first three submissions of the same day. Three rational matrix
multiplication schemes, each below the value previously in `table.md` for its format and ring. Every one is a plain
recombination of schemes published by other people; the credit for the component schemes belongs to their authors
(table below). No optimality or priority claim is made.

| format | ring | products | was in `table.md` | components (format:rank) |
|:--|:--|--:|--:|:--|
| `5x11x12` | Q | 453 | 454 | 2x6x5:47, 2x6x6:56, 3x6x3:40, 3x6x4:54 |
| `6x11x11` | Q | 488 | 490 | 5x3x5:58, 5x3x6:68, 6x3x3:40, 6x3x4:54 |
| `7x13x15` | Q | 898 | 899 | 3x4x4:38, 3x4x7:63, 3x5x4:47, 3x5x7:79, 4x4x4:48, 4x4x6:72, 4x5x4:61, 4x5x7:104 |

## Files

* `plans.json` - one plan per format (the submitter's data, CC BY 4.0): the widths, the block counts per axis, the
  outer scheme over the blocks, the maps of each group of block rows, and the list of inner multiplications. The
  format of a plan is described at the top of `tools/recombine.py` (these plans use `packets`, as the first three
  submissions do).
* `components.json` - for every inner format the published scheme used: its base file in the mirror layout of
  `REBUILD.md`, how it is parsed, which symmetry brings it to the inner format, the sha256 of the base file where we
  hold it, and the sha256 of the component's canonical form (see below), which `tools/recombine.py` checks after
  reading the base file.

`python3 -I tools/rebuild.py schemes/<file>` rebuilds any of the three files from the base files (`REBUILD.md`). All
three were rebuilt from the local mirror for this update and their sha256 match the table.

## Construction (the submitter's description)

The outer schemes are rectangular formulas with a long third dimension: the `5x11x12` and `6x11x11` plans start from
the same 39-term 2x2x11 identity of Perminov's collection, with ten distinct first-factor directions, and the `7x13x15`
plan from a 75-term 2x3x15 identity with sixteen directions. For each distinct first-factor direction the search takes
the union of the active groups on each input axis and prices the whole set of terms in that direction as one smaller
multiplication; the plans have one group along the third axis, so the width of each inner multiplication equals the
number of outer terms in its direction. For `5x11x12` the six 3x3x6 calls cost 240 products, two 2x6x6 calls 112, one
2x5x6 call 47 and one 3x4x6 call 54, together 453. Each outer axis is split into groups; a group of size k uses two
k-row matrices X and Y with X Y^T = I, and on an outer factor F between groups i and j the transformed block is
X_i F Y_j^T. Applying these substitutions to the outer identity gives an identity for each triple of groups; zero
blocks remove inactive indices. When several outer terms have proportional first factors after cyclic rotation, their
common factor multiplies the concatenated columns of the other terms in a single rectangular inner multiplication,
whose output columns are routed back to the corresponding third factors. The search chose disjoint groups of calls by
the reduction in the sum of their table costs. Each inner multiplication is carried out with the published component
scheme of its format; the result is permuted to ascending dimensions.

## Canonical form

As for the earlier submissions: `tools/recombine.py` puts every component, and the result, in the canonical form in
which `v` and `w` are primitive integer vectors whose first non-zero entry is positive and `u` carries the remaining
scalar. The files listed in the table are the canonical forms; they equal the canonical forms of the files the
submitter sent (checked for all three), and differ from those files only by such per-product rescalings.

## Components, base files and their terms

Seven of the sixteen components are the ones recorded in the earlier submissions (same base files, same symmetries,
same canonical sha256). For the nine others the base file was chosen among the copies in the mirror whose canonical
form equals the submitter's component, preferring copies whose publisher states a licence. Every base file is in the
mirror at the commits named in `README.md`, so every base file's sha256 is recorded. Every recorded base file was
checked to equal the submitter's component up to the rescaling described above.

| component | rank | base file (path in its repository) | source | terms as we read them |
|:--|--:|:--|:--|:--|
| `2x6x5` | 47 | `schemes/results/serendipitous_base/2x5x6_m47_5ec0a82ac73bd3bfcc87c60784674ec9d83c136c_Z.json` | perminov | MIT |
| `2x6x6` | 56 | `schemes/results/ZT/2x6x6_m56_ZT.json` | perminov | MIT |
| `3x4x4` | 38 | `schemes/known/alpha_tensor/3x4x4_m38_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x7` | 63 | `schemes/known/section7/3x4x7-r63-dumas_pernet_sedoglavic_2025-ac0e1ad.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `3x5x4` | 47 | `schemes/results/ZT/3x4x5_m47_ZT.json` | perminov | MIT |
| `3x5x7` | 79 | `schemes/results/Z/3x5x7_m79_Z.json` | perminov | MIT |
| `3x6x3`, `6x3x3` | 40 | `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `3x6x4`, `6x3x4` | 54 | `schemes/results/ZT/3x4x6_m54_ZT.json` | perminov | MIT |
| `4x4x4` | 48 | `schemes/known/section4/4x4x4-r48-dumas_pernet_sedoglavic_2025-929db4e.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `4x4x6` | 72 | `schemes/4x4x6_m72_Q.json` | compxed | no licence granted |
| `4x5x4` | 61 | `schemes/results/naive_addition_reduced_ZT/4x4x5_m61_c452_ZT.json` | perminov | MIT |
| `4x5x7` | 104 | `schemes/results/ZT/4x5x7_m104_ZT.json` | perminov | MIT |
| `5x3x5` | 58 | `schemes/known/alpha_tensor/3x5x5_m58_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `5x3x6` | 68 | `schemes/results/ZT/3x5x6_m68_ZT.json` | perminov | MIT |

Every one of the three files uses at least one component whose terms are not established (or, for `7x13x15`, the
compxed scheme, which grants no licence), so none of them is distributed in `schemes/`; they are rebuild-only
(`REBUILD.md`, `rebuild.csv`).
