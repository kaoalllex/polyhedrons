---
id: I-261223-08
title: Solids with 11 faces that have thin plates - a seed for larger odd numbers
date: 2026-12-23
status: tried
origin: [H-261223-03, E-261222-04, E-261223-03]
---

Call two face planes of a solid a **plate** if no vertex of the solid lies between them (apart from the vertices on the two planes; the planes may be turned). In the solids of the rule for even n exactly the neighbouring planes of a bundle are plates, and such solids grow: one plane of a plate becomes three. The registered
solid with 11 faces has no plate, and nothing grew from it ([list](../experiments/E-261222-04-the-rule/README.md#odd-numbers-of-faces-exploratory)).

**Seen on 2026-12-23** (exploratory): in the registered solid the planes 4 and 9, and 5 and 8, are separated by one single vertex. A walk through its family without the half-turn (option WALK of `an19.cpp`, group C1, started from the 16 stored solids with a shake of 1e-4, 6 runs of 40 s) saves 4,647 states:
the same ten face maps as with the symmetry, but in 1,426 states there is a plate and in 132 there are two. Four of the ten face maps have such a position; one position of each passes both exact checks ([files](../experiments/E-261223-05-growth-from-plates/seeds)).

**Why it might help.** Every plane of an eight-face solid can become three (8 of 8 formulas have solutions, some checked exactly). If an 11-face solid grows once, it has bundles, and more steps to 15, 17, ... may follow as in the rule.

**Cheapest test**: [E-261223-05](../experiments/E-261223-05-growth-from-plates/README.md), the planes of the plates first. **What would kill it**: complete formulas without a solution for all planes of the four seeds; other positions of the same face maps would still be left.

2026-12-23, result ([E-261223-05](../experiments/E-261223-05-growth-from-plates/CONCLUSION.md)): no growth to 13 faces from the planes of the plates, and none to 15 faces from any pair of planes that the half-turn exchanges (15 complete formulas, UNSAT-SOLVER). A plate alone is not enough.
