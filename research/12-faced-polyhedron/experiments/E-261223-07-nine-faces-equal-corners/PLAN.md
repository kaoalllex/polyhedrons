# E-261223-07: nine faces in the pillar form with the same order at two corners

Pre-registration, written before any case with nine faces was complete. Seen before it (exploratory, same formula without the runner):
seven faces 2+2 complete with 15 solutions, all realized (one map, Szilassi); eight faces 3+2 complete in 164 s with 2 solutions, both realized (both known maps); 4+1 and 1+4 empty;
nine faces 3+3: two words complete without a solution (++-+-- in 18 s, +++--- at once), four others open after 400 s; eleven faces with the word of a known solid: open after 900 s.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2, J 2, explore.
* **Question**: is there a solid with nine pairwise adjacent faces (SPEC S1, genus free) that has a corner v of its convex hull with this property: along two of the three edge lines through v the other six planes come in the same order?
* **Hypotheses moved**: H-261123-01 (nine faces), H-261223-03 (an odd solid near a tetrahedron).
* **H1 / H0**: such a solid exists / none exists.
* **Why this class**: every solid has the pillar form ([I-261223-10](../../ideas/I-261223-10-pillar-form.md)). All solids with 7, 8, 10 and 11 faces that were looked at have such a corner; some solids with 12 and 16 faces do not. So a negative answer is a strong hint and not a proof that nine faces are impossible.
* **Method**: `equal.py`: thin position of six planes over the triangle, infinity free up to the pillar form, sides of all planes given, the monotone rule, one word of sides per unit, order at the third corner free. The reflection that exchanges the two corners fixes one sign.
* **Splits**: outer + inner = 3+3 (20 words), 4+2 (15), 2+4 (15), 5+1 (6). 6+0, 0+6 and 1+5 are excluded by an argument ([review](reviewer/report.md), Q2); the six words of 1+5 run last as a check of it.
* **Units**, one core each, next free unit to the next free process (`make_units.py`):

| Stage | Units | Limit |
|---|---|---|
| 1, by day in a session, 6 cores | controls: 14 words with seven faces, 30 with eight; then six words of 3+3 with nine faces, the one of the solids with 11 faces without their first pair first | 1 min, 15 min, 40 min |
| 2, one owner night, 8 cores | ten faces, the word +-+-+-+ of the known solids: control; then all words with nine faces that are not complete | 2 h; set after stage 1 |

* **Controls**: positive: seven faces 15 solutions, eight faces 2 solutions with both known maps, all realized; ten faces: a solution. Negative: all other words with seven and eight faces are empty; every solution goes through both exact checks.
* **Gate for the night**: the controls with seven and eight faces pass, and the price of all words from the six words of stage 1 is at most two nights (128 core-hours).
* **Outcomes**: *solution with nine faces*: all processes stop; planes, both exact checks, then `candidate-check`, tell the owner at once. *Signs without planes*: keep them, more fits, no claim. *Complete without a solution*: UNSAT-SOLVER for this word only. *Open*: no information.
* **Follow-up tree**: a solid: its family, publish at the owner's word. All words complete, none: the class is empty for nine faces (planning only); then the price of all solids with nine faces with the third order equal to a cyclic neighbour, or proofs for the note. Many words open: split them by pairs of planes at the third corner.
* **Predictions**: P1 the controls of stage 1 pass (0.97). P2 at least three of the six words with nine faces are complete in 40 min (0.5). P3 a solution with nine faces in this class (0.1). P4 the control with ten faces has a solution within 2 h (0.6).
* **Power**: a unit is a complete search over sign lists if the solver finishes; every real solid of the class in general position gives a solution. **Proofs**: none. **Scenario move**: none for S0.
* **Budget**: stage 1 at most 50 min wall on 6 cores (5 core-hours). Stage 2 at most 8 h on 8 cores. **Stop rule**: a solution with nine faces, or all units done.

## Amendments

* 2026-12-23, 14:11 (owner: free two cores): stage 1 goes on with four processes instead of six. The words `9_33_++--+-` and `9_33_-+-++-` were stopped after about 4 min without a result; a free process takes them again.
* 14:48: stage 1 ended. The controls with seven and eight faces passed. The four words with nine faces that had run for about 40 min were still open without a solution; the stop reached them a few seconds before their limit, so they have no record. The two other words were not run again, P2 was already decided (at most two of six).
* 15:00: a word is cheaper in parts. With the order of two, four or five more planes given at the third corner every part ends. For `+--++-`: 120 parts of 26 s on average, 720 parts of 9 s. Night version in `equal.py` and `make_units.py night 1800`: 24 parts for each word, 3+3 first.
  Price from 11 random parts of all splits: six ended after 5 to 272 s, five were stopped after 96 to 409 s. Total time divided by the number of ended parts gives 340 s for a part and about 127 core-hours for the 56 words; the true value may lie between 70 and 200. The gate (128) is just met, so the night starts only on the owner's word, and 3+3 alone (20 words, about 45 core-hours) is one night.
