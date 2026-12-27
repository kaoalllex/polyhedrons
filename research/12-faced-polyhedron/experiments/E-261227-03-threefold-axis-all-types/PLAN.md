# E-261227-03: a threefold axis with 12 faces, all types of planes

Written in the night to 2026-12-27, which the owner gave to this session with leave to start what is needed.

* **Scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, explore.
* **Question**: is there a solid with 12 pairwise adjacent faces and a rotation by 120 degrees?
* **Hypotheses moved**: H-261223-02 (13 faces). With 13 faces only a half-turn or a threefold axis is possible ([rotations](../../../../proofs/rotations.md), PROVED-1), and the half-turn is in doubt ([E-261227-01](../E-261227-01-twelve-faces-three-half-turns/PLAN.md), amendment 2). So the threefold axis is the last symmetry for 13, and 12 is the largest case below it.
* **H1 / H0**: at least one type of planes carries such a solid / none does.
* **Method**: `scan.cpp C3 gggg` ([program](../../reviews/2026-12-24-balanced-planes/scan.cpp)), four orbits of three planes, seven free numbers. Random planes, from every type six straight steps across a wall, for every new type the complete search over all cells, all sides and every genus.
* **When the list counts as complete**: a whole pass finds less than one new type in 1,000 steps.
* **Pilots, read already** (NUMERICAL, under five core-minutes): 7 planes 3 types, 9 planes 73, 10 planes 5,347 to 5,365 with three seeds, all in the lists: none carries a solid. 8 and 11 faces are impossible with this axis (n = 3a or 3a + 1). 12 planes, 100 s of random sets: 29,135 types among 29,704 sets, none with a solid, 3.3 ms for a search.
  13 planes: 6,278 random sets, all different, 16 ms for a search, too many for a complete list.
* **Positive control**: only the tetrahedron has this axis among the known solids, so none exists. The program finds all known solids with a half-turn and with three (E-261227-01).
* **Measured completeness**: every type with three more half-turns across the axis (`D3 gg`, 10,147 types, searched before) is also a type of this list; the share of them that the scan finds.
* **Predictions**: no solid (95 %); complete within the budget (60 %).
* **Outcomes**: a solid: both exact checks, a new face map, and 13 planes with this axis get a night. None and complete: no solid with 7 to 12 faces has a threefold axis; 13 faces with this axis go to the end of the queue. Not complete: numbers only.
* **Budget**: four threads, at most two hours, 8 core-hours. **Proofs**: none, NUMERICAL. **Scenario move**: none. **Stop rule**: complete, or the budget.
* **Not covered**: planes in special position (four through a point, three through a line), 13 faces.
