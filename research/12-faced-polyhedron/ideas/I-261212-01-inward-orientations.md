---
id: I-261212-01
title: Order the search by inward face orientations while leaving chamber choices free
date: 2026-12-12
status: tried
direction: [DR12, DR18]
origin: [I-261101-08, E-261209-01, owner]
---

For fixed planes choose one inward side per face. Crossing an elementary facet in that direction
can only preserve or increase the occupancy bit. Any boundary crossing enters the solid because
a connected planar face has a constant inward normal. A chamber forced to imply an unbounded
inside chamber must be empty. Every required edge needs an eligible chamber on both inward sides.
These are necessary tests (PROVED-1, [derivation](../reviews/strategy-review-2026-12-10-codex.md#why-the-ordered-search-changes-the-recommendation)).

The first test uses all surviving D2-invariant orientations on each published arrangement.
Membership bits of different chambers remain independent except for geometric constraints.
A surface may break the rotations. FD5 concerns the strict S0 target.

Cheapest check is unhinted recovery on the published planes at V=64 followed by the separate
V=60 partial-map controls. Review timings are NUMERICAL. No target rate is known.

Tried in [E-261212-01](../experiments/E-261212-01-inward-orientations/CONCLUSION.md): controls recovered,
eight invariant cases UNSAT-SOLVER. Other orientations were not run.
