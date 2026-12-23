# Five and six pairwise adjacent faces do not exist

**Statement** (PROVED-1, [what this means](README.md#how-sure-is-this): one written argument by an AI session, read and accepted by a second AI system (Codex, gpt-6.3-astra), by no person, plus the exact computation of [`planes56.py`](../research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing/planes56.py)). No closed polyhedral surface
of the kind S1 (embedded, planar simple faces, exactly three faces at every vertex, no straight angles, every two faces share at least one
edge) has 5 or 6 faces. So the numbers 5 and 6 are excluded in the spectrum problem.

It follows from a known statement. With 5 or 6 faces and every two adjacent, a surface has at least 10 or 15 edges, but a sphere with three
faces at every vertex has 3 (n - 2) = 9 or 12. So the surface would have a hole, and then it needs at least 7 faces. The README of
[fransys-code/math-theorems, `six-faces`](https://github.com/fransys-code/math-theorems/tree/main/six-faces) names Stewart (1980), Szilassi (1983, 1986) and Gruenbaum (1999) as sources (not read here) and gives a hand proof
for every closed surface in at most six planes (CLAIMED, not checked line by line here). The argument below does not use it.

## Argument

1. **The planes are different and in general position.** If the three planes at a vertex were not independent, two of its edges would lie on
   one line through the vertex, so they would overlap or form a straight angle. Hence the planes at a vertex are independent, two
   adjacent faces lie in different planes, and n pairwise adjacent faces lie in n planes. A small move of the planes keeps the surface
   embedded with the same edges, so we may assume that every three planes meet in one point and no four do.
2. **The solid is a union of bounded cells.** The surface bounds a bounded region, and its boundary lies in the planes. At every
   point where three planes meet, the surface is one disc or absent. The program asks only this, which is weaker than "three
   faces at every vertex", so it loses no solid.
3. **Finitely many cases.** The cells and their contacts depend only on the type of the arrangement. Together with the plane at infinity,
   n planes form a simple arrangement of n + 1 planes in projective 3-space. There is one type for 6 planes and there are 11 for 7
   (by duality of oriented matroids: 6 points on a line, and the 11 simple arrangements of 7 lines in the projective plane, OEIS A006248).
   The program draws random planes until it has seen that many types. It tells them apart by a quantity that is equal for equal types, so
   it cannot count one type twice. Then it sends every plane of every type to infinity and tries all unions of bounded cells: 2^4 for
   five planes, 2^10 for six.

## Result

| Planes | Arrangements | Surfaces | Pairs of planes with a common edge | Surfaces with exactly n faces |
|---|---|---|---|---|
| 5 | 6 | 60 | at most 9 of 10 | at most 9 of 10 pairs of faces adjacent |
| 6 | 77 | 22792 | all 15 possible, then at least 8 faces | at most 12 of 15 pairs of faces adjacent |

Controls: four planes give the tetrahedron, 6 of 6 pairs; the seven planes of the Szilassi polyhedron, moved a little, give 60852
surfaces, among them one with 7 faces and 21 of 21 pairs. A first version of the program with another construction of the cells (by
coordinates and rays instead of signs) gave the same numbers.

## Limits

* The number 11 is taken from the literature. Cross-check: the 6 and 77 arrangements are of 1 and 43 different types, the same numbers
  that the site of fransys-code gives for five and six planes.
* One author (an AI session) wrote the argument and both programs. The search is not a pre-registered experiment.
* Nothing is said about surfaces with more than three faces at a vertex. There the planes cannot be moved freely.
