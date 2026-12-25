---
id: I-261223-10
title: The pillar form - every solid seen from a corner of its convex hull, and a class with two equal corners
date: 2026-12-23
status: parked
origin: [E-261223-04, I-261223-09]
---

Take a corner v of the convex hull. Exactly three face planes pass through it, and the solid fills one octant there. Send v to infinity: the three planes become the walls of a triangular pillar, and the other k = n - 3 planes lie over the triangle like roofs.
**Every solid has this form**, so for each n it is one question and not a special class (argument read step by step by [Codex](../experiments/E-261223-07-nine-faces-equal-corners/reviewer/report.md), PROVED-1 at most).

**What to write down.** Along each of the three edges of the pillar the k planes come in an order. A plane is outer (+) if it has the solid on the side of v, inner (-) otherwise. The three orders and the signs give a short word for every hull corner.

**What the known solids show** (exact arithmetic, all hull corners, exploratory):

| Faces | Solids looked at | Outer + inner | Same order at two edges, from some hull corner |
|---|---|---|---|
| 7 | 40 | 2+2 | all |
| 8 | 2 | 3+2 | all |
| 10 | 32 | 4+3 | all |
| 11 | 54, not all different | 4+4 or 3+5 | all |
| 12, genus 10 | 1 | 5+4 | yes |
| 12, families P1 and P2 | 16 | 4+5 | none |
| 16, genus 21 | 1 | 7+6 | no |

In the solids of the even series with 8, 10 and 12 faces outer and inner planes alternate along all three edges.

**Two equal corners.** Equal orders at two edges mean: in the plane of the face between them, no two of the other planes cross inside the angle of this face at v. All known solids with up to 11 faces have such a corner. So the class is a good first place for nine faces, and it is far cheaper: one word instead of two orders.

**Faster sums** (eight faces, same answers each time):

| Change | Effect |
|---|---|
| Crossing a plane towards its solid side never leaves the solid, also for sign vectors that do not occur (Codex) | 1.3 to 2.4 times |
| The three corners can be exchanged | 1.5 times |
| Two equal corners: a reflection exchanges them | 1.5 times |
| Two equal corners instead of all solids, split 3+2 | 164 s; all solids were still open after 35 min (without the first two lines). A smaller question |
| Kissat instead of CaDiCaL; a solver built for this processor and this task | none; 4 to 5 % |
| Splitting by the next corners of the convex hull; plane at infinity next to a facet; no plane at infinity | none or slower |
| Conditions "each face is one piece" built into the solver | at most 1.1 to 2.3 times if they were all known from the start; the ones that other cases needed do not help |

**Cheapest test**: nine faces with two equal corners, all splits, after the lists for seven and eight faces as controls. **What would kill it**: a price of more than a few laptop nights.

**A corrected count.** For the 32 solids with ten faces a first count with rounding gave 158 corners on the convex hull; the review and the exact count both give 128. The table above uses the exact count.

2026-12-25: parked. It was made for nine faces, which are decided now; for 13 and 15 faces the core coordinates of [I-261223-16](I-261223-16-core-tetrahedron.md) are cheaper.
