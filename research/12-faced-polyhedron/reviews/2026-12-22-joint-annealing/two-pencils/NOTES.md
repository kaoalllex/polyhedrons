# Solids near two pencils of planes: what is seen, and a candidate rule (2026-12-22)

Labels: `SPEC.md` §5. "Seen" is a floating reading of single objects by session scripts. "Candidate rule" is a CONJECTURE with open gaps.

## Normal form

Half-turn about z. Pencil x: planes near the line {x = 0, z = -1}. Pencil y: planes near {y = 0, z = 1}. In the limit the section z = 0 is a
grid of lines x = X_i and y = Y_j, and the solid fills some of its cells, the *middle pattern*. Near the axis of a pencil the solid is a
*corner*: the planes of that pencil are lines that move along the axis, and the planes of the other pencil are fixed cuts across it.
Files `*-faces-normal-form.txt`: planes and cells in this frame. `mid2.py` prints the middle pattern, `layers.py` the corner between the cuts,
`pieces.py` where every pair meets. **All three read the limit picture and are valid only when no two lines of one pencil cross inside the section z = 0.**

## Seen

| Faces | Split | Limit picture valid | Middle pattern | Mixed pairs meeting at z = 0 | Pairs of one pencil in one layer |
|---|---|---|---|---|---|
| 8 | 4+4 | yes | `###/#.#/###` | 8 of 16 | all 6 in the central layer |
| 11 | 7+4 | yes | `###/#../#.#/..#/###` | 12 of 24 (without the horizontal plane) | not counted |
| 12 (D2) | 6+6 | yes | `##..#/##.../...../...##/#..##` | 16 of 36 | at most 9 of 15 |
| 16 (D2) | 8+8 | **no**: 12 pairs of lines of one pencil cross inside the section | - | 52 of 64 | not readable this way |

* The 16-face solid was found with the search box at distance 0.3 from the limit. So the box helps the search, but this solid is not known to
  reach the limit, and its structure is still to be described.
* Flips lead from it to 112 solids with 112 different face maps. None can be made thicker than 3.8e-5 of the diameter, because three of the four
  plane orbits nearly coincide (`../logs/families_shape_merge.log`). A thicker 16-face solid needs another family.
* Every two of its four plane orbits carry an 8-face solid; no three carry a 12-face solid (UNSAT-SOLVER, D2 only).

## Candidate rule for n = 4K faces, K even (CONJECTURE, read off the 8-face solid only)

Pattern: cell (i, j) is solid when i or j is odd, 1 <= i, j <= 2K - 1. Every plane of one pencil then gets one comb-shaped region in the corner
of the other pencil that touches all 2K planes of that pencil: all mixed pairs are adjacent, and the face stays one disk. All pairs inside a pencil
must come from one *turn* in the central layer, as in the 8-face solid.

Gap 1: a turn with all pairs must exist for 2K planes near one point; known for K = 2 only.
Gap 2: the full section must contain the tips of the inner fingers on both sides of the centre. If all planes of the pencil pass through one
point, the heights of the tips change sign across the centre, so for K >= 3 the plain pattern fails on one side and needs a change.

## Next tests, cheapest first

0. **15 faces by merging.** Replace two swapped faces of a 16-face solid by one plane across the half-turn axis. 2688 start states are ready
   (`../README.md`). The same step from 12 to 11 faces gave 2 hits in 2.6e9 steps, about 10 times more per step than random starts (2 hits only).
1. Describe the 16-face solid itself: exact sections, pieces of every face, the thin slits. Compare the 112 maps of its family.
2. Search the turn alone: 2K planes near one point, K = 3, 4, 5, 6, fixed fingers far away. This is a problem with 6 to 12 planes.
3. The walk near the limit with corrected moves for 15 = 8 + 7 faces (`BASES=yyyyxxxX`) and 20 faces.

Tried without success (counts in `../logs/two_pencils.log`; UNSAT-SOLVER or sampling, planning only): planes of the cyclic arrangement (7, 8, 9,
11, 12 faces); two families exactly parallel to two axes (7 to 16 faces); random corners joined on the middle pattern (11 and 12 faces).
