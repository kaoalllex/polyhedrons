# E-261227-01: conclusion

* **Result (NUMERICAL)**: with 12 pairwise adjacent faces and three half-turns there are, in a nearly complete list of all types of planes, only the two known solids P1 and P2 (by fransys-code, 2026), both with 11 holes. With 10 faces no type of planes with a half-turn carries a solid, with 15 faces none found so far with a threefold axis and three half-turns.
* **Runs**: `scan.cpp` on the laptop, four threads, in the night to 2026-12-27. Logs, and the planes of all types with a solid: [`results/`](results/).

| Planes, symmetry | Types of planes | New types at the end | Types with a solid |
|---|---|---|---|
| 12, three half-turns (`D2 ggg`), 3 h | 7,772,590 | 22,983 in the last whole pass, 46 million steps (0.05 %) | 759 |
| 10, one half-turn (`C2 ggggg`), 40 min, ended by hand | 3,290,937 | 26,269 in the last 30.8 million steps, more than a whole pass (0.09 %) | 0 |
| 5, 6, 7, 8, 9, one half-turn, seconds | 1, 1, 7, 285, 8,122 | none; 9 planes: 10 in the last pass (0.02 %) | 0, 0, 1, 4, 0 |
| 12, `C4`, `C6`, `D3`, `D6`, seconds to one minute | 1,106, 1, 10,147, 2 | 0 to 2 in the last pass, `D3` 109 (0.2 %) | 0 |
| 15, a threefold axis and three half-turns (`D3 vgg`), 100 min after the 5.3 core-hours of 2026-12-25 | 7,715,353 | 0.8 % of the last 5.4 million steps, 1.2 % of the last random sets | 0 |

* **The solids**: 1,254 on the 759 types, V 64, E 96, all of genus 11. Every one of these types carries P2 exactly once, and 495 of them also P1. Two face maps by a canonical code of the map, equal to those of the published coordinates.
* **Types and arrangements**: a type of the list is an arrangement together with an order of its three axes, so nearly every arrangement counts six times. The 759 types are **127 different arrangements** up to mirror images and projective maps ([`names.cpp`](../../reviews/2026-12-27-night/names.cpp)), 83 with both solids and 44 with P2 only.
* **Known before**: the author of P1 and P2 [reports](https://github.com/fransys-code/math-computations/tree/main/face-neighborly-polyhedra) that the planes of P1 also carry P2 and that 175 types near them carry nothing of lower genus (CLAIMED; that count includes the place of the plane at infinity). New here is the nearly complete list.
* **Controls**: 8 planes with three half-turns, 96 types, 6 with a solid, three seeds. All 16 types of the older search were in the list (`CHECK`). All 1,254 solids pass both exact checks, 126 copies without one cell fail (EXACT for each solid).
* **Prediction vs outcome**: only genus 11 (75 %), yes. Fewer than 20 million types (60 %), yes. 10 faces: no solid (85 %), yes; complete within two hours (60 %), yes. 15 faces: no solid (99 %), yes; under 1 % of the last random sets new (60 %), no, 1.2 %, so this list is good but not complete.
* **What may be claimed**: the table with its label. So a solid with 12 faces and fewer than 11 holes has at most one half-turn, up to the few types that the scan can have missed. Left for a symmetric solid with 15 faces: one half-turn, or a threefold axis alone (order 5 is done).
* **What may NOT be claimed**: a theorem, or an exclusion of 7 holes. Not covered: planes in special position, one half-turn or none with 12 faces.
* **Consequence for 13 faces**: solids with a half-turn exist for 4, 7, 8, 11, 12 and 16 faces, for 5, 6, 9 and 10 there are none, so n = 0 or 3 (mod 4) looks like a rule ([I-261222-03](../../ideas/I-261222-03-second-parity-invariant.md)). As registered, the units for 13 faces with a half-turn in [E-261226-05](../E-261226-05-walks-in-the-hub/CONCLUSION.md) are not run.
* **Verdict**: FOUNDATION for the symmetry classes of 12 and 10 faces; genus 7 with three half-turns closed for planning.
* **Next step**: [E-261227-03](../E-261227-03-threefold-axis-all-types/PLAN.md), the same for a threefold axis with 12 faces.
* **Rows updated**: STATUS 3cp, ROADMAP items 8, 9, 15 and 17, I-261222-03, H-261223-02, experiment-log (2026-12-27).
