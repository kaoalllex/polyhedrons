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

### 2. The form decides; other phases for the rest of the night (2026-12-27, 01:55, written before their run)

Read: the first 21 units, and pilots of this session (seeds 500 to 999, about 4 core-hours). Nothing with 13 faces, nothing with fewer than 10 holes.

* **12 faces, any number of holes, 300 nodes, nine core-minutes for each form**: three points with a copy each (`0 1 2`) 5 solids, all of genus 10, and 16 walks with one missing orbit; the three forms of the plan no solid and 6 such walks. So the plan had left out the one form that works with 12 planes.
* **The same form with a limit on the holes**: at most 9, 2,450 walks, no solid, 467 end at two missing orbits and none at one; at most 8, 1,741 walks, 261 end at two; at most 7, 2,083 walks, 4 end at two. Without the limit one walk in 100 finds a solid and three in 100 end at one missing orbit.
* So the control for limited holes (holes-8) does not come, and **holes-7 stops**: no solid with 7 holes in 6 units and 0.5 core-hours of pilots, a statement without power. The question goes on in [E-261227-01](../E-261227-01-twelve-faces-three-half-turns/PLAN.md) for three half-turns.
* **13 faces go on** as phase thirteen-b, 160 units, seeds 7001 to 7160: half of them `0 1 2`, a quarter each `0 0 1` and `0 0 1 1`, both depths. Beside them control-12: 8 units with 12 planes and `0 1 2`, at least 8 solids with 12 faces, else thirteen-b says nothing.
* The program now keeps the best state of every walk with 13 planes that ends at one or two missing orbits (outside git). No other change of the search.
* **15 planes**: pilots of up to four minutes a walk, eight forms and five kinds of starts, stop at 6 to 15 missing orbits. No units for 15.
* **Predictions**: control-12 passes (97 %); a solid with 13 faces (2 %). By [parity](../../../../proofs/parity.md) an odd number of swapped pairs must share two or more edges, an even number of them. All solids with a half-turn known to us have n = 0 or 3 (mod 4), where the number of such pairs is even.
* **Budget**: 168 units, 28 core-hours, on 4 cores beside E-261227-01, later on 8.
