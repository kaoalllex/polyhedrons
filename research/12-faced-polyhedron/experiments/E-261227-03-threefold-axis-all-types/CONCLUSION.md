# E-261227-03: conclusion

* **Result (NUMERICAL)**: no solid with 12 pairwise adjacent faces and a threefold axis on 6,451,003 types of planes, nearly all there are. For 13 faces with this axis the walks found none either, but their control failed, so they say nothing.
* **Runs**: 2026-12-27, laptop, 11 core-hours: the scan from 05:55 to 07:55 on four threads (8.0), the walks of amendment 1 in 36 units (3.0), none lost ([logs](results/)).

| Run | Size | Found |
|---|---|---|
| 12 planes, `C3 gggg`, all types | 6,451,003 types; new in the last five minutes: 0.6 % of the random sets, 1 % of the steps | no solid |
| 13 planes, walks | 1,523 walks | none; one missing orbit of pairs 8 times, two 7 times, else three or more |
| control: 11 planes, half-turn | 1,762 walks, 45 core-minutes | **none**, two or three were expected; one missing orbit 74 times |

* **Not complete as registered**: the second pass, two thirds done, still found one new type in about 120 steps; the plan asks for one in 1,000.
* **Measured completeness**: of 2,000 types with three more half-turns across the axis (`D3 gg`, all searched before, no solid) the list holds 1,869, 93 %. It misses such rare types more often than random ones.
* **Controls**: no solid but the tetrahedron has this axis, so the scan has no positive control of its own; the program finds the known solids with a half-turn and with three. The [count](../../../../proofs/rotations.md#order-3-what-the-numbers-allow) for this axis (PROVED-1) fits all best states with 13 faces: 9, 11 and 14 holes, never 10 or 13.
* **Prediction vs outcome**: no solid with 12 faces (95 %), yes; complete within the budget (60 %), no; no solid with 13 (97 %), yes, without weight; a walk with one missing orbit (50 %), yes.
* **What may be claimed**: the first row of the table with its label. **What may NOT be claimed**: a theorem, or anything about 13 faces with this axis.
* **Near-solids with 13 faces**: the eight best have 11 holes and 75 of 78 pairs, like the two exact ones of [E-261223-03](../E-261223-03-thirteen-faces-threefold/CONCLUSION.md). 195 walks from those two (32 core-minutes, beside the plan) never lost the last gap.
* **Verdict**: FOUNDATION for the symmetry classes of 12 faces (NUMERICAL, list nearly complete); 13 faces **underpowered**@2.25 core-hours.
* **Next step**: none by itself ("not complete: numbers only"). With no solid at 7, 9, 10 and 12 faces I would put 13 faces with this axis at the end of the queue; the strategy review decides.
* **Rows updated**: STATUS 3cp, ROADMAP item 19, H-261223-02, experiment-log (2026-12-27).
