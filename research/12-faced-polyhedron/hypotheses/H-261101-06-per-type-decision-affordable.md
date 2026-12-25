---
id: H-261101-06
title: An exact per-type decision costs about 300 core-hours and its proofs can be checked on the fly in 6-hour shards
date: 2026-11-01
status: parked
origin: [L:pirozhkov2026]
---

## Statement

An exact per-type decision costs about 300 core-hours (the only data point, CLAIMED: 2 formulas in 648.5 core-h) and
its LRAT proofs can be checked on the fly with a verified checker inside 6-hour Actions shards, keeping only cube
lists, verdicts and hashes. Restated 2026-11-01: the earlier threshold of 2,000 core-h was already met by that data
point; the binding constraints are encoding agreement and proof handling.

## Rival

Cost or proof size is an order of magnitude worse than the pilot suggests, or the two encoders disagree on a
predicate.

## Evidence so far

Third-party pilot: 648.5 core-h for 2 maps (CLAIMED).

E-261113-04 (2026-11-13, NUMERICAL, instance scope): cubes on the segment order of the doubled pairs do not lower kissat's
cost on (10, 4) S5 maps 96 and 85 (summed cube time >= 1.07x and >= 0.92x monolithic); march_cu cubes untried. No status
change.

E-261114-03 (2026-11-14, NUMERICAL, instance scope): hull-vertex chart controls pass, but the small-pilot
gate closes the full comparison on S6 (10,3). Speedup unresolved against censored monolithic baselines;
no status change. See the experiment's CONCLUSION.md and STATUS section 3an.

## What would move it

E-261101-09 (predicate equality of the two encoders); E-261101-15 (one type on an Actions matrix); E-261101-20
(shared GP lemmas).

2026-12-25: parked: it belongs to an older target (the strict problem with 12 faces, or a fixed genus); neither supported nor refuted by this ([strategy review](../reviews/strategy-review-2026-12-25.md)).
