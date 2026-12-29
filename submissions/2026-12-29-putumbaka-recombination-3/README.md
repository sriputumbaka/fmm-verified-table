# Submission 2026-12-29 (third): seven schemes by block recombination

Submitted by Srikanth Putumbaka on 2026-12-29, after the first and second submissions of the same day. Seven matrix
multiplication schemes (six rational, one integer), each below the value previously in `table.md` for its format and
ring; three of them replace entries of the earlier submissions of the same day (`13x13x16` 1689, `7x16x16` 1142,
`5x16x16` 862). Every one is a plain recombination of schemes published by other people; the credit for the component
schemes belongs to their authors (table below). No optimality or priority claim is made.

| format | ring | products | was in `table.md` | components (format:rank) |
|:--|:--|--:|--:|:--|
| `5x16x16` | Z | 858 | 865 (Z), 862 (Q, second submission) | 2x4x2:14, 2x4x4:26, 3x4x2:20, 3x4x4:38 |
| `6x13x14` | Q | 713 | 716 | 3x3x2:15, 3x3x6:40, 3x4x2:20, 3x4x6:54 |
| `7x16x16` | Q | 1134 | 1142 (second submission; 1143 before it) | 3x4x2:20, 3x4x4:38, 4x4x2:26, 4x4x4:48 |
| `10x13x16` | Q | 1308 | 1309 | 5x4x2:32, 5x4x3:47, 5x4x4:61 |
| `12x12x13` | Q | 1134 | 1142 | 6x3x2:30, 6x3x3:40, 6x3x4:54 |
| `13x13x16` | Q | 1680 | 1689 (first submission) | 6x4x2:39, 6x4x3:54, 6x4x4:72, 7x4x2:45, 7x4x3:63, 7x4x4:85 |
| `13x14x16` | Q | 1779 | 1796 | 7x4x2:45, 7x4x3:63, 7x4x4:85 |

## Files

