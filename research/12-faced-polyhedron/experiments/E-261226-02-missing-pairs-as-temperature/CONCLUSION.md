# E-261226-02: conclusion

* **Result**: the gate is passed. Walks from random planes, led by the number of missing pairs, found **17 solids with 11 faces in 300 core-minutes** (15 needed), without reading a known solid. NUMERICAL as a rate; every solid is EXACT.
* **Runs**: 2026-12-26, 16:05 to 16:55, laptop, 6 shards, commit 646b8c4d, 5.0 core-hours. 30 of 30 units, none lost ([records](results/)). Two AI sessions with one process each ran beside it.

| Weight of a point off balance | Core-minutes | Walks | Solids | Walks that end at 1 / 2 / 3 or more missing orbits |
|---|---|---|---|---|
| 0 | 150 | 1,536 | 6 | 163 / 979 / 388 |
| 0.1 | 150 | 1,854 | 11 | 282 / 1,275 / 286 |

* **Controls**: `run.sh test` passed before the start (8 faces from random planes, 11 faces from known solids with 3 changed signs, both sanitized; hits without one cell are refused). All 17 solids pass both exact checks (V 50, E 75, genus 8).
* **Prediction vs outcome**: at least one solid (45 %), yes; the gate (12 %), yes. I had expected less.
* **The solids are known**: compared in exact arithmetic, they lie on 7 of the 12 known types of planes, none outside the list. The search did not know the list, so this is a hint from another side that it is complete or nearly so for solids with a half-turn. No proof.
* **How sure is the rate**: 17 hits stand for 10 to 27 (95 %), so the true rate may lie on either side of the gate. The balance helps perhaps (11 against 6), which can be chance.
* **Price**: one solid in 18 core-minutes. The annealing of planes and cells together (2026-12-22), also from random planes, needed about [111](../../ideas/I-261223-17-repair-plane.md). The gluing search needs about two, but it is told which solids to lay over each other. One walk in 200 succeeds; most stay at two missing orbits.
* **What may NOT be claimed**: anything about 15 faces; that the method works at larger n; that no other type with 11 faces exists.
* **Verdict**: PROMISING, as a method.
* **Next step**: as registered, a plan for 15 faces that starts at glued solids. Random planes are no start there: six walks of 50 s ended at 10 to 16 missing orbits, and most searches hit the limit of 5,000 nodes (exploratory). It needs its own control first: 12 faces, or 11 faces from glued starts, faster than here.
* **Rows updated**: STATUS 3cm, ROADMAP, I-261226-02, experiment-log (2026-12-26).
