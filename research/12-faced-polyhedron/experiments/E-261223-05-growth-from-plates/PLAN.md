# E-261223-05: growth from 11 to 13 faces, starting at solids with thin plates

Pre-registration, written before the run. Seen before it (exploratory): with eight faces every plane can become three (8 of 8, 3 to 18 s each); with 11 faces ten formulas from the seeds below stayed open after 45 to 50 s.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2, J 2, explore.
* **Question**: does one of the four stored solids with 11 pairwise adjacent faces and a thin plate become a solid with 13 when one plane of the plate is replaced by three nearly equal planes?
* **Hypotheses moved**: H-261223-02 (13 faces). Only a verified solid moves it up; a complete negative answer lowers nothing but this way of growing.
* **H1 / H0**: such a growth exists for one of the ten cases / it does not.
* **Why here**: the rule for even n grows only inside bundles. All earlier trials (11 planes of the registered solid, millions of line pairs) started from solids without a plate.
* **Method**: `grow.py`. Kept: the signs of all determinants with at most one new sheet, and the state of all cells that are not thin. Free: 173 signs for the two lines and the order of the sheets, and the thin cells. New: only positions that the old arrangement has.
* **Units** ([units.json](units.json)): three controls (8 to 10 faces, 120 s each), then ten cases with 11 to 13 faces: every plane of every plate, at most 20 min each, one core per case.
* **Controls**: positive: at least two of the three controls give a solid with 10 faces that passes both exact checks. Negative: the exact checks reject solutions without planes; the registered solid was complete without a solution for all 11 planes (E-261223-01, another program).
* **Outcomes**: *solution*: planes, both exact checks, then stop everything, `candidate-check`, tell the owner at once. *Signs without planes*: keep them, more fits, no claim. *Complete without a solution*: UNSAT-SOLVER for this seed, this plane and kept thick cells. *Open*: no information.
* **Follow-up tree**: a solid: grow it again to 15 faces and look at the pattern for a rule. All ten complete, none: the other 34 planes, then other positions of the same face maps, one owner night. Mostly open: one owner night with a longer limit for the best cases.
* **Predictions**: P1 controls pass (0.95). P2 at least five of the ten cases complete within 20 min (0.5). P3 a solid with 13 faces (0.12).
* **Power**: complete for a case only if the solver finishes. **Proofs**: none. **Budget**: at most 3.5 core-hours, 45 min wall on 8 cores. **Scenario move**: none for S0.
* **Stop rule**: a verified solid with 13 faces, or all units done.

## Amendments
1. 2026-12-23, 12:00, **first result and a second step**. All ten cases are complete without a solution (82 to 180 s each), the controls gave three solids with 10 faces. So one plane of a plate never becomes three here (UNSAT-SOLVER, thick cells kept).
   *Why the next step is 15 and not 13*: V/2 = n (mod 2) for every solid ([parity](../../../../proofs/parity.md), Lemma 1). The growth step of the rule adds 2n vertices. For even n that agrees; from 11 faces with 50 vertices it would give 72, which is excluded. Two steps at once give 50 + 22 + 26 = 98 vertices and 15 faces, which agrees.
   * **Method**: two planes that a half-turn exchanges become three each, with the half-turn in the formula (`prepare.py`, `sheets.patch`; without symmetry and for one plane the program gives the old formulas, same conflicts). Seed: a symmetric position of the face map 64382dbb2b8b with both plates, 4-9 and 5-8. A walk with the half-turn shows such positions in 4 of its 30 classes.
   * **Units**, one core each: 11 to 15 faces from the planes (4, 5) and (8, 9) of the plates, then (6, 7), (0, 1), (2, 3), at most 2 h each; control 8 to 12 faces from the four pairs of an eight-face solid, at most 30 min each. At most 8 cores, longer than planned by the owner's word (2026-12-23).
   * **Control passes** if one of the four pairs has a solution (solids with 12 faces and a half-turn are known). **Outcomes** as above; a solution for 15 faces stops the run, planes and both exact checks follow, then `candidate-check`.
   * **Predictions**: P4 control passes (0.8). P5 the two cases of the plates are decided within 2 h (0.6). P6 signs of a solid with 15 faces (0.12).
