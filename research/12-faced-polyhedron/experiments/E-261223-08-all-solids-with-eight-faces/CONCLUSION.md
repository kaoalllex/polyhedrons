# E-261223-08: conclusion

* **Result**: there are **exactly two** solids with eight pairwise adjacent faces, whatever the genus, and exactly one with seven. Two solids count as one if their planes form the same arrangement and the same cells are solid.

| Planes | Simple arrangements | With a solid | Solids |
|---|---|---|---|
| 7 | 11 | 1 | 1: the Szilassi polyhedron, 14 vertices, genus 1 |
| 8 | 2,628 | 2 (numbers 2063 and 2132) | 2: the two known maps `ade05f28d370` and `12e73a91af86`, 24 vertices, genus 3 |

* **Runs**: 2026-12-23, 14:57 to 15:17, laptop, 6 processes, 1.92 core-hours in the manifests, commit 4c9c0683. All 220 chunks ended by themselves, about 2.6 s for one arrangement of eight planes ([records](results)).
* **Controls**: the numbers of arrangements agree with the published ones (11 and 2,628). An independent routine found the plane at infinity again for all three solutions. The two solids with eight faces from E-261223-07 have integer planes that pass both exact checks; their planes have the types 2132 and 2063, and the formula of each type has this solid as its only solution.
* **Prediction vs outcome**: P1 yes. P2 yes, only the two known maps. P3 yes, two arrangements.
* **What may be claimed**: the two solids and the Szilassi polyhedron exist (EXACT). That there is no other one: UNSAT-SOLVER, complete for S1 with seven and eight faces in every genus if the [argument](README.md#why-every-solid-is-found) is right (PROVED-1 at most, no human reader).
* **What may NOT be claimed**: a theorem. There are no checked proofs for the 2,636 empty formulas and for "no second solid" in the other three, and the program was not checked by a second one.
* **Verdict**: the list is complete for planning. With checked proofs it would be a clean statement for a note: about 2,640 formulas of 3 s, at the owner's word.
* **What it gives for nine faces**: the two arrangements are the only possible "seeds" of eight planes ([I-261223-13](../../ideas/I-261223-13-seed-of-eight-planes.md)); one more plane can be added in 34,914 and 34,992 ways, 8,439 and 8,434 different arrangements. A single arrangement of nine planes takes about 40 s with the same formula, so all 9.3 million of them would take about 100,000 core-hours.
* **Rows updated**: STATUS 3cg, ROADMAP, H-261123-01, I-261223-12, I-261223-13, `paper/OUTLINE.md`, experiment-log (2026-12-23).
