# E-261223-04: can a thin bundle near a tetrahedron have an odd number of planes?

Pre-registration, written before the runs below. Seen before it (exploratory, one core): (2, 2, 2, 2) whole class, 12 solutions in 17 s; (3, 2, 2, 2) with only the bundle of three free, none in 8 s, with one neighbour free too, none in 35 and 39 s; whole class still open after less than 2 min.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2, J 2, explore.
* **Question**: is there a solid with nine pairwise adjacent faces (SPEC S1, genus free) whose planes lie in thin bundles of 3, 2, 2 and 2 planes near the faces of a tetrahedron?
* **Hypotheses moved**: H-261223-03 (an odd solid near a tetrahedron), H-261123-01 (nine faces).
* **H1 / H0**: such a solid exists / it does not.
* **Why this class**: all known solids with an even number of faces from the rule lie in such classes, and with an odd bundle the rule misses one pair only. (3, 2, 2, 2) is the only class with nine faces and no bundle of one plane; by a projective map every solid fits (n - 3, 1, 1, 1), so sizes with 1 say less
  ([review](../E-261223-03-thirteen-faces-threefold/reviewer/report.md), B3).
* **Method**: `odd.py`. For thin generic bundles a determinant of four planes keeps its sign if a plane that is alone in its bundle is replaced by another one of the bundle (B1 of the same review). So 46 signs are unknown instead of 210. All cells are free.
* **Runs**, one core each: (a) (2, 2, 2, 2), all solutions; (b) (3, 2, 2, 2), at most 40 min; (c) (3, 2, 2, 1), eight faces, at most 10 min: does a bundle of three occur with an even n?
* **Controls**: positive: (a) gives solutions, and one of them becomes planes that pass both exact checks. Negative: (3, 2, 2, 2) with the lines of the rule must fail (it has 35 of 36 pairs, EXACT).
* **Outcomes**: *solution in (b)*: signs only, no solid yet; find planes, both exact checks, skill `candidate-check`, tell the owner at once. *Complete without a solution*: UNSAT-SOLVER for this class only, planning; it says nothing about other solids with nine faces.
  *Open*: no information.
* **Follow-up tree**: (b) none and (c) none: look for a proof that thin bundles are even, by hand, from the smallest case. (b) none and (c) some: the obstacle is n, not the bundle; next (3, 3, 2, 1). (b) some: grow it by two planes to 11 and 13 faces.
* **Predictions**: P1 (b) complete within 40 min (0.8). P2 a solution in (b) (0.1). P3 a solution in (c) (0.3).
* **Power**: complete for the class if the solver finishes. **Proofs**: none. **Scenario move**: none for S0. **Stop rule**: runs done or the time limits.
* **STATUS / ROADMAP**: a short STATUS section, this row.

## Amendments
