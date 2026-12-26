# E-261226-05: walks in the exact limits at a hub, 12 faces with at most 7 holes and 13 faces

Week plan items 8 and 9. The owner, 2026-12-26, late evening: do everything that is needed in this night. So this session starts the run itself.

* **Scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, explore.
* **Question**: is there a solid with 12 pairwise adjacent faces and 7 holes, or one with 13 faces, with a half-turn and planes at a hub?
* **Hypotheses moved**: H-261223-02 (13 faces). Only a verified solid moves it.
* **H1 / H0**: such solids are limits of planes at a [hub](../../ideas/I-261226-03-hub.md) and one night finds one / it finds none.
* **Why not item 8 as written** (annealing with a price on corners against the same without it): by [Lemma 5](../../../../proofs/parity.md) the genus of a solid with a half-turn is c/2 - 1 (mod 2), c = number of swapped pairs of faces with an odd number of common edges. With 12 faces genus 7, 9 and 11 need c = 4 or 0, genus 8 and 10 need c = 6 or 2.
  All 65 stored solids of E-261226-04 obey it: 56 have c = 6, the 9 of genus 11 have c = 4. So more solids with 8 holes would say nothing about 7. Pilots of that annealing gave nothing either: 12 faces with two swapped pairs forced to be even, 40 core-minutes at prices 0 to .4, no solid; 11 faces at prices 0 to .2, 40 core-minutes, no solid.
* **What is new**: 13 planes have never been searched in the hub (only 7, 11 and 15). The number of holes is limited inside the complete search ([`search.hpp`](search.hpp)): 1 - genus is a sum of weights of the solid cells. The tables of the search are three times as fast.
* **Method**: [`walk.cpp`](walk.cpp), the descent of the [hub page](../../reviews/2026-12-26-hub/README.md). A state is a set of signs of six (five) points and their images, some points doubled at a smaller scale. Its score is the least number of missing pair orbits over all solids on these planes, by complete search with a node limit. Steps to neighbouring signs, temperature .25, 3,000 steps without gain end a walk.
  Two depths in turn: 300 or 1,000 nodes; from three missing orbits on every fifth search has 80,000.
* **Pilots before this commit** (NUMERICAL, seeds below 1000, about 2.5 core-hours with the above): 11 faces, 5,000 nodes, 10 solids in 6 core-minutes; the program of this folder 5 in 7. 12 faces, 200 walks, fewest missing orbits 1. 13 faces, 250 walks, fewest 2, about 2 % at 3 or fewer.
  Of the good neighbours of six states with 13 planes a search with 300 nodes and the last solution as a hint found nearly all (152 of 157).

| Phase | Planes | Points with a copy | Holes | Units of 10 min | Seeds |
|---|---|---|---|---|---|
| control-11 | 11 | one | free | 8 | 1001 to 1008 |
| holes-8 | 12 | none; one; two; one twice | at most 8 | 16 | 2001 to 2016 |
| holes-7 | 12 | as above | at most 7 | 88 | 3001 to 3088 |
| thirteen | 13 | also three; one twice and one | free | 216 | 4001 to 4216 |

* **Positive controls**: control-11: at least 8 solids with 11 faces, all of them exact, else the night says nothing. holes-8: a solid with 12 faces and 8 holes shows that the limited walks work with 12 planes; without one the phase holes-7 has no control.
* **Negative controls** (`run.sh test`): damaged copies of hits are refused; on the planes of our solids with 11 and 12 faces the limited search finds genus 8 and nothing below it, on those of P1 and P2 genus 11 and nothing below it; the new tables equal the old ones on 300 random sets of planes.
* **Counter**: a *solid* is a raw hit turned into planes with whole numbers ([`exact.py`](exact.py)) that passes both exact checks.
* **Predictions**: control-11 passes (95 %); a solid in holes-8 (50 %), in holes-7 (2 %), with 13 faces (3 %).
* **Power**: about 10,000 walks for holes-7 and 40,000 for 13 faces. A solid that one walk in 5,000 reaches is found with probability 0.86 and above 0.99. No rate is known, so an empty night is no exclusion.
* **Budget**: 328 units, 55 core-hours, 7.8 h on 7 cores, a hit or `stop` ends it early. One more core stays for checks by the session. **Proofs**: none, no negative claim. **Scenario move**: none without a solid.
* **Outcomes**: 13 faces, or 12 faces with 7 holes: everything stops, `candidate-check`. A raw hit with 13 faces that fails an exact check: everything stops as well, look why. Empty with valid controls: the numbers of walks go into the conclusion, the form is parked for 13 or not by the share of walks that end at 1 or 2.
* **Not covered**: planes without a half-turn, planes far from a hub, solids with a cell inside at most five planes, other forms.
* **Stop rule**: the units of the table.

## Amendments

### 1. Second version of the program (2026-12-27, 00:15, written before its run)

The first version ran for 17 minutes and was stopped before its first unit had ended, so no result is lost. Codex (gpt-6.3-astra) had read plan and code meanwhile. It found the limit of the genus sound and two things to change, both done:

* **A search cut short was remembered as final.** A type with a solid with four missing orbits kept the value 4, even if its search for fewer had been cut; no deeper search looked again. Now the program keeps what is proved and what is open, and near a solid it searches the planes it has reached with 80,000 nodes for something better.
* **The kept face contains the point of its plane on the axis** (it is a disc that the half-turn maps to itself; PROVED-1): of the two lifts of the wall there exactly one has a solid cell on the inner side. This decides one cell or two at the root for odd numbers of planes. At 11 planes the share of searches without an answer fell from 9 % to 2 %.
* The walk now takes the solution of the type it stands on as the hint, not that of an older one.
* **Control, exploratory**: 11 faces, 12 solids in 7.6 core-minutes (first version 5 in 6.7). 13 faces, 128 walks: fewest missing orbits 2, form with three copies.
* Phases, units, seeds, gates and predictions stay as they are.
