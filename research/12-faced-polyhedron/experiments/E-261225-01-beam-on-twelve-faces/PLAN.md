# E-261225-01: fifteen pairwise adjacent faces as a solid with 12 faces and a beam

Pre-registration for items 1a and 1b of the [week plan](../../ROADMAP-archive.md#week-plan-15-faces-by-gluing-2026-12-25). Settings, prices and words (*place*, *walk*, *right* place): [final checks](../../reviews/2026-12-25-final-checks/README.md).
Before this commit the price runs of that page were made (22 core-minutes at 15 planes), and software tests: 11 faces at the known right places, and under 3 core-minutes of walks with 15 planes without any search.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, exploit.
* **Question**: does a beam of three planes fit on a known solid with 12 faces, so that 15 faces are pairwise adjacent?
* **Hypotheses moved**: H-261222-01 (15 faces). Only a verified solid moves it.
* **H1 / H0**: such a solid with a half-turn exists over a known type with 12 faces / it does not.
* **Why here**: every known solid with 11 faces is the solid of Röst and Vígh (8 faces, first of the even rule) with a beam. The next solid of the rule has 12 faces, and 494 types with 12 faces contain the one with 8 as 11 does.
* **What is different from the earlier searches** (DR20): a random start before every walk, no limit of exceptions, and a blind control with the same settings.
* **Target**: SPEC S1 at n = 15, genus free, with a half-turn. Counter: a *solid* is an output of the complete search on one type of planes that passes both exact checks (`verify_candidate.py --all-pairs`, `verify_s1_cells.py`).
* **Method**: [`beam.py`](beam.py) runs [`glue.cpp`](../../reviews/2026-12-25-blocks/glue.cpp) in units of 300 s, one core each, each with its own seed: `BAL=0 BURN=10000 PERWALK=40 XBLOCKS=2 NOCORE=2 JB="0 1"`, `BURN=30000` for the solid of the even rule, no `EXC`, no `LIM`. New and tested before this commit: `ROUND=1` visits the places in turn, and three more counts for every place.

| Phase | Places | Units | Seeds | Time |
|---|---|---|---|---|
| control | 11 faces, all 192 places, 8 of them right; the program is not told which | 8 | 1001 to 1008 | 5 min on 8 cores |
| rule-first | the solid of the even rule, its 8 first places | 72 | 2001 to 2072 | 45 min on 8 cores |
| rule-rest | its other 112 places | 48 | 3001 to 3048 | 30 min on 8 cores |
| night1 | 494 types, 3,952 first places in 71 random groups, every group once in each of 8 rounds | 568 | 10001 to 10568 | 8 h on 6 cores |
| night-control | as control, one unit at the start of each round | 8 | 4001 to 4008 | inside night 1 |

* **Positive control**: at least 8 walks with a solid with 11 faces in the 8 units (about 20 expected), and one of these solids passes both exact checks. Otherwise the runner stops by itself: nothing is searched for 15 until it is explained. The same number holds inside night 1; below it the night is invalid.
* **Negative control**: the exact checks reject a known solid with 11 faces after one cell is taken away, and accept it whole. The runner tests this before the first unit.
* **Pilot and gate**: the control is the pilot. The limit that should end every unit is its time. Night 1 starts only after the control has passed.
* **Grid**: none. One setting serves 11 and 12 faces in the final checks; the parameter here is the place.
* **Predictions**: the control passes (90 %); it gives 12 to 30 walks with a solid (60 %), outside of that the rate behind the power statement is corrected before night 1; rule-first makes at least 1,000 walks (65 %), below that its power is stated with the real number; a solid with 15 faces by day (8 %), in night 1 (12 %).
* **Budget**: day 80 min wall on 8 cores, 10.7 core-hours; night 1 8 h on 6 cores, 48 core-hours. Laptop on AC under `caffeinate -dimsu`. Night 2 (the other 55,328 places) needs an amendment.
* **Power statement** (CONJECTURE: one walk in a hundred at a right place finds a solid, as with 11 faces): a right gluing is two places. rule-first makes about 180 walks at each place and would miss one right gluing with probability 0.03; rule-rest makes about 90 and would miss it with 0.16; night 1 makes about 18 and finds it with 0.30, one of ten with 0.97. If the rate at 15 faces is ten times lower, the day finds a single gluing with 0.30 or less and night 1 with 0.04.
* **Not covered**: solids without a half-turn, types with 12 faces outside the list, planes that fail the two filters (true for all known solids with 11 faces, unproved for 15). A type of planes is searched once in each unit, at the first place where it is met; the search uses the parts of that place, so another reading of the same planes is skipped until another unit.
* **Proofs**: none, no negative claim. **Counter calibration**: the only float decision is the sign of a determinant; every solid is checked exactly.
* **Scenario move**: none for S0 (A / B / C).
* **Outcomes**:
  * a solid with 15 faces passes both checks: no new unit starts; skill `candidate-check`, tell the owner, then registration and 19 faces;
  * a line with 15 faces that fails the exact checks: looked at by hand, not a near-miss and not a result;
  * no solid by day: no exclusion; night 1 follows, and item 3 of the week plan learns that the beam was not found on the rule;
  * no solid in night 1 with a valid control: no exclusion; the owner decides night 2 (O2);
  * a unit that is lost (no end 10 min after its time): counted, no information; above 10 % of a phase that phase is explained first.
* **Stop rule**: failed control, a verified solid, or the units of the table. A stop or a restart loses at most the units in flight.
* **What changes**: STATUS 3cj and DR20, the ROADMAP row and week items 1a and 1b, H-261222-01, I-261225-01.

## Amendments

### 1. Day part (item 1a), 2026-12-25: control passed, no solid with 15 faces

Commit d440b0f2, 81 min wall, 10.84 core-hours, 128 units, none lost, no search cut ([records](results/day/results.jsonl), [log](results/day/day.log)). Everything here is NUMERICAL.

| Phase | Walks | Walks per place, least and mean | Searches with a core | Walks with a solid |
|---|---|---|---|---|
| control, 11 faces | 29,373 | 151, 153 | 9,351 | **24** (needed 8), at all 8 right places and nowhere else |
| rule-first | 1,227 | 147, 153 | 6,528 | 0 |
| rule-rest | 2,754 | 16, 25 | 12,299 | 0 |

* **Controls**: one solid with 11 faces of every control unit passes both exact checks (8 of 8). The damaged solid was rejected.
* **Rate at a right place**: 24 walks of about 1,230, so 2.0 %; the plan assumed 1 %.
* **What the day says** (CONJECTURE: 15 faces have the rate of 11). rule-first would have missed one right gluing with probability 0.05 at 1 % and 0.002 at 2 %. rule-rest is weaker than planned, because a walk cost 5.3 s and not 1.4 s: it finds one right gluing with 0.39 at 1 % and 0.63 at 2 %.
  At 59 of the 112 other places no type of planes passed the two filters. This is also so at 156 of the 192 places of the control, at none of its 8 right ones.
* **Not an exclusion**: nothing is said about other types with 12 faces, planes that fail the filters, or a much lower rate at 15 faces.
* **Predictions**: control passes, yes; 12 to 30 walks with a solid, yes (24); at least 1,000 walks in rule-first, yes; a solid by day (8 %), no.
* **Night 1** goes as planned. All 576 units and lists of places were made and match the hashes of the plan. Its price of 2.4 s for a walk is as rough as the one that was wrong by a factor of 4 here, so its power is to be stated from the walks per place that `status` shows, not from the 18 of the plan. Every place gets the same number of units, so a higher price costs power, not balance.

### 2. Night 1 on ten cores (2026-12-25, before the night, asked by the owner)

* 13 rounds instead of 8: 936 units, 78 core-hours, about 8 h on 10 cores. The first 8 rounds are the units of the plan, with the same seeds and groups; the new ones follow (night1 seeds up to 10923, night-control up to 4013).
* At the planned price this is about 29 walks per place instead of 18, so one right gluing is found with probability 0.44 instead of 0.30 at a rate of 1 %, and with 0.69 instead of 0.52 at 2 %.
* The night is valid with at least as many control walks with a solid as control units that ended (8 for 8 before, 13 for 13 now; about 39 expected at the rate of the day).
* A night that ends early keeps whole rounds first, so the places stay nearly equal. On fewer cores the rest of the units is left for another start.

### 3. Night 2 (2026-12-26, prepared)

* **Why now**: the control inside night 1 was valid ([conclusion](CONCLUSION.md)), which was the condition. The owner starts it.
* **Places**: the other 55,328 places of the 494 types in 240 random groups, every group once in each of 3 rounds, 720 units (seeds 20001 to 20720) and 12 control units (seeds 5001 to 5012). Same settings and unit of 300 s. 61 core-hours, 7.6 h on 8 cores.
* **Price**: measured at 0.54 s per walk (360 random places of this list, 672 walks, 6 core-minutes, no solid). That is about 7 walks per place.
* **Power** (same CONJECTURE): one right gluing with probability 0.14 at a rate of 1 % and 0.22 at 1.7 %, ten with 0.77 and 0.92. Weaker for a single place than night 1, but over 14 times as many places.
* **Valid** with at least 12 control walks with a solid (about 31 expected). Prediction: a solid with 15 faces, 5 %.
* **After it**: without a solid this form is parked with its walks per place, as registered.
* `beam.py` changed in two places: the list of units (those of night 1 are the same as before) and the search for the plane at infinity. Six short units with other seeds ran as a test; one gave a solid with 11 faces that passed both exact checks.
