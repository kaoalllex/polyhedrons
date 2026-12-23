---
id: I-261223-01
title: An odd number of faces near a tetrahedron, class by class
date: 2026-12-23
status: open
origin: [E-261222-04, I-261222-05]
---

The rule for even n replaces the four faces of a tetrahedron by bundles of nearly equal planes. An odd n needs an odd bundle, and there some
sheet must be hidden in a part of the face ([parity](../experiments/E-261222-04-the-rule/README.md#odd-numbers-of-faces-exploratory)). With the lines of the rule the sizes (3, 2, 2, 2)
give nine faces, 35 of 36 pairs, and one face in three pieces. Other lines may join the pieces.

Why it might help: in all solids found near a tetrahedron the inside is empty. Then the side on which a sheet leans does not matter, only the
order in which the lines cross the six edge lines. So the combinatorial types for a given size are finitely many, far fewer than for nine free planes, and a SAT solver decides one in about 40 ms.

Cheapest test: (2, 2, 2, 2) completely as the control, then all types of (3, 2, 2, 2). A hit is a solid with nine faces; none would be a list of
UNSAT-SOLVER answers for the types seen, no exclusion of nine faces.
