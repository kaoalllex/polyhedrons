---
id: I-261223-09
title: Nine faces between eight and ten - the same tetrahedron with the sides of all sheets given
date: 2026-12-23
status: tried
origin: [E-261223-04, I-261223-05, I-261223-01]
---

Every face plane has the solid on one side only. Near a tetrahedron this makes a sheet an outer or an inner one. Seen near a tetrahedron with a solid inside, all known solids with 7, 8 and 10 faces follow one pattern: in every bundle there are as many outer as inner sheets, or one outer sheet more
([table](../experiments/E-261223-04-odd-bundles/CONCLUSION.md#what-the-solids-show-exploratory)).

| Faces | Bundles, outer + inner |
|---|---|
| 7 | 2+2, 1+0, 1+0, 1+0 |
| 8 | 2+2, 1+1, 1+0, 1+0; 3+2, 1+0, 1+0, 1+0 |
| 9 | not known; between its neighbours: A 2+2, 1+1, 1+1, 1+0; B 2+2, 2+1, 1+0, 1+0; C 3+2, 1+1, 1+0, 1+0; D 3+3, 1+0, 1+0, 1+0 |
| 10 | 2+2, 2+1, 1+1, 1+0; 2+2, 2+2, 1+0, 1+0; 3+3, 1+1, 1+0, 1+0; 4+3, 1+0, 1+0, 1+0 |

**The idea.** One formula for each case, with the sides of all sheets and the solid inside given. The sides cut the search: seven faces as 2+2, 1+0, 1+0, 1+0 are complete in 9 s.

**Why the last case is more than a special class.** Take a corner of the convex hull of any solid. A projective map makes its three planes the three single faces and brings all other planes close to the fourth face, and near this corner the inside is solid
([Codex, B3 and C1](../experiments/E-261223-03-thirteen-faces-threefold/reviewer/report.md), PROVED-1 at most, one reader). So (6, 1, 1, 1) with all splits of the six sheets into outer and inner ones is the whole question of nine faces, and (5, 1, 1, 1) is the list of all solids with eight.

**Cheapest test.** The complete list for eight faces as a control and as a price, then A, B, C for nine faces. **What would kill it**: a price of more than a few laptop nights for A, B and C together.

**Tried**: [E-261223-06](../experiments/E-261223-06-nine-between-eight-and-ten/CONCLUSION.md). A is empty, two patterns of B are empty, C is open. Case D goes on as the pillar form ([I-261223-10](I-261223-10-pillar-form.md)).
