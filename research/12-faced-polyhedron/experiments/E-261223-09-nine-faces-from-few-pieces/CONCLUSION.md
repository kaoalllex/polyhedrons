# E-261223-09: conclusion

* **Result**: none of the 975 systems of five tetrahedra on nine planes has given a solid with nine pairwise adjacent faces. 561 systems are empty (complete), 414 were open after 45 s each.

| Faces | Pieces | Systems | Complete, empty | With solutions | Open |
|---|---|---|---|---|---|
| 7 | three with four or five planes | 19 | 18 | 1 (the Szilassi polyhedron) | 0 |
| 8 | four tetrahedra | 55 | 54 | 1 (0123 1247 1357 2367, both known maps, 12 solutions) | 0 |
| 9 | five tetrahedra | 975 | 561 | 0 | 414 |

* **Runs**: 2026-12-23, 15:57 to 16:46, laptop, 8 processes, 6.5 core-hours in the manifests, commit 594f6de7 ([records](results)). 28 short units ran twice, with the same answers.
* **Controls**: as predicted, one system with seven and one with eight faces; planes for all solutions pass both exact checks.
* **Prediction vs outcome**: P1 yes. P2 no: 561 complete systems, not 700. P3 no solution.
* **What may be claimed**: the 561 systems are UNSAT-SOLVER, planning only. **Not**: anything about the 414 open ones, about more pieces or about nine faces in general.
* **Verdict**: LOW-YIELD at 6.5 core-hours. No second stage: [E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/README.md) decides all arrangements of nine planes and covers every number of pieces.
* **Found on the way**: with the shape of the tetrahedra given directly to the solver the open systems take about half the time (four of five random ones complete within 62 s); breaking the symmetry of a system did not help. The search with moving pieces (`annealing/`) was not run for nine faces.
* **Rows updated**: STATUS 3ch, ROADMAP, I-261223-14, H-261123-01, experiment-log (2026-12-23).
