---
id: I-261223-11
title: Planes through one point - almost all planes of the known solids can be moved through one point
date: 2026-12-23
status: parked
origin: [I-261223-10]
---

Call a set of planes a **star** if all points where three of them meet lie in one projective cell of the other planes. Then the star looks like planes through one point O, and only the small picture around O is still open.
If O is at infinity and infinity counts as a plane of the star, the solid has a **prism form**: the planes of the star are nearly parallel to one direction, and only the k other planes are graphs over the base.

**What the known solids show** (exact arithmetic, exploratory):

| Faces | Solids looked at | Prism form with two graphs |
|---|---|---|
| 7 | 20 | 12 |
| 8 | 2 | 2 |
| 10 | 32 | 32 |
| 12, genus 10 | 1 | 1 |
| 11 | 10 | none, and none with three to six graphs |
| 12, families P1 and P2 | 4 | none, and none with three to five graphs |

With infinity left out, the largest star of an 11-face solid has five planes. The solids with 7, 8, 10 and 11 faces all have a star of at least five planes.

**Eleven faces seen from a corner of the convex hull.** The three kinds of corners with equal orders ([I-261223-10](I-261223-10-pillar-form.md)) are one kind. In every step the plane next to the corner passes over it: it leaves the top of the two equal orders, comes back at their end with the other sign, and does the opposite at the third edge.

| Two equal edges | Third edge |
|---|---|
| +-+--++- | +-+-+--+ |
| -+--++-- | -+-+-+-- |
| +--++--+ | +-+-+-+- |

So five planes pass near this corner: the three walls and the two that move. Without the two moving planes six roofs are left, which is the number for nine faces.

**The idea.** Nine faces with two graphs: seven lines in the plane have only 11 arrangements, so the class splits into few cases. The solid is then a film of seven moving lines with two cuts.

**Cheapest test.** The complete lists for seven and eight faces with two graphs as controls and price. A first try without symmetry breaking was slow: seven faces gave 164 solutions in 45 s and were not complete; eight faces were open after 15 s for three of the four arrangements of six lines, the fourth was not run.
**What would kill it**: a price above the class with two equal corners, which also holds the solids with 11 faces.

**First test of the hint for eleven faces.** Six roofs that are left without the two moving planes, with all three orders of one known solid: no solid with nine faces (complete in 4 s, UNSAT-SOLVER, this one pattern only).

2026-12-25: parked with the pillar form: made for nine faces.
