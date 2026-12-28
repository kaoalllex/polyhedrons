---
id: I-261223-16
title: Core tetrahedron - every known solid with 8 or more faces is built around one tetrahedron of its own planes
date: 2026-12-23
status: tried
origin: [I-261223-13, I-261223-15]
---

Found by a fresh AI session that was asked for an independent look at nine faces ([report](../experiments/E-261223-10-all-arrangements-of-nine-planes/reviewer/fresh-look.md)).

**Core**: four face planes a, b, c, d whose inner sides cut out a tetrahedron T, such that no point of the solid is on the outer side of two of them. Near two opposite edges of T, ab and cd, the solid is only the wedge there.
All other planes cut T, and nearly all of them are **sheets**: they separate the edges ab and cd. As many sheets have the solid on the side of ab (U) as on the side of cd (D):

| Faces | 8 | 10 | 11 | 12 | 16 | 24 |
|---|---|---|---|---|---|---|
| U + D + crossing plane | 2+2+0 | 3+3+0 | 3+3+1 | 4+4+0 | 6+6+0 | 10+10+0 |

**Checked twice**: exactly one core in about 190 stored solids (own programs of that session) and, with the second program [core.py](../experiments/E-261223-10-all-arrangements-of-nine-planes/reviewer/core.py), in both solids with 8 faces, all 32 with 10 and 48 with 11 faces.
**Proved there (PROVED-1 at most)**: such a core needs at least eight faces; the whole even series has one; a union of m convex pieces has genus at most (m - 1)(m - 2)/2, so 13 faces need six pieces and 15 seven.
**Not a general fact**: the Szilassi polyhedron has a core of another kind; a near-miss with nine faces and some near-misses with ten have none. So a solid without a core is not excluded.

**Why it matters**: it points to the shape of the open odd numbers: 13 = 4 + (4 + 4 + 1) and 15 = 4 + (5 + 5 + 1), each with one crossing plane as in the solid with 11 faces. With a, b, c, d as coordinates a sheet is xa + yb = zc + wd with positive coefficients, and only 5 of 16 sign patterns of a, b, c, d can be solid.
**Next step** (needs a plan after the strategy review): 13 faces with a half-turn that exchanges ab with cd and keeps the crossing plane. Gate: the same program must first find the solid with 11 faces without help.
**What would kill it**: the gate fails, or 13 faces of this shape are empty.

2026-12-25: the gate is passed (11 faces from nothing, 2026-12-24); all present programs use these coordinates.

**2026-12-27: three complete solids have no core.** The owner saw in the viewer that all complete solids look like two axe heads with crossed blades, that is, a tetrahedron. For the solids on the site this holds: the largest tetrahedron on the corners of the convex hull fills all of it, also for the two near misses of today; for the three older partial solids it fills 0.58 to 0.77. It is no law:

* Of the [64 solids with 12 faces](../experiments/E-261226-04-annealing-without-filters/results/solids-12.txt) found without filters 61 have exactly one core and **three have none**, on any side of the planes and also not through infinity: lines 11, 39 and 42, three face maps, 10 holes each ([`shape.py`](../reviews/2026-12-27-outer-shape/shape.py); the core is read from the cells alone, the solids passed both exact checks in E-261226-04).
* These three have six hull corners: two axe heads and a third wedge through both.
* The hull itself is a poor mark: 13 solids with a core have six hull corners too, and when the planes of one solid move, the share of the tetrahedron goes from 0.39 to 0.95. The core does not depend on that.
* What follows for 15 faces: [I-261227-12](I-261227-12-starts-without-a-core.md).
