---
id: I-261226-05
title: Two halves - the even rule is two sets of planes that do not know of each other, and one cell
date: 2026-12-26
status: parked
origin: [L:mizhaev2026c, E-261222-04, I-261223-16]
---

**One line**: the outside of every solid of the even rule is the union of two regions, one made by the planes of the bundles 1 and 4 alone, the other by the bundles 2 and 3 alone. Only one cell, the one inside all planes, breaks this. So look for such a half with an odd number of planes.

**Seen** ([`union.py`](../reviews/2026-12-26-judgement/union.py), NUMERICAL): exactly one cell does not fit in all eight solids of the rule looked at, with 8 to 16 faces and 93 to 697 cells; with the bundles paired in another way 29 to 133 do not fit. The idea came from R. Mizhaev's solid with 12 faces and genus 8, a union of two hexahedra; the program finds its two halves, too.
The known solids with 11 faces split best as 4 + 7 planes, but 7 to 13 cells do not fit; the new solid with 12 faces and genus 8 as 4 + 8 with 13. So they are of another kind, and this may be why nothing grew from them.

**Why it matters**: in the rule the halves can be exchanged freely (sizes p + q and r + s, all even). One half with an odd number of planes that fits to the half of 2 + 2 planes would give odd n, probably without end. With 5 planes it would give 9 faces, which do not exist (complete search); with 7 planes 11 faces, and none of the 12 known types is of this form. The first open case is 9 + 4 = 13. Near a tetrahedron some odd sizes were already searched with formulas ([I-261223-01](I-261223-01-odd-bundles-near-a-tetrahedron.md)); read that first.

**Cheapest test**: keep the half of 2 + 2 planes and its place, and search the other half with 7, then 9 planes, with one free cell. No search over all cells, so each trial is cheap.
**What would kill it**: a proof that a half has an even number of planes. The words of the core edges ([I-261224-01](I-261224-01-words-on-the-core-edges.md)) may give one.

2026-12-28: parked, its test was not run: the first open case, 9 + 4 = 13 faces, is parked with 13 faces ([strategy review](../reviews/strategy-review-2026-12-28.md)).
