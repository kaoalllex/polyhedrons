---
id: I-261212-04
title: Reuse face connectivity cuts strengthened by the eleven required lines
date: 2026-12-12
status: tried
direction: [DR12, DR18]
origin: [I-261212-01, E-261212-01]
---

PROVED-1 under the [fixed-graph assumptions](../reviews/strategy-review-2026-12-12.md#a-transferable-cut-from-the-neighbour-requirement).
If all the crossing literals of a cut are false, a connected face boundary must stay in one
remaining component. That component needs an edge on each of the eleven lines to other faces.
Forbid a selected segment in any component missing a line unless some crossing is selected.
If every component misses a line, require a crossing outright.

The [archived check](../reviews/strategy-review-2026-12-12-checks/reuse.log) supports testing one
shortest subset per source cut on new masks. The rule is specific to the same segment graph
and all-pairs requirement. Runtime savings are a conjecture. Compare cold and enhanced runs
in [E-261212-02](../experiments/E-261212-02-paired-orientations/) with the same live cut loop.

Tried in [E-261212-02](../experiments/E-261212-02-paired-orientations/CONCLUSION.md): no live cut round was left, but the registered cost gate was missed on easy cases.
