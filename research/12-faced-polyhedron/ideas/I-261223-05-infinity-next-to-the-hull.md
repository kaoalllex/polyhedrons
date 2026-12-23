---
id: I-261223-05
title: Put the plane at infinity next to a facet of the convex hull
date: 2026-12-23
status: tried
origin: [E-261223-01]
---

A projective map moves the plane at infinity close to a facet of the convex hull of a solid without changing the solid. Then the corners of this facet are the last points on their lines, which
gives 18 equalities between signs of determinants for each corner. Nine types of facets cover all solids ([list](../experiments/E-261223-01-nine-faces-one-formula/explore/README.md)).

Tried on 2026-12-23 (exploratory, UNSAT-SOLVER at most): seven faces without any symmetry are decided in seconds, eight faces are not finished after 1,000 s for each of four types.

Left: every known solid with 8, 10, 11, 12, 16 or 24 faces has a tetrahedron as convex hull, all four facets of type 4, and no supporting face plane. A search for 9, 13 or 15 faces can demand this. It would find solids, and a
negative answer would hold for this class only.

2026-12-23, a simpler normal form by Codex ([report](../experiments/E-261223-03-thirteen-faces-threefold/reviewer/report.md), B3 and C1; not checked by a second reader): take a corner of the convex hull. A projective map makes its three planes three faces of a tetrahedron and brings all other
planes close to the fourth face, and at this corner exactly one octant is solid. For nine faces 170 signs stay unknown. With seven faces the extra condition cut the first solution from 64,329 to 13,283 conflicts; nine faces stayed open after 10 s.
