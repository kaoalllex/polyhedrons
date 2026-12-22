---
id: I-261212-03
title: Price less symmetric inward orientations by eligible chamber count
date: 2026-12-12
status: tried
direction: [DR18]
origin: [I-261212-01]
---

Reserve B, opened for [one paired pilot](../experiments/E-261212-02-paired-orientations/).
An orientation can break the rotations of the arrangement. Use the smallest mask of each
size-four orbit. On each parent, sort these representatives by eligible chamber count,
then mask. Take the first and the lower median, with one-based ranks 1 and ceil(N/2).

The [owner decision](../reviews/strategy-review-2026-12-12-final.md) supersedes the
[initial price proposal](../reviews/strategy-review-2026-12-10-codex.md#two-creative-reserves-both-untested).
Compare each input with and without I-261212-04. The selected cases can inform costs only.
Hold all remaining orbits for a separate decision.

Tried in [E-261212-02](../experiments/E-261212-02-paired-orientations/CONCLUSION.md): four cases UNSAT-SOLVER within seconds. The other orbits were not run.
