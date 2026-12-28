---
id: H-261228-01
title: A solid with pairwise adjacent faces has no corner at which all three edges are concave
date: 2026-12-28
status: open
origin: [I-261228-01]
---

CONJECTURE (S1, genus free), called law 1. The rival: such corners exist and are only rare.

**Evidence** (NUMERICAL, [page](../reviews/strategy-review-2026-12-28-checks/README.md#two-laws-of-all-known-solids)): none in 751 stored solids with 7 to 32 faces; they belong to few families, more than half have 16 faces. It is no property of nearly complete solids: of 142 states with 15 faces and two missing orbits of pairs 31 have such a corner, of 114 with one missing orbit none. A [second census](../reviews/2026-12-28-three-claims/README.md) by another program, 1,117 records with 462 face maps, finds none either.

**Law 2**, for solids with a half-turn: an edge that crosses the axis is convex exactly if it ends where its line enters the inner side of the end plane; the two outermost pairs may also be convex and leave. No exception in 920 codes. Its concave half follows from law 1 (PROVED-1): three faces meet at every corner, so near it the solid is one of xyz, x(y ∨ z), x ∨ yz, x ∨ y ∨ z in the inner sides x, y, z of the three planes. A concave edge of x and y that ends by entering z is only possible in x ∨ y ∨ z.

**The same in one sentence**: a convex edge that leaves is only possible in xyz. So law 2 says that an edge on the axis never ends at a corner whose three edges are of one kind, except a convex one at the two outermost pairs.

**What would move it**: one solid with such a corner refutes it. A proof must use nearly all pairs. As a clause it shortens every search for a new number of faces.
