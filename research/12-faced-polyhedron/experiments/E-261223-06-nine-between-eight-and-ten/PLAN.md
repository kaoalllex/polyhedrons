# E-261223-06: nine faces between eight and ten, near a tetrahedron with a solid inside

Pre-registration, written before any run with nine faces. Seen before it (exploratory): eight faces as 2+2, 1+1, 1+0, 1+0 are complete in 102 s with 4 solutions, all four become solids (both known face maps, exact checks); ten faces as in the known solids stayed open after 80 s.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2, J 2, explore.
* **Question**: is there a solid with nine pairwise adjacent faces (SPEC S1, genus free) in one of the cases A, B, C that lie between the known solids with eight and ten faces?
* **Hypotheses moved**: H-261123-01 (nine faces), H-261223-03 (an odd solid near a tetrahedron).
* **H1 / H0**: one of these cases has a solid / none has.
* **Why here**: seen near a suitable tetrahedron of their own planes, with a solid inside, all 32 + 2 + 237 solids with 10, 8 and 7 faces that were looked at have in every bundle as many outer as inner sheets or one outer sheet more. In every bundle 1+1 the common line of the two sheets misses the face of the tetrahedron.
  For eight faces the complete search confirms the last point: only the corner pattern bbb has solutions.
* **Method**: `link.py`, thin generic bundles, one variable for all determinants with the same limit. Given: the sides of all sheets, the solid inside, the empty outside, and the order of some pairs of sheets at the corners of their face. Free: all other signs and all thin cells.
* **Units** ([units.json](units.json)), one core each, the next free unit goes to the next free process:

| Units | Bundles, outer + inner | Corner patterns | Limit |
|---|---|---|---|
| 9A bbb-bbb | 2+2, 1+1, 1+1, 1+0 | as in all known solids | 2 h |
| 9B corner2, corner0 | 2+2, 2+1, 1+0, 1+0 | the bundle 2+1 as in the solids with ten faces; the special corner opposite to a single face or to the bundle 2+2 | 2 h each |
| 9C bbb | 3+2, 1+1, 1+0, 1+0 | as in all known solids | 2 h |
| 10-4321 | 2+2, 2+1, 1+1, 1+0 | as in the known solids: control | 1 h |
| 8-4211, 8 units | 2+2, 1+1, 1+0, 1+0 | all: control | 5 min each |
| 9A, 35 units | 2+2, 1+1, 1+1, 1+0 | all others up to a reflection | 20 min each |

* **Controls**: positive: the eight units with eight faces give 4 solutions, and planes for both face maps pass both exact checks; the unit with ten faces gives a solution. Negative: seven of the eight patterns are empty; every solution goes through both exact checks.
* **Outcomes**: *solution with nine faces*: all processes stop; planes, both exact checks, then `candidate-check`, tell the owner at once. *Signs without planes*: keep them, more fits, no claim. *Complete without a solution*: UNSAT-SOLVER for this unit only. *Open*: no information.
* **Follow-up tree**: a solid: search its family, publish at the owner's word. All complete, none: 9A is empty as a class; price 9B, 9C and 3+3, 1+0, 1+0, 1+0 by random corner patterns before any longer run. Main units open: split them by the lines of the bundle 2+2, one owner night.
* **Predictions**: P1 the eight-face controls pass (0.97), the ten-face control has a solution within 1 h (0.6). P2 9A bbb-bbb is decided within 2 h (0.5). P3 a solution with nine faces in any unit (0.1).
* **Power**: a unit is a complete search of thin generic positions if the solver finishes. Thick positions are not covered. **Proofs**: none. **Scenario move**: none for S0.
* **Budget**: at most 21.3 core-hours, 3 h wall on 8 cores. **Stop rule**: a solution with nine faces, or all units done.

## Amendments
