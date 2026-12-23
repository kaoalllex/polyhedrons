# E-261223-09: nine faces as a union of a few convex pieces

Pre-registration. Seen before it (exploratory): eight faces from four tetrahedra, all 55 systems complete in 2.4 core-min, exactly one has solutions (12, all of them solids, the known maps); seven faces from three pieces with four or five planes, 19 systems, exactly one has solutions; nine faces from five tetrahedra: 16 random systems of 975 with 45 s each, 12 complete without a solution, 4 open; ten faces with the known system of six tetrahedra: open after 60 s.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2, J 2, explore.
* **Question**: is there a solid with nine pairwise adjacent faces (SPEC S1, genus free) that is the union of five tetrahedra cut out by its own face planes? Then the same for other small systems.
* **Hypotheses moved**: H-261123-01 (nine faces).
* **H1 / H0**: one of the systems has a solid / none has.
* **Why this class**: every solid is a union of convex pieces of its own half-spaces, because every face plane has the solid on one side. The least number of pieces is 3, 4, 6 to 8, 9 to 11 and 10 to 12 for the known solids with 7, 8, 10, 11 and 12 faces, with four or five planes for nearly every piece. So nine faces should need about five or six pieces.
* **Method**: a system says which planes cut out each piece. All systems up to names are listed; for each one a formula asks for all positions of the planes and of infinity. Nothing else is assumed: no symmetry, no thin bundles, no special corner.
* **Units**, one core each, next free unit to the next free process:

| Stage | Units | Limit |
|---|---|---|
| 1, by day in a session, 8 cores | controls: 19 systems with seven faces, 55 with eight; then the 975 systems of five tetrahedra with nine planes | 5 min; 45 s |
| 2, owner night, 8 cores | the systems that stay open, longer; then the 960 or so systems of four pieces with four or five planes | set after stage 1 |
| 3, by day, 8 cores, at most 30 min | random search over planes and pieces (`annealing/`) for nine faces, 5 % of the time for eight faces as a live control | - |

* **Controls**: positive: seven faces 1 system with solutions, eight faces 1 system with 12 solutions, planes for all of them pass both exact checks. Negative: all other systems with seven and eight faces are empty.
* **Gate for stage 2**: controls pass and at least half of the 975 systems are complete in stage 1.
* **Outcomes**: *solution with nine faces*: all processes stop; planes, both exact checks, then `candidate-check`, tell the owner at once. *Signs without planes*: keep them, more fits, no claim. *Complete without a solution*: UNSAT-SOLVER for this system only. *Open*: no information.
* **Follow-up tree**: a solid: its family, publish at the owner's word. All 975 complete, none: nine faces are not a union of five tetrahedra (planning only); then six tetrahedra or five pieces with one of five planes, at the price seen here. Many open: split them by signs.
* **Predictions**: P1 controls pass (0.97). P2 at least 700 of the 975 systems are complete in stage 1 (0.6). P3 a solution with nine faces in stage 1 or 2 (0.1).
* **Power**: a system is searched completely if the solver finishes. Solids that need more or larger pieces are not covered. **Proofs**: none. **Scenario move**: none for S0.
* **Budget**: stage 1 at most 50 min wall on 8 cores, expected 35 min; the owner allowed 8 cores by day at 15:05. **Stop rule**: a solution with nine faces, or all units done.

## Amendments
