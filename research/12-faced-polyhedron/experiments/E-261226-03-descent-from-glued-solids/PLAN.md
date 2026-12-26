# E-261226-03: the descent from glued solids, 11 faces as control, then 15

The registered next step of [E-261226-02](../E-261226-02-missing-pairs-as-temperature/CONCLUSION.md). Idea: [I-261226-02](../../ideas/I-261226-02-missing-pairs-as-temperature.md). At the owner's word (2026-12-26); night 2 of E-261225-01 waits.

* **Scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, exploit.
* **Question**: does the descent find 11 faces faster when it begins at glued solids, 8 + 3, and how far down does it come with 15 planes from 12 + 3?
* **Hypothesis moved**: H-261222-01 (15 faces). Only a verified solid moves it.
* **What is different from E-261225-01** (12 + 3, yes or no for every type of planes): here a glued arrangement is only the start; the planes then move freely, led by the number of missing pair orbits.
* **Target**: SPEC S1 at n = 15, genus free, half-turn. Counter: a *solid* is an output of [`descend.cpp`](descend.cpp) that passes both exact checks.
* **Method**: starts from `glue.cpp` with the settings of the nights, one for each walk; for 15 at the 3,952 first places of the 494 types with 12 faces. Energy as in E-261226-02, balance weight 0.1. New: cells with at most (n - 3)/2 planes on their inner side are empty (true for all known solids), and the search tries the colours of the last solution first.

| Phase | Units | T, new start after | Nodes for one search |
|---|---|---|---|
| control, 11 faces | 6 of 10 min | 0.25, 4,000 steps without a new best | 5,000 |
| target, 15 faces | 12 of 20 min, only if the control passes | 0.3 (1 + missing orbits / 5), 20,000 steps | 300 |

* **Gate of the control**: at least 10 solids in its 60 core-minutes, three times the rate from random planes, all exact. **Negative control and program test**: `run.sh test`.
* **Before this commit** (pilots, NUMERICAL): 11 planes: 3 solids in 5 core-minutes with six settings, then none in 3. 15 planes: starts at 21 to 32 missing orbits; without the warm start 90 % of the searches hit the limit; with it single walks of one minute came down to 6 to 16.
* **Prediction**: the gate 55 %; the best walk with 15 planes at 3 or fewer missing orbits 50 %; a solid with 15 faces 2 %.
* **Power**: no number for 15. With 11 planes one walk in some dozens succeeds; here only about 50 to 100 walks fit in. The phase measures the depth and the price.
* **Outcomes**: a solid: everything stops, `candidate-check`. Best walks at 1 to 3: a night can be planned, first with 12 faces as a control of the same program. Walks that all stay at 5 or more: the temperature is too coarse or the searches too short at 15, no night. Control failed: nothing is searched for 15.
* **Not covered**: planes without a half-turn, starts from 11 + 4, solids that break the rule for the lower cells. A search that hits its limit counts as "too warm".
* **Proofs**: none, no negative claim. **Scenario move**: none.
* **Budget**: 50 min on 6 cores, 5 core-hours, AC power, `launch.sh 1226-03 start 6`, by the session with the owner's permission. One AI session with one process may run beside it.
* **Stop rule**: a verified solid, a failed control, or the 18 units.

## Amendments
