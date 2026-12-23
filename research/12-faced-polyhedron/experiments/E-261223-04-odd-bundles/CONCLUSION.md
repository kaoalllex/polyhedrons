# E-261223-04: conclusion

* **Result**: no solid with nine pairwise adjacent faces has its planes in thin generic bundles of 3, 2, 2 and 2 near the faces of a tetrahedron (UNSAT-SOLVER, no proof was asked for; planning only).
* **Runs**: 2026-12-23, one session, at most two cores, 0.63 core-hours, commit 344e76a1; solver `anygroup.cpp` with `bundles.patch`. There is no manifest, the lines of the solver are in [results](results):

| Class | Faces | Free signs | Solutions | Time |
|---|---|---|---|---|
| (2, 2, 2, 2) | 8 | 26 | 12, complete | 17 s |
| (3, 2, 2, 2) | 9 | 46 | none, complete | 2,219 s |
| (3, 2, 2, 1) | 8 | 36 | none, complete | 49 s |

* **Controls**: positive passed: all 12 solutions with eight faces became planes and passed both exact checks ([planes.py](planes.py)); they are two face maps, six solutions each. Negative passed: with the lines of the rule in the other three bundles (3, 2, 2, 2) has no solution.
* **Prediction vs outcome**: P1 yes (complete in 37 of 40 min). P2, P3 no solution, as expected.
* **What may be claimed**: the table, with its label. Both face maps with eight faces that the random search finds ([E-261223-03](../E-261223-03-thirteen-faces-threefold/CONCLUSION.md)) lie near a tetrahedron (EXACT for the 12 solids), and near a tetrahedron with two planes at every face there are no others (UNSAT-SOLVER).
* **What may NOT be claimed**: anything about nine faces outside this class. Bundles of three do occur elsewhere, see below.

## What the solids show (exploratory)

* **Sides** (PROVED-1, elementary). A face is one polygon and its inside is connected, so the solid lies on one side of it all along. So every sheet is an *outer* one (solid towards the inside of the tetrahedron) or an *inner* one. Seen from outside through a general point of a facet the visible sheets alternate, outer first.
  If the inside of the tetrahedron is empty, as many outer as inner sheets are visible at every point, and one more outer sheet if it is solid. With an empty inside a bundle of three has two sheets of one kind, and they must share the visible part of the third one without overlap.
* **One solid, several tetrahedra.** The same solid can be seen near different tetrahedra made of its own planes. Counted without a single wrong sign, "2+1" = two outer and one inner sheet:

| Faces | Solids looked at | Inside empty | Inside solid |
|---|---|---|---|
| 7 | 244 of the random search | (several, in part of the solids) | 2+2, 1+0, 1+0, 1+0 in 237 |
| 8 | both face maps | 1+1, 1+1, 1+1, 1+1 | 2+2, 1+1, 1+0, 1+0 and 3+2, 1+0, 1+0, 1+0 in both |
| 10 | 32 face maps from one walk, all EXACT | 2+2, 1+1, 1+1, 1+1 | 2+2, 2+1, 1+1, 1+0; 2+2, 2+2, 1+0, 1+0; 3+3, 1+1, 1+0, 1+0; 4+3, 1+0, 1+0, 1+0 in all 32 |

  With an empty inside every bundle has as many outer as inner sheets, so it is even. With a solid inside every bundle has equal numbers or one outer sheet more. Bundles of three (2+1) occur there.
* **Next to nine faces**: one sheet more than at 8 or one less than at 10, with a solid inside, leaves four cases: 2+2, 1+1, 1+1, 1+0; 2+2, 2+1, 1+0, 1+0; 3+2, 1+1, 1+0, 1+0; 3+3, 1+0, 1+0, 1+0.

* **Verdict**: class (3, 2, 2, 2) closed for planning. The reason why it is empty is not understood; a proof by hand was not found.
* **Next step**: I-261223-09, the same formula with the sides of all sheets and the inside given, for the four cases above.
* **Rows updated**: STATUS 3cd, ROADMAP, H-261223-03, H-261123-01, I-261223-01, experiment-log (2026-12-23).
