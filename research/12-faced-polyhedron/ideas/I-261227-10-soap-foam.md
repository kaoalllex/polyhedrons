---
id: I-261227-10
title: Soap foam - close an edge that a pair can spare, so that a missing pair may open one
date: 2026-12-27
status: tried
origin: [I-261227-06, I-261227-04]
---

**One line**: in a foam a wall between two bubbles shrinks to a point and two other bubbles meet there; do this on purpose at edges that are not needed.

**Here**: when a plane passes over a corner, an edge of planes a and b can shrink to a point and an edge of planes c and d can open. This is one step of the [walk through sign tables](I-261227-04-walk-through-sign-tables.md). The walk picks its steps blindly and pays only when a pair loses its last edge.

**There is something to spare**: the [solid with 15 planes and all 105 pairs](../witnesses/near_15_planes_105pairs.json) has 147 edges. 72 pairs share one edge, 24 pairs two and 9 pairs three, so 42 edges could go without the loss of a pair.

**How**: prefer steps that close an edge of a pair with two or three edges; most of all those that open an edge of a missing pair.

**Cheapest test, a count and no search**: around the near-solids with one missing orbit list all steps that open an edge of the missing pair, and see which edge closes. Is it ever one to spare?
**Then**: the walk with these preferences on 11 faces, against 3 full solids in 16 walks of 12 s, with some hundred tries for each.
**What would kill it**: the edge that closes is always the last one of its pair. On the torn solid it is so: the [bridge](I-261227-06-water-on-a-torn-face.md) covers the only edge of planes 5 and 15.

**2026-12-27, evening, the count is done** (NUMERICAL, [`steps.patch`](../reviews/2026-12-27-water/steps.patch) for `signwalk.cpp`; walks of 6 s from 8 near-solids with 11 faces, of 8 s from 6 with 15 faces, all with one missing orbit; every tried step that opens an edge of a missing pair while all faces are whole):

| From one missing orbit, no other pair lost | 11 faces: tries (solids) | 15 faces: tries (solids) |
|---|---|---|
| swap, an edge to spare closes, faces whole: a full solid | 2,302 (2) | **0** |
| 12 new edges, two more holes, faces whole: a full solid | 515 (2) | **0** |
| 6 new edges, a face is cut in two | 43,942 (11) | 104,154 (27) |
| 12 new edges, a face is cut in two | 42,709 (14) | 11,413 (17) |

* With 11 faces the last step can be a swap. Next to the six solids with 15 faces no swap opens the missing pair, not even one that costs another pair. The preference would not help at the last step there; the walk with it was not run.
* With 15 faces the missing pair can only be had by cutting a face in two. So "one orbit missing" and "all pairs, but torn faces" are two sides of one step, 141 and 147 edges, both with 17 holes.
* From two missing orbits to one there are swaps with 15 faces too (2,031 tries, 6 solids).
* Scope: these starts and short walks; nothing is excluded.
