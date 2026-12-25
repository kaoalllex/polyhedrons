---
id: H-261110-03
title: Face-minimal cubic polyhedra with single adjacencies exist at (10, 3) and (11, 4) and fail at (12, 5) or (12, 6)
date: 2026-11-10
status: parked
origin: [I-261110-02, H-261101-07, L:schewe2010, L:hlz2010]
---

## Statement

Some dual of a vertex-minimal triangulation of the orientable surface of genus 3 (10 faces, 42 of 45 pairs adjacent)
and of genus 4 (11 faces, 51 of 55) is realizable as an embedded polyhedron with planar simple faces (target
S6); at genus 5 or genus 6 (12 faces; genus 6 is S0) none is. This is the face analogue of the picture in
print for the vertex version (CLAIMED: realizable through genus 4, mixed at genus 5, none at genus 6).

## Rival

The face version fails earlier than the vertex version: already the 20 maps at (10, 3) have no realization. The
vertex result does not transfer by duality, so the analogy carries no weight on its own.

## Evidence so far

None for the face version (nothing found in print, CLAIMED, one web search 2026-11-10). E-261110-02 (2026-11-13):
all 20 (10, 3) `submap=True` formulas TIMEOUT at 3600 s (kissat, no proofs): no information, no move (STATUS 3af). E-261113-01 (2026-11-13): Lutz #15 has no embedded T-symmetric
realization (family scope, reduction PROVED-1) and the ten C3 / free C2 symmetric formulas are UNSAT-SOLVER: symmetric
scope only, no move (STATUS 3ag). Planning
weight of the 2026-11-10 session for "(10, 3) exists": 0.25 (CONJECTURE).

E-261114-02 (2026-11-14): bridge recovery gate ADEQUATE at (10,2); use thirty models per target SAT
(STATUS 3al, experiment CONCLUSION). Planning calibration only; no move at (10,3).

E-261114-01 (2026-11-14): normalized (10,3) pilot gate fails by TIMEOUT; no day run, no move
(STATUS 3am). Next is the registered hull-vertex chart pilot, not an exclusion.

E-261116-02 (2026-11-16): normalised Lutz #1 and #2 decided UNSAT-SOLVER by both
lookahead cubes and monolithic `kissat --sat`; owner-night follow-up gate passes (STATUS 3ar).
Planning only, no checked proofs or geometric negative; status and credences unchanged.

E-261116-05 (2026-11-16): the other eighteen normalised maps decided UNSAT-SOLVER by monolithic `kissat --sat`,
so all 20 (10, 3) formulas are UNSAT-SOLVER, no candidate (STATUS 3as). Solver-level support for the rival,
planning only: not the "20 UNSAT-VERIFIED" below; a checked replay is I-261116-05. Status and credences unchanged.

## What would move it

E-261110-02: a SAT model that realizes and passes the exact verifier with 42 single adjacencies -> the (10, 3) part
is proved by a witness; 20 UNSAT-VERIFIED -> the (10, 3) part is refuted at formula scope (geometric reading
PROVED-1, conditional on the census, which is CLAIMED until re-enumerated, on encoder soundness and on general
position; cubic class only); timeouts move nothing. (11, 4) is proposed only if the (10, 3) median time is below 10
minutes.

2026-12-25: parked: it belongs to an older target (the strict problem with 12 faces, or a fixed genus); neither supported nor refuted by this ([strategy review](../reviews/strategy-review-2026-12-25.md)).
