# E-261227-01: all solids with 12 pairwise adjacent faces and three half-turns

Week plan items 8 and 15 (the least number of holes with 12 faces). Written in the night to 2026-12-27, which the owner gave to this session with leave to start what is needed.

* **Scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, explore.
* **Question**: which numbers of holes occur for 12 pairwise adjacent faces when the solid has three half-turns about perpendicular axes?
* **H1 / H0**: there is one with fewer than 11 holes / all have 11.
* **Why this class**: three orbits of four planes, nine numbers, three scales do not matter: six free numbers. For one half-turn there are eleven, too many for a complete list.
* **What theory says first.** Every orbit j and axis a has a number m(j, a) of common edges of a face with its image ([Lemma 4 and 5](../../../../proofs/parity.md), PROVED-1). q(a) = orbits with m(j, a) odd; the three q(a) have one parity, and the genus is q(x) + q(y) + q(z) + 1 (mod 4).
  So genus 7, 9 and 11 need q(a) = 0 or 2 on every axis, genus 8 and 10 need 1 or 3. For genus 7 there are 72 edges for 66 pairs, six to spare. Every axis has an orbit with an even m, at least 2, which costs two edges. So all six are used: 60 pairs share one edge, six pairs two, and q = 2 on every axis.
* **Method**: `scan.cpp D2 ggg` with 12 planes. Random planes with this symmetry; from every type six straight steps across a wall. Every new type gets the complete search over all cells, all sides and every genus. Four threads.
* **When the list counts as complete**: a whole pass (six steps from every known type) finds less than one new type in 1,000 steps. Otherwise the share of new types among the last steps and random sets is reported.
* **Pilot before this commit**: 40 s on eight threads without steps: 284,646 types, 44 with a solid, all of genus 11; 82 % of new random sets would still be new types; 1 ms for a search. A second start ran for three minutes and was stopped, nothing of it was read. An enumeration by signs alone ([same page](README.md)) was tried for two minutes and
  dropped: with 8 planes half of its types have no real planes.
* **Positive controls**: the same program with 8 planes, `D2 gg`: 96 types, 6 with a solid (known, nine seeds). With 12 planes: the 16 stored solids with this symmetry ([file](../../reviews/2026-12-22-joint-annealing/families/12-faces-16-solids.txt), another program): the share of their types that the scan finds is its measured completeness.
* **Negative control**: every solid passes both exact checks before it is counted; a damaged copy must fail (the test of E-261226-05).
* **Predictions**: only genus 11 (75 %); a genus of 10 or less (20 %), 7 (3 %); fewer than 20 million types (60 %).
* **Budget**: four threads, at most three hours, 12 core-hours. **Proofs**: none. **Stop rule**: the budget, or two passes in a row below the threshold.
* **Outcomes**: 7 holes: everything stops, `candidate-check`. 8 to 10 holes: new face maps, exact checks, a row in the ledger. Only 11: "no solid with 12 faces and three half-turns with fewer than 11 holes was found", NUMERICAL with the measured completeness, never an exclusion.
* **Scenario move**: none without a solid with 7 holes.
* **Not covered**: solids with one half-turn or none, planes in special position (three through a line, four through a point), other symmetries of order three and more.

## Amendments

### 1. The other half-finished list: 15 faces with a threefold axis and three half-turns (2026-12-27, 03:30, written before its run)

* The scan of 2026-12-25 with the same program ([blocks](../../reviews/2026-12-25-blocks/README.md#rotation-groups), row `D3 vgg`) had 3,663,484 types and no solid when it stopped; 12 % of its last random sets were new. Its state is kept on the laptop. It goes on from there on the four threads that the first scan leaves free, at most 100 minutes, 7 core-hours.
* **Why now**: by [FD15](../../../../proofs/rotations.md) a solid with 15 faces has one half-turn, or an axis of order 3 or 5 with or without half-turns across it. Order 5 is done (all types). With D3 done, what is left is one half-turn and the threefold axis alone.
* **Prediction**: no solid (99 %); less than 1 % of the last random sets new (60 %). **Outcomes and counting** as in the plan; a solid with 15 faces stops everything.
* Beside it, one or two core-minutes each, the other groups with four or more rotations that 12 faces allow (C4, C6, D3, D6): read already, no solid on 1,106, 1, 10,147 and 2 types. The rotations of the tetrahedron were done on 2026-12-23 by one formula.

### 2. Ten faces with one half-turn, all types of planes (2026-12-27, 04:35, written before its run)

* **Why**: with a half-turn and n = 1 or 2 (mod 4) faces an odd number of swapped pairs shares an even number of edges ([parity](../../../../proofs/parity.md)). We know no solid of this kind. All 160 units for 13 faces in E-261226-05 are of this kind; n = 10 is the smallest case with solids at all.
* **Pilots, read already** (NUMERICAL): the walk of E-261226-05 with 10 planes, 2,727 walks in 6.4 core-minutes, 0.2 % of the searches undecided: 423 walks end at one missing pair orbit, none at a solid. With 11 and 12 planes the same walk finds a solid in 1 to 3 of 100 walks.
* **Run**: `scan.cpp`, `C2 ggggg`, 10 planes, compiled with `-DORBITS=5` (new, no other change), 4 threads after the first scan, at most two hours. Complete as in the plan: a whole pass with fewer than one new type in 1,000 steps. **Control**, passed: 8 planes, 285 types, all, four of them with a solid.
* **Outcomes**: complete and no solid: 13 faces with a half-turn go to the end of the queue, the units of thirteen-b are not run, the next plan for 13 has no half-turn. A solid: the walk is blind for this kind and is repaired before more units for 13. Not complete: numbers only.
* **Prediction**: no solid (85 %), complete within two hours (60 %). The scan of amendment 1 comes after this one.