* `plans.json` - one plan per format (the submitter's data, CC BY 4.0): the widths, the block counts per axis, the
  outer scheme over the blocks, the maps of each group of block rows, and the list of inner multiplications. The
  format of a plan is described at the top of `tools/recombine.py`.
* `components.json` - for every inner format the published scheme used: its base file in the mirror layout of
  `REBUILD.md`, how it is parsed, which symmetry brings it to the inner format, the sha256 of the base file where we
  hold it, and the sha256 of the component's canonical form (see below), which `tools/recombine.py` checks after
  reading the base file.

`python3 -I tools/rebuild.py schemes/<file>` rebuilds any of the seven files from the base files (`REBUILD.md`). All
seven were rebuilt from the local mirror for this update and their sha256 match the table.

## Construction (the submitter's description)

The outer schemes align the first factors of three rectangular formulas (2x4x7, 2x4x8 and 2x4x5 from Perminov's
collection) by invertible changes of basis: the 2x4x7 and 2x4x8 formulas are paired with copies of themselves, and the
2x4x8 and 2x4x5 formulas share first factors across different widths. Proportional first factors are grouped across
both blocks, and the active smaller input groups are determined from the other two factors. For example, the
`13x14x16` plan uses an eight-column block followed by a five-column block; its 27 inner multiplications are eighteen
3x4x7, six 4x4x7 and three 2x4x7 products, 18 x 63 + 6 x 85 + 3 x 45 = 1779. Each outer axis is split into groups. A
group of size k uses two k-row matrices X and Y with X Y^T = I. On an outer factor F between groups i and j the
transformed block is X_i F Y_j^T; each group can use its own pair of maps. Applying these substitutions to the outer
identity gives an identity for each triple of groups; zero blocks remove inactive indices. When several outer terms
have proportional first factors after cyclic rotation, their common factor multiplies the concatenated columns of the
other terms in a single rectangular inner multiplication, whose output columns are routed back to the corresponding
third factors. The search chose disjoint groups of calls by the reduction in the sum of their table costs. Each inner
multiplication is carried out with the published component scheme of its format.

## Canonical form

As for the first submission: `tools/recombine.py` puts every component, and the result, in the canonical form in which
`v` and `w` are primitive integer vectors whose first non-zero entry is positive and `u` carries the remaining scalar.
The files listed in the table are the canonical forms; they equal the canonical forms of the files the submitter sent
(checked for all seven), and differ from those files only by such per-product rescalings. The `5x16x16` scheme is
integer in both forms.

## Components, base files and their terms

Fifteen of the twenty-one components are the ones recorded in the first two submissions (same base files, same
symmetries, same canonical sha256). For the six others the base file was chosen among the copies in the mirror whose
canonical form equals the submitter's component, preferring copies whose publisher states a licence: `3x3x2:15`,
`5x4x3:47`, `5x4x4:61` and `6x4x2:39` are Perminov's own results (MIT); `2x4x2:14` is Perminov's copy of the
AlphaTensor 2x2x4 scheme; `5x4x2:32` is the AlphaEvolve 2x4x5 scheme as held by matmulcatalog_schemes. Every base file
is in the mirror at the commits named in `README.md`, so every base file's sha256 is recorded. Every recorded base
file was checked to equal the submitter's component up to the rescaling described above.

| component | rank | base file (path in its repository) | source | terms as we read them |
|:--|--:|:--|:--|:--|
| `2x4x2` | 14 | `schemes/known/alpha_tensor/2x2x4_m14_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `2x4x4`, `4x4x2` | 26 | `schemes/results/ZT/2x4x4_m26_ZT.json` | perminov | MIT |
| `3x3x2` | 15 | `schemes/results/addition_reduced_ZT/2x3x3_m15_cr46_cn58_ZT_reduced.json` | perminov | MIT |
| `3x3x6`, `6x3x3` | 40 | `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `3x4x2` | 20 | `schemes/known/alpha_tensor/2x3x4_m20_ZT.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x4` | 38 | `schemes/known/alpha_tensor/3x4x4_m38_Z.json` | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `3x4x6`, `6x3x4`, `6x4x3` | 54 | `schemes/results/ZT/3x4x6_m54_ZT.json` | perminov | MIT |
| `4x4x4` | 48 | `schemes/known/section4/4x4x4-r48-dumas_pernet_sedoglavic_2025-929db4e.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `5x4x2` | 32 | `schemes/known/section5/2x4x5-r32-alphaevolve-6216e15.json` | mmc | imported third-party file (AlphaEvolve); terms of the origin not established |
| `5x4x3` | 47 | `schemes/results/ZT/3x4x5_m47_ZT.json` | perminov | MIT |
| `5x4x4` | 61 | `schemes/results/naive_addition_reduced_ZT/4x4x5_m61_c452_ZT.json` | perminov | MIT |
| `6x3x2` | 30 | direct sum of two copies of `schemes/known/alpha_tensor/2x3x3_m15_ZT.json`, transposed | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `6x4x2` | 39 | `schemes/results/ZT/2x4x6_m39_ZT.json` | perminov | MIT |
| `6x4x4` | 72 | `schemes/4x4x6_m72_Q.json` | compxed | no licence granted |
| `7x4x2` | 45 | `schemes/results/ZT/2x4x7_m45_ZT.json` | perminov | MIT |
| `7x4x3` | 63 | `schemes/known/section7/3x4x7-r63-dumas_pernet_sedoglavic_2025-ac0e1ad.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `7x4x4` | 85 | `schemes/results/serendipitous_base/4x4x7_m85_61d1ab67cfe9209f6ca1112f180f804f110fc3d7_ZT.json` | perminov | MIT |

Every one of the seven files uses at least one component whose terms are not established (or, for `13x13x16`, the
compxed scheme, which grants no licence), so none of them is distributed in `schemes/`; they are rebuild-only
(`REBUILD.md`, `rebuild.csv`).
