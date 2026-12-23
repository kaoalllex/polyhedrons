---
id: H-261222-01
title: A closed polyhedron with 15 pairwise adjacent faces exists
date: 2026-12-22
status: open
origin: [I-261222-01]
---

CONJECTURE (S1, genus free). Solids are known with 4, 7, 8, 11, 12, 16 and 24 faces. All these counts leave 0 or 3 after
division by 4, and between 4 and 16 only 15 is missing from that pattern. The rival: no such solid exists.

Evidence so far: 7.6e9 steps with the symmetry D3 ended at one face in two pieces, no hit
([review](../reviews/strategy-review-2026-12-22.md)). NUMERICAL, no weight against existence.

A verified solid proves it. Misses of a random search never refute it.

2026-12-23 (E-261222-02, night 1): no solid in 2.6e10 steps from merged 16-face solids (16 core-hours, valid control at 11 faces); the best runs miss by one face in two pieces.
Since then solids are known for every even number of faces from 8 on (STATUS FD13), so the pattern "0 or 3 after division by 4" is no longer a reason for 15.
2026-12-23 (E-261223-02): 15 faces over two frames or from the planes of the solids with 16 and 18 faces were planned and not run, because 13 faces are already too large for the formulas. No new evidence.

2026-12-23, [E-261223-05](../experiments/E-261223-05-growth-from-plates/CONCLUSION.md): growth of a solid with 11 faces by two planes at once, with its half-turn, gives no solid with 15 faces in five complete cases (UNSAT-SOLVER, one seed). No weight against existence.

2026-12-23, evening ([fresh look](../reviews/2026-12-23-fresh-look/README.md)): growth from 11 faces by two pairs of planes with the half-turn, about 300 s, lowest 2.6; the night above had come closer (1.6). Among odd numbers the remainder 3 after division by 4 still fits everything: 7 and 11 exist, 5 does not, 9 and 13 were not found. A guess, no weight.
