# E-261226-04: joint annealing without filters, tuned on 12 faces, then 13 and 15

From week plan item 6 ([page](../../reviews/2026-12-26-judgement/README.md)). Cores by the owner's word of 2026-12-26 (eight, night 2 of E-261225-01 stopped).

* **Scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, explore.
* **Question**: which setting of the annealer finds solids with 12 faces fastest from random planes, and does the best one reach 13 or 15 faces?
* **Hypotheses moved**: H-261222-01 (15 faces), H-261223-02 (13 faces). Only a verified solid moves them.
* **H1 / H0**: solids with 13 or 15 faces and a half-turn exist outside the shapes known so far and turn up in one night / they do not turn up.
* **Why now**: all searches for 13 and 15 since 2026-12-24 used rules taken from known solids (balance, core, smaller solids inside). The pilots below met nine solids with 12 faces, most of them on planes that are not in our list, and one family breaks the rule of balance.
* **Method**: [`anneal.py`](anneal.py) runs `an19.cpp` of 2026-12-22 with one half-turn and random starts in units of 10 min, one core each. Eight variants: free; all planes within 0.02 or 0.1 of a hub; runs three times as long or short; only random starts; mostly restarts; cooler.
* **Target**: SPEC S1, genus free. Counter: a *solid* is a raw hit that passes both exact checks.
* **Pilots before this commit** (NUMERICAL, 1.6 core-hours, one unit = 10 min on one core, seeds below 1000): 12 planes with a hub, 4 units, 7 solids; 12 planes free, 2 units, 2 solids; 11 planes with a hub, 2 units, none; 15 planes with a hub, 1 unit, none, lowest energy 3.2.

| Phase | Faces | Units | Seeds | Time |
|---|---|---|---|---|
| tune-12 | 12 | 40, five for each variant | 1001 to 1040 | 50 min on 8 cores |
| night | 13 and 15, a few of 11 as control | amendment after tune-12 | | the owner's launch |

* **Positive control**: tune-12 itself: at least 10 solids in its 400 core-minutes, otherwise no night. **Negative control**: `run.sh test` refuses every solid without one cell.
* **Choice for the night** (decided now): the two variants with the most solids per unit; at equal numbers `free`. A variant counts as better than `free` only with at least five solids more.
* **Predictions**: at least 40 solids with 12 faces (60 %); a hub variant is one of the best two (40 %); a genus below 8 (10 %).
* **Power**: at one solid in 5 to 10 core-minutes a variant gives 5 to 10; a factor of two between variants is seen, less is not. For 13 and 15 there is no rate, so the night will state only what it did.
* **Budget**: 6.7 core-hours now. The night needs an amendment, its commit and the owner.
* **Proofs**: none, no negative claim. **Counter calibration**: the only float decision is the sign of a determinant; every solid is checked exactly. **Scenario move**: none.
* **Outcomes**: 13 or 15 faces: everything stops, `candidate-check`. 12 faces of genus 6 or 7: `candidate-check` as well. Fewer than 10 solids: the pilots were luck, back to the lead.
* **Not covered**: planes without a half-turn, other symmetries, other numbers of faces.
* **Stop rule**: the 40 units.

## Amendments
