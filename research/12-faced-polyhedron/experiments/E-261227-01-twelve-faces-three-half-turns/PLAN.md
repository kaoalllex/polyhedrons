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
