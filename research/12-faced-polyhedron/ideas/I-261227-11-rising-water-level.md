---
id: I-261227-11
title: Rising water level - build the solid slice by slice from the bottom
date: 2026-12-27
status: parked
origin: [I-261227-06]
---

**One line**: let water rise around the solid and watch the slice at its surface; the slice changes only when the level passes a corner, so a solid on given planes can be built layer by layer.

**How**: in a horizontal slice the planes are lines that move with the level. A state says which cells of the slice are solid, which pieces of every face are joined below, and which pairs have touched. At a corner of the arrangement one small triangle turns over and the state changes only there. States that agree are kept once. With the half-turn about a vertical axis every slice is symmetric in itself, so half of it is enough.

**Known before**: the [brainstorm of 2026-11-08](../reviews/brainstorm-2026-11-08.md) (line 11, the movie of slices) wanted a contradiction from the order of events, for the strict problem. New here: a way to compute, for any genus and fixed planes.

**Cheapest test, a count**: the planes of the Szilassi polyhedron, then of solids with 8 and with 11 faces: how many different states are there at the widest level? The arrangement of the solid with 15 planes has 448 corners, so there are that many levels to pass.
**To beat**: with 11 faces [`bridge.py`](../reviews/2026-12-27-water/bridge.py) finds a full solid on given planes in 13 s, and the [search made for one arrangement](I-261223-15-search-made-for-one-arrangement.md) is much faster.
**What would kill it**: more than some ten million states with 11 planes.

**Expectation**: low; the list of touched pairs alone may make too many states.

2026-12-28: parked: low expectation by its own page ([strategy review](../reviews/strategy-review-2026-12-28.md)).
