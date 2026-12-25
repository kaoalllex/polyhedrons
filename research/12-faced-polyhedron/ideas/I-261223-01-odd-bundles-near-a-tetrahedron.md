---
id: I-261223-01
title: An odd number of faces near a tetrahedron, class by class
date: 2026-12-23
status: tried
origin: [E-261222-04, I-261222-05]
---

The rule for even n replaces the four faces of a tetrahedron by bundles of nearly equal planes. An odd n needs an odd bundle, and there some
sheet must be hidden in a part of the face ([parity](../experiments/E-261222-04-the-rule/README.md#odd-numbers-of-faces-exploratory)). With the lines of the rule the sizes (3, 2, 2, 2)
give nine faces, 35 of 36 pairs, and one face in three pieces. Other lines may join the pieces.

Why it might help: in all solids found near a tetrahedron the inside is empty. Then the side on which a sheet leans does not matter, only the
order in which the lines cross the six edge lines. So the combinatorial types for a given size are finitely many, far fewer than for nine free planes, and a SAT solver decides one in about 40 ms.

Cheapest test: (2, 2, 2, 2) completely as the control, then all types of (3, 2, 2, 2). A hit is a solid with nine faces; none would be a list of
UNSAT-SOLVER answers for the types seen, no exclusion of nine faces.

2026-12-23, prototype of one formula for a whole class (exploratory, UNSAT-SOLVER at most, not pre-registered): in the limit of thin bundles a determinant of four planes does not change when a plane that is alone in its bundle there is replaced by another one of
the bundle. With one variable for all such determinants and the five signs of the tetrahedron fixed, (2, 2, 2, 2) is complete in 17 s with 12 sign solutions, with only 26 unknown signs; (3, 2, 2, 2) has 46 and was stopped, still open, after less than 2 min.
[Review by Codex](../experiments/E-261223-03-thirteen-faces-threefold/reviewer/report.md): the rule for the signs holds for generic bundles (B1); naming the sheets by their order at a corner loses cases if a rotation is demanded (B2); no parity argument excludes odd n (B3).
The sizes (n - 3, 1, 1, 1) are no special class: a projective map brings every solid there, so (6, 1, 1, 1) is the whole question of nine faces (B3). Special are sizes without a 1: for 9 faces only (3, 2, 2, 2), for 13 faces with a rotation by 120 degrees (4, 3, 3, 3) and (7, 2, 2, 2).

2026-12-23, [E-261223-04](../experiments/E-261223-04-odd-bundles/CONCLUSION.md): (3, 2, 2, 2) is complete without a solution (37 min, UNSAT-SOLVER). With an empty inside all known solids have as many outer as inner sheets in every bundle, so odd bundles belong to tetrahedra with a solid inside, see [I-261223-09](I-261223-09-nine-faces-between-eight-and-ten.md).

2026-12-25: closed as an idea; what is left is the hypothesis [H-261223-03](../hypotheses/H-261223-03-odd-bundle-near-a-tetrahedron.md) for 13 and more faces.
