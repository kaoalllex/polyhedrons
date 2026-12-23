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
