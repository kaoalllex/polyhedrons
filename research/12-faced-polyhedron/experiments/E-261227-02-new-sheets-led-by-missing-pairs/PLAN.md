# E-261227-02: new sheets on the solids with 11 faces, led by the number of missing pairs

Follow-up of [E-261226-01](../E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md), whose row "two thin plates to 15" stayed open and weak. Written in the night to 2026-12-27, which the owner gave to this session.

* **Scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, exploit.
* **Question**: does one of the 12 known types with 11 faces become a solid with 13 or 15 faces when two or four new sheets are laid infinitely close to its planes?
* **Hypotheses moved**: H-261222-01 (15 faces), H-261223-02 (13). Only a verified solid moves them.
* **H1 / H0**: at least one plane of one type takes two more sheets / none does.
* **What is new** against E-261226-01: every plane, not only the thin plates; a walk led by the least number of missing pairs instead of blind sampling (8 to 10 faces: about 100 to 400 solids in a core-hour, before 64 in 566,580 types); two bundles anywhere, also without the half-turn.
* **Method**: [`grow.cpp`](grow.cpp). The new sheets are an old plane plus a small difference; signs are those of the limit. Cells outside the bundles keep the state of the known solid, the thin cells are searched completely (1,000 nodes, 20,000 for a share). Steps move the sheets, the old planes only inside their type; temperature .25.
* **Pilots before this commit** (NUMERICAL, seeds below 100, trial versions of the program, about 1.5 core-hours). Fewest missing pairs seen: 13 faces 5, 3, 4, 5, 6, 6 for the planes a, b, 0, p, 2, x; 15 faces with the half-turn 5, 2, 5, 5, 5 orbits of pairs for the pairs a, b, 0, p, 2 (named as on [this page](../../reviews/2026-12-26-why-the-beam-fits/README.md)).
  At b every fourth walk ends at the same near-solid: 15 faces, 18 holes, 101 of 105 pairs. One new sheet misses the beam plane p and a sheet of the other thin plate. The complete search over all cells on 32 such sets of planes (59 searches of at most 3 million nodes) finds nothing better.

| Phase | Step | Lists of planes | Runs of 4 min for each list | Seeds |
|---|---|---|---|---|
| control-10 | 8 to 10, no symmetry | 4 | 2 | 1001 to 1008 |
| control-12 | 8 to 12, half-turn | 4 | 2 | 2001 to 2008 |
| target-13 | 11 to 13, no symmetry | 6 (planes up to the half-turn) | 6 | 3001 to 3036 |
| target-15 | 11 to 15, half-turn | 5 (all pairs) | 8 | 4001 to 4040 |
| target-15-any | 11 to 15, no symmetry, two sheets at each of two planes or four at one | 66 (all) | 1 | 5001 to 5066 |

* **Positive controls**: at least 10 solids in each control phase, all exact, else the targets say nothing. **Negative controls** (`run.sh test`): stored solids pass, damaged copies of hits fail, sanitized walks.
* **Counter**: a *solid* is a raw hit turned into planes with whole numbers that passes both exact checks ([`exact.py`](../E-261226-05-walks-in-the-hub/exact.py)).
* **Predictions**: controls pass (95 %); 13 faces (1 %), 15 faces (2 %); the fewest missing pairs of the pilots stay the fewest (80 %).
* **Power**: in the controls 2 to 5 of 100 walks end at a solid. The targets give each of the 30 solids about 100 walks for each plane (13) and 25 for each pair (15), so a step that works as often as from 8 faces is found with probability above 0.85 at each place. No exclusion: other rates are possible.
* **Budget**: 158 units, 10.5 core-hours. **Proofs**: none. **Scenario move**: none without a solid. **Stop rule**: the units of the table; any raw hit with 13 or 15 faces stops everything.
* **Outcomes**: a hit: `candidate-check`. None with valid controls: growth of the known solids with 11 faces by thin sheets is closed for planning; the near-solid with 101 of 105 pairs goes into the ledger if it passes an exact check without the pairs.
* **Not covered**: changed thick cells, sheets at a finite distance, one new sheet at each of several planes (pilots: at least 12 missing orbits), other solids with 11 faces.

## Amendments
