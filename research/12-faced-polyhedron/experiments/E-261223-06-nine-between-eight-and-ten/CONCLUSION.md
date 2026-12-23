# E-261223-06: conclusion

* **Result**: no solid with nine faces. 38 of the 39 units with nine faces are complete without a solution (UNSAT-SOLVER, no proofs, planning only), one is open after 2 h.
* **Runs**: 2026-12-23, 12:35 to 14:35, laptop, 7 processes, 3.46 core-hours in the manifests, commit ca147239. All 48 units ended by themselves ([records](results)).

| Units | Bundles, outer + inner | Outcome | Time |
|---|---|---|---|
| 9A, all 36 corner patterns up to a reflection | 2+2, 1+1, 1+1, 1+0 | none | 19 core-min, the longest 9 min |
| 9B, 2 patterns | 2+2, 2+1, 1+0, 1+0 | none | 4 and 13 min |
| 9C, 1 pattern | 3+2, 1+1, 1+0, 1+0 | **open** | 2 h, the limit |
| control: ten faces | 2+2, 2+1, 1+1, 1+0 | 1 solution, a solid (EXACT, both checks) | 50 min |
| control: eight faces, 8 patterns | 2+2, 1+1, 1+0, 1+0 | 4 solutions, all from the pattern bbb, 4 solids (EXACT) | 2 core-min |

* **Controls**: passed.
* **Prediction vs outcome**: P1 yes, also the ten faces. P2 yes, 9 min. P3 (nine faces) no.
* **What may be claimed**: near a tetrahedron, with thin generic bundles 2+2, 1+1, 1+1, 1+0 and a solid inside, there is no solid with nine pairwise adjacent faces (UNSAT-SOLVER, complete for this class).
* **What may NOT be claimed**: anything about nine faces in general, the other patterns of 9B and 9C, or thick positions.
* **Verdict**: LOW-YIELD@3.5 core-h. No longer run for 9B and 9C: every solid has the pillar form with six roofs and three walls ([I-261223-10](../../ideas/I-261223-10-pillar-form.md)), so these cases are parts of one question that can be asked directly.
* **Next step**: [E-261223-07](../E-261223-07-nine-faces-equal-corners/README.md), the pillar form with the same order at two corners.
* **Rows updated**: STATUS 3cf, ROADMAP, H-261123-01, H-261223-03, I-261223-09, experiment-log (2026-12-23).
