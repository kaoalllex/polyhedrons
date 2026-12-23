# E-261223-03: conclusion

* **Result**: no solid with 13 pairwise adjacent faces and a rotation by 120 degrees, and no night for this search: the control of stage 3 missed its threshold.
* **Runs**: 2026-12-23, laptop, 8 processes; 7.2 core-hours in the manifests (pilot 3.9, stage 3 3.3), about 1.7 core-hours of formulas in stage 2 without a manifest, sizing about 2 core-hours ([log](results/stage3-sizing.log)). Stage 3 ran from 11:04 to 11:29 at commit bd9ee3da
  (the manifests name the commit of their first start only). All eight processes ended by themselves, nothing was lost.
* **Stage 3**, annealing and formulas in turn ([records](results), one core each for 8 and 10 faces, three each for 11 and 13):

| Faces | Annealing | Formulas | States | Solved | Turns with a solid from formulas | From annealing |
|---|---|---|---|---|---|---|
| 8, no symmetry | 8.0 min | 16.6 min | 394 | 42 | 24 of 32 | 6 of 32 |
| 10, no symmetry | 22.0 min | 2.7 min | 27 | 0 (1 open) | 0 of 11 | 0 of 11 |
| 11, half-turn | 58.9 min | 16.0 min | 1,094 | 1 | 1 of 60 | 1 of 60 |
| 13, 120 degrees | 49.8 min | 24.6 min | 493 | 0 | 0 of 7 | 0 of 7 |

* **Controls**: 8 faces: 24 turns (at least 8 asked), but 1.44 turns per core-minute of formulas against 0.75 of annealing, a factor of 1.9 where 3 was asked: **not passed**. A turn counts at most once and the formulas often solved several states of a turn (42 states in 24 turns); the rule stays as it was written.
  Negative control passed; every solution that became planes passed both exact checks.
* **Prediction vs outcome**: P1, P2, P6 yes. P3, P4, P7 (solids with 13 or 12 faces) none. P5 yes in both lanes. P8 (control of stage 3, 0.9) **no**. P9: at 11 faces yes, the first solid from random starts by a formula; at 10 and 13 none.
* **What may be claimed**: formulas around near-misses find solids from random starts at 8 and 11 faces (known face maps); about twice as fast as annealing at 8 faces (NUMERICAL, one run). Two near-misses with 13 faces are EXACT.
* **What may NOT be claimed**: anything about the existence of 13 faces; that the method is better at 11 faces (one solid against one).
* **By-product**: the two face maps that the random search finds at 8 faces are exactly the two of the complete class (2, 2, 2, 2) near a tetrahedron ([E-261223-04](../E-261223-04-odd-bundles/README.md)).
* **Verdict**: LOW-YIELD@7 core-h for 13 faces with this symmetry; the combined search is no reason for a night.
* **Next step**: [E-261223-05](../E-261223-05-growth-from-plates/README.md), growth from solids with 11 faces that have thin plates.
* **Rows updated**: STATUS 3cc, ROADMAP (this row, E-261223-04, E-261223-05), I-261223-07, I-261223-08, H-261223-02, experiment-log (2026-12-23).
