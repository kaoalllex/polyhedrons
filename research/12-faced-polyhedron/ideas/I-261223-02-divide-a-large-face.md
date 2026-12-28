---
id: I-261223-02
title: From n to n + 1 faces by dividing a face with 2n - 4 edges
date: 2026-12-23
status: parked
origin: [E-261222-04]
---

If two faces of a solid with n + 1 pairwise adjacent faces lie in almost the same plane, one can merge them. In the simplest case the merged solid has n pairwise adjacent
faces and the merged face has at least 2n - 4 edges ([argument](../experiments/E-261222-04-the-rule/README.md#odd-numbers-of-faces-exploratory), PROVED-1). Every other plane then
contributes two edges to it, one on each side of the dividing line, except the two planes that the line crosses.

Why it might help: for even n solids are easy to make now, so the question for n + 1 becomes: which of them has a face with 2n - 4 edges in the right order? The solids of the
rule stop at 2n - 6. P2 (12 faces) has faces with 20 = 2n - 4 edges, but six of the eleven other planes contribute only one edge to them, and at most two may.

Cheapest test: a walk through solids with 8 faces that raises the number of edges of one face (12 are needed), then the cut test of `odd/thin.cpp`; one session.

2026-12-28: parked: no known face is large enough and nothing new points there ([strategy review](../reviews/strategy-review-2026-12-28.md)).
