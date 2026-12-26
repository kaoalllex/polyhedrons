# E-261226-02: missing pairs as temperature, blind control with 11 faces

Idea: [I-261226-02](../../ideas/I-261226-02-missing-pairs-as-temperature.md). At the owner's word (2026-12-26), outside the week plan, while night 2 of E-261225-01 is stopped.

* **Scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, explore.
* **Question**: do walks from random planes with a half-turn, led by the least number of missing pair orbits, reach solids with 11 faces?
* **Hypothesis moved**: none by itself. The method would serve H-261222-01 (15 faces).
* **H1 / H0**: at least one solid in 20 core-minutes / fewer. For comparison: the present search finds one in two core-minutes, but it is told which solids to lay over each other.
* **Target**: SPEC S1 at n = 11, genus free, half-turn. Counter: a *solid* is an output of [`climb.cpp`](climb.cpp) that passes both exact checks.
* **Method**: start at random planes with at most 8 missing orbits, one pair of planes or x moves at a time, annealing at T = 0.25, a new start after 6,000 steps without a new best. 30 units of 10 min, seeds 7001 to 7030; every second unit also has a weight of 0.1 for each point off balance.
* **Positive control of the program**: `run.sh test`: 8 faces from random planes, 11 faces from known solids with 3 changed signs, both sanitized. **Negative control**: every hit is refused without one of its cells. **Null**: 150,000 random starts without a walk, no solid, two at temperature 2.
* **Before this commit**: about 100 walks in about 15 core-minutes, several settings, no solid, eight ended at 1. T and IDLE come from these runs.
* **Gate**: at least 15 solids in the 300 core-minutes. **Prediction**: at least one solid 45 %, the gate 12 %.
* **Power**: at the rate of the gate at least one solid is certain; no solid at all means a rate below one in 100 core-minutes (95 %).
* **Outcomes**: gate passed: a plan for 15 faces from glued starts. One to 14 solids: the temperature leads, but too slowly; a finer one is the next idea, not a longer run. None: this form is parked. Undecided searches count as rejected steps.
* **Not covered**: planes without a half-turn, other settings, finer temperatures.
* **Proofs**: none, no negative claim. **Scenario move**: none.
* **Budget**: 50 min on 6 cores, 5 core-hours, AC power, `launch.sh 1226-02 start 6`, started by the session with the owner's permission. Two separate AI sessions with one process each run beside it, so 8 processes in all.
* **Stop rule**: the 30 units.

## Amendments
