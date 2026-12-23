# E-261222-03: 9, 10 and 11 pairwise adjacent faces with a half-turn

Pre-registration. Before this commit only a software test of 90 s on five cores ran (no solid; near-miss rates as recorded earlier).

* **ROADMAP row / scores**: T 2 D 1 F 2 G 1 R 2 (T + D = 3), J 2, explore.
* **Question**: does joint annealing from random starts with a half-turn reach a closed polyhedron with 9 or 10 pairwise adjacent faces in one night, and how many face maps does it find at 11?
* **Hypotheses moved**: H-261123-01 (nine faces), H-261222-03 (ten faces). Only a verified solid moves them up. A night without one lowers the credence a little and excludes nothing.
* **H1 / H0**: such solids exist within reach of this search / they do not.
* **Why**: 9 and 10 are the only counts between 7 and 12 without a known solid. All known counts leave 0 or 3 after division by 4, and we know no theorem that explains it.
* **What is different from the review's runs** (1.06e10 steps at 9 faces, 6.0e10 at 10): sixteen and five times more steps, and half of the units at 9 and 10 ask the first swapped pair for an even number of common edges, at least two. By Lemma 2 of the [parity notes](../../reviews/2026-12-22-joint-annealing/notes_parity.md) (PROVED-1) every solid of these classes has such a pair, so this loses none. At 9 faces it was never tried.
* **Method**: runner `night.py` of E-261222-02, engine `an19.cpp`, target S1, genus free. Random starts, cooling 0.5 to 0.4 in 1e6 steps; restarts from good states at 0.35 to 0.48, 3e5 steps. Energy and near-miss (at most 1.6) as in E-261222-02. [Units](night1.json): 120 of 40 min, ten at a time, seeds from 100000.

| Faces | Plane orbits | Processes | Core-hours | Steps, about |
|---|---|---|---|---|
| 9 | four swapped pairs, one plane across the axis | 2 (one plain, one with the even pair) | 16 | 1.7e11 |
| 10 | five swapped pairs | 5 (the two settings alternate) | 40 | 2.9e11 |
| 11 | five swapped pairs, one plane across the axis | 3 (plain) | 24 | 1.6e11 |

* **Positive control**: at least 3 verified solids at 11 faces; about 11 expected (3 in 4.15e10 steps so far).
* **Rate controls**, near-misses per core-hour, plain settings: 9 faces 10,000 to 30,000 (recorded 18,000), 10 faces 5,000 to 15,000 (9,900), 11 faces 2,500 to 12,000 (4,500 to 12,000). Outside: diagnose before any conclusion.
* **Negative control**: the runner rejects a planted 11-face near-miss (test of E-261222-02).
* **No pilot of its own**: engine and runner are those of E-261222-02, whose night 1 comes first.

## Decisions

* **Solid at 9 or 10**: both exact checks, then the skill `candidate-check` before anyone calls it a result; then the family walk (40 s) and registration.
* **No solid at 9 or 10** with valid controls: park both direct searches with the measured bound. Never an exclusion.
* **Fewer than 3 solids at 11**: the night is invalid.
* **Face maps at 11**: compared with the 10 known ones. A new map starts a family walk.
* **Engine stops above 20% of the time of a setting**: that setting is invalid.
* **Predictions**: a solid at 10 (3%); at 9 (2%); at least 3 solids at 11 (97%); a new map at 11 (35%); the even pair raises the near-miss rate at 9 or 10 (10%).
* **Power statement**: at the rate of 11 faces (7.2e-11 per step) the night would give about 21 solids at 10 and 12 at 9. No solid, together with the earlier steps, bounds the rate of this sampler at 8.6e-12 per step for 10 faces and 1.7e-11 for 9 (95%), eight and four times below 11 faces.
* **Budget**: one owner night, 8 h on ten cores, 80 core-hours, laptop on AC, `caffeinate -dimsu`.
* **Proofs**: none, no negative claim. **Counter calibration**: near-misses are no evidence here: 79,000 of them at 10 faces came with no solid, 11,700 per solid at 11.
* **Scenario move**: none for S0 (A / B / C).
* **Follow-up tree**: a solid at 9 or 10 breaks the pattern of the known counts and changes week item 4. None: item 4 looks for a reason.
* **Stop rule**: units done, or the owner's `stop`. **STATUS / ROADMAP**: new STATUS section, row and week item updated.

## Amendments
