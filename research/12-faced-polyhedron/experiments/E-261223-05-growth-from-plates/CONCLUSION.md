# E-261223-05: conclusion

* **Result**: no growth from a solid with 11 faces, neither by one plane to 13 faces nor by two planes at once to 15 faces, in all 15 cases that were tried. Every formula is complete without a solution (UNSAT-SOLVER, no proofs, planning only).
* **Runs**: 2026-12-23, laptop, 7 processes, 1.92 core-hours in the manifests, commits 968164d3 (step 1, 11:50 to 11:54) and 1adecaf0 (step 2, 11:59 to 12:34; the manifests name the commit of the first start only). All 22 units ended by themselves ([records](results)).

| Step | Start | Cases | Outcome | Time per case |
|---|---|---|---|---|
| one plane becomes three, control | 8 faces | 3 | 3 solids with 10 faces, both exact checks passed | 21 to 28 s |
| one plane becomes three | 11 faces, every plane of every plate of four seeds | 10 | no solution | 82 to 180 s |
| two planes become three each, half-turn kept, control | 8 faces, all four pairs of planes that the half-turn exchanges | 4 | 2 with a solution for 12 faces (signs and cells, not turned into planes) | 164 to 201 s |
| two planes become three each, half-turn kept | 11 faces, all five pairs, plates (4, 9) and (5, 8) | 5 | no solution | 12 to 20 min |

* **Controls**: passed in both steps.
* **Prediction vs outcome**: P1 yes. P2 yes, all ten cases complete. P3 (13 faces) no. P4 yes. P5 yes, 19 and 12 min. P6 (15 faces) no.
* **Why 13 was the wrong aim**: V/2 = n (mod 2) for every solid ([parity](../../../../proofs/parity.md), Lemma 1). The growth step of the rule adds 2n vertices; from 11 faces and 50 vertices it would lead to 72 vertices with 13 faces, which is impossible, and two steps to 98 vertices with 15 faces, which is allowed.
  This concerns steps of that kind only, the formulas left the number of vertices free.
* **What may be claimed**: the table with its labels. Solids with 11 faces and thin plates exist (EXACT, four [seeds](seeds) and one with a half-turn); their face maps were known.
* **What may NOT be claimed**: anything about the existence of 13 or 15 faces. Kept were all determinants with at most one new sheet and all thick cells of these seeds; other positions, other planes for the step to 13 and pairs without symmetry were not tried.
* **Verdict**: LOW-YIELD@1.9 core-h, growth from plates closed for planning. No night for the remaining planes and positions: a plate alone does not make a solid grow. In the solids that grow all planes lie in bundles of at least two; here seven of eleven planes have no partner.
* **Next step**: [E-261223-06](../E-261223-06-nine-between-eight-and-ten/README.md), nine faces between the known solids with eight and ten.
* **Rows updated**: STATUS 3ce, ROADMAP, H-261223-02, H-261222-01, I-261223-08, experiment-log (2026-12-23).
