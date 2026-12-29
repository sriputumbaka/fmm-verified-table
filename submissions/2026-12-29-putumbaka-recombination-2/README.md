# Submission 2026-12-29 (second): four schemes by block recombination

Submitted by Srikanth Putumbaka on 2026-12-29, after the eighteen schemes of `submissions/2026-12-29-putumbaka-recombination/`.
Six files were submitted in this batch; two of them (`7x16x16` 1142 over Q and `5x16x16` 862 over Z) were superseded
in the same update by lower files of the third submission (`submissions/2026-12-29-putumbaka-recombination-3/`) and are
not kept here. The four listed below are rational matrix multiplication schemes, each below the value previously in
`table.md` for its format and ring. Every one is a plain recombination of schemes published by other people; the credit
for the component schemes belongs to their authors (table below). No optimality or priority claim is made.

| format | ring | products | was in `table.md` | components (format:rank) |
|:--|:--|--:|--:|:--|
| `10x12x12` | Q | 896 | 900 | 6x3x1:18, 6x3x2:30, 6x3x3:40 |
| `11x12x12` | Q | 964 | 968 | 6x3x2:30, 6x3x3:40, 6x3x4:54 |
| `11x13x16` | Q | 1431 | 1437 | 6x4x3:54, 6x4x4:72, 7x4x2:45, 7x4x3:63 |
| `11x14x16` | Q | 1516 | 1520 | 7x4x2:45, 7x4x3:63, 7x4x4:85 |

## Files

* `plans.json` - one plan per format (the submitter's data, CC BY 4.0): the widths, the block counts per axis, the
  outer scheme over the blocks, the maps of each group of block rows, and the list of inner multiplications. The
  format of a plan is described at the top of `tools/recombine.py`.
* `components.json` - for every inner format the published scheme used: its base file in the mirror layout of
  `REBUILD.md`, how it is parsed, which symmetry brings it to the inner format, the sha256 of the base file where we
  hold it, and the sha256 of the component's canonical form (see below), which `tools/recombine.py` checks after
  reading the base file.

`python3 -I tools/rebuild.py schemes/<file>` rebuilds any of the four files from the base files (`REBUILD.md`). All four
were rebuilt from the local mirror for this update and their sha256 match the table.

## Construction (the submitter's description)

The outer schemes come from invertible changes of basis on a 2x4x4 formula and from restricting its last dimension to
obtain 2x4x3 formulas; both widths share a set of 24 first-factor directions up to scaling. Blocks are concatenated
along the third axis, terms with proportional first factors are grouped across blocks, and inactive groups are removed
using the joint support of the selected blocks. Each outer axis is split into groups. A group of size k uses two k-row
matrices X and Y with X Y^T = I. On an outer factor F between groups i and j the transformed block is X_i F Y_j^T;
each group can use its own pair of maps. Applying these substitutions to the outer identity gives an identity for each
triple of groups; zero blocks remove inactive indices. When several outer terms have proportional first factors after
cyclic rotation, their common factor multiplies the concatenated columns of the other terms in a single rectangular
inner multiplication, whose output columns are routed back to the corresponding third factors. The search chose
disjoint groups of calls by the reduction in the sum of their table costs. Each inner multiplication is carried out
with the published component scheme of its format.

## Canonical form

As for the first submission: `tools/recombine.py` puts every component, and the result, in the canonical form in which
`v` and `w` are primitive integer vectors whose first non-zero entry is positive and `u` carries the remaining scalar.
The files listed in the table are the canonical forms; they equal the canonical forms of the files the submitter sent
(checked for all six submitted files), and differ from those files only by such per-product rescalings.

## Components, base files and their terms

Seven of the nine components are the ones recorded in the first submission (same base files, same symmetries, same
canonical sha256). The two others: `7x4x4:85` is one of Perminov's own results (MIT) and `6x4x4:72` is the
compxed/fmm-4x4x6 scheme (the same base file as the first submission's `4x4x6:72`, rotated). Every base file is in
the mirror at the commits named in `README.md`, so every base file's sha256 is recorded. Every recorded base file was
checked to equal the submitter's component up to the rescaling described above.

| component | rank | base file (path in its repository) | source | terms as we read them |
|:--|--:|:--|:--|:--|
| `3x4x6`, `6x3x4`, `6x4x3` | 54 | `schemes/results/ZT/3x4x6_m54_ZT.json` | perminov | MIT |
| `6x3x1` | 18 | naive scheme | - | - |
| `6x3x2` | 30 | direct sum of two copies of `schemes/known/alpha_tensor/2x3x3_m15_ZT.json`, transposed | perminov | third-party copy (AlphaTensor); terms of the origin not established |
| `6x3x3` | 40 | `schemes/known/section6/3x3x6-r40-smirnov13-d246191.json` | mmc | imported third-party file (Smirnov); terms of the origin not established |
| `6x4x4` | 72 | `schemes/4x4x6_m72_Q.json` | compxed | no licence granted |
| `7x4x2` | 45 | `schemes/results/ZT/2x4x7_m45_ZT.json` | perminov | MIT |
| `7x4x3` | 63 | `schemes/known/section7/3x4x7-r63-dumas_pernet_sedoglavic_2025-ac0e1ad.json` | mmc | imported third-party file (Dumas-Pernet-Sedoglavic); terms of the origin not established |
| `7x4x4` | 85 | `schemes/results/serendipitous_base/4x4x7_m85_61d1ab67cfe9209f6ca1112f180f804f110fc3d7_ZT.json` | perminov | MIT |

Every one of the four files uses at least one component whose terms are not established (or, for `11x13x16`, the
compxed scheme, which grants no licence), so none of them is distributed in `schemes/`; they are rebuild-only
(`REBUILD.md`, `rebuild.csv`).
