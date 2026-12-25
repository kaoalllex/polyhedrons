---
id: I-261223-14
title: Few convex pieces - every known solid is a union of a few small convex pieces of its own half-spaces
date: 2026-12-23
status: tried
origin: [I-261223-12, I-261223-13]
---

Every face plane has the solid on one side, so a solid is a monotone formula in its half-spaces: it is the union of some convex pieces, and each piece is cut out by some of its own face planes. The question is how many pieces are needed.

**The least number of pieces** (exact arithmetic, smallest cover, exploratory):

| Faces | Solids looked at | Pieces | Planes of a piece |
|---|---|---|---|
| 7, Szilassi | 40 positions | 3 | 4, 4, 5 |
| 8 | both | 4 | 4 each |
| 10 | 32 | 6 to 8 | 4 or 5 |
| 11 | 10 | 9 to 11 | 4 or 5 |
| 12, families P1 and P2 | 3 | 10 to 12 | 4 or 5 |
| 12, genus 10 | 1 | 11 | 4 to 6 |

* **Both solids with eight faces are the union of four tetrahedra.** Take a tetrahedron with the planes a, e, f, g and cut off each of its four corners by a new plane. The four cut corners are the pieces adef, aceg, abfg and efgh; they are so large that they overlap. The two solids have the same formula and differ only in the position of the planes.
* **The Szilassi polyhedron** is abcg + adfg + abefg: three pieces that all contain the wedge of the planes a and g.
* One solid with ten faces is the union of six tetrahedra, abeg + acdg + aefi + cghi + egij + abgh, one with twelve faces the union of ten.

**Idea 1, a random search that moves pieces.** The old search moves planes and turns single cells on and off. A move of one plane in one piece changes many cells at once and keeps the solid sensible. First tests at eight faces: about 68 solids per core-minute against 0.75 of the old annealing, 12 of 12 passed both exact checks and both known maps occurred. It needs many more pieces than the least number (about 48), few pieces get stuck.
At ten and eleven faces **no gain was seen**: none in about 16 and 25 core-minutes; the old annealing needs about 111 core-minutes for a solid with 11 faces.

**Idea 2, a complete search with given pieces.** If the formula is given, one SAT call looks at all positions of the planes: eight faces with the four tetrahedra are complete in 1 s. Of the 55 systems of four tetrahedra with eight planes exactly one has a solid, of the 19 systems of three pieces with seven planes too. For nine faces there are only 975 systems of five tetrahedra.
Next: [E-261223-09](../experiments/E-261223-09-nine-faces-from-few-pieces/README.md).
Result (2026-12-23): 561 of the 975 systems are empty, 414 stayed open after 45 s, no solid with nine faces.
**What would kill it**: a price of more than a night for the 975 systems.

2026-12-25: closed. The random search with pieces gave no gain, and the open systems of five tetrahedra are covered by the complete list of nine planes (E-261223-10).
