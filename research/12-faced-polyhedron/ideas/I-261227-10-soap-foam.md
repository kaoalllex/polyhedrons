---
id: I-261227-10
title: Soap foam - close an edge that a pair can spare, so that a missing pair may open one
date: 2026-12-27
status: open
origin: [I-261227-06, I-261227-04]
---

**One line**: in a foam a wall between two bubbles shrinks to a point and two other bubbles meet there; do this on purpose at edges that are not needed.

**Here**: when a plane passes over a corner, an edge of planes a and b can shrink to a point and an edge of planes c and d can open. This is one step of the [walk through sign tables](I-261227-04-walk-through-sign-tables.md). The walk picks its steps blindly and pays only when a pair loses its last edge.

**There is something to spare**: the [solid with 15 planes and all 105 pairs](../witnesses/near_15_planes_105pairs.json) has 147 edges. 72 pairs share one edge, 24 pairs two and 9 pairs three, so 42 edges could go without the loss of a pair.

**How**: prefer steps that close an edge of a pair with two or three edges; most of all those that open an edge of a missing pair.

**Cheapest test, a count and no search**: around the near-solids with one missing orbit list all steps that open an edge of the missing pair, and see which edge closes. Is it ever one to spare?
**Then**: the walk with these preferences on 11 faces, against 3 full solids in 16 walks of 12 s, with some hundred tries for each.
**What would kill it**: the edge that closes is always the last one of its pair. On the torn solid it is so: the [bridge](I-261227-06-water-on-a-torn-face.md) covers the only edge of planes 5 and 15.
