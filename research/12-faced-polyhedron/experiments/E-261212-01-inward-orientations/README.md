---
id: E-261212-01
title: Eight inward orientation cases on the two published 12-plane arrangements
date: 2026-12-12
status: done
direction: [DR12, DR18]
origin: [I-261212-01, E-261209-01]
tests: [H-261212-01]
produces: []
preregistered: true
concluded: 2026-12-12
verdict: UNSAT-SOLVER 8/8 @0.11 core-h, no hit, controls passed (planning only)
---

## Goal

Explore, T/D/F/G/R 2/2/2/2/2, J=2. Find an embedded cubic S1 surface on the original P1 or P2
planes with F=12, all 66 pairs and genus ≤10. The [approved week plan](../../ROADMAP-archive.md#week-plan-owner-approved-2026-12-12)
sets all limits. Pre-registered in [PLAN](PLAN.md) with the
encoder and driver `orient12.py`, `run.sh` and the eight-shard `matrix.json`. Done: all controls passed, all eight
cases UNSAT-SOLVER, no model; see [CONCLUSION](CONCLUSION.md).

## Implementation handover

Use the [review prototype](../../reviews/strategy-review-2026-12-10-codex-checks/) at 530c142d as a reference.
Keep its archived logs and fixtures intact. Write all new outputs under this experiment.
Use the [registered planes](../../witnesses/external_s1_g11/) in file order and the exact arrangement
builder. Preserve the sign convention of every row. Source and licence are in [ATTRIBUTION](../../literature/fransys-face-neighborly-polyhedra/ATTRIBUTION.md).

* `orient.py` screens orientations. Check the surviving invariant masks on each parent against
  `order.log`. Bit i of q is 1 when the positive side of plane i is inward, with zero-based indices.
* `recovery.py` uses vertex equality and lazy boundary connectivity. Keep exact counts for discovery
  controls. The target needs an **upper bound** in the CNF and in the result check. For cubic F=12,
  V=20+4g and E=30+6g (PROVED-1, Euler and 3V=2E). Preserve every g from 6 through 10.
* `order.py` loops over masks for recovery. In a target shard fix all twelve signs of **one** mask
  through every solve and cut. Use the Cartesian product {P1,P2} × {0,15,240,255}. Leave chamber
  variables free. No symmetry ties on cells, K constraints, parent hints or missing pairs.
* `sanity.py` and `bridge.py` describe controls. Isolate negative clauses from the target.
  The partial control forbids (0,11) and (2,4). Require EMBEDDED and exactly the other 64 pairs.
  Its `--all-pairs` failure is expected. Check V≤60 accepts that planted partial on its own pair set
  and rejects the planted V=64 parent on all pairs. Test strict slack too, for example a fixed
  Röst–Vígh V=24 assignment at bound 26. Equality would pass the two boundary checks alone.
* Bound blocking solver calls externally. Include model building, cut loops, exact checks and any
  repair in the shared budget. Record SAT and UNSAT controls per shard, inputs, formula hashes
  including mask assumptions and cuts, models, verifier transcripts and manifests under PROTOCOL §5.
  Classify interruption or incomplete cut processing as UNKNOWN.

## Decision

Use [STRATEGY §1](../../STRATEGY.md#1-targets) and candidate-check. Record the 66 multiplicities and
the geometric verdict separately from all-pairs. A control is never a focus hit. No DRAT or automatic
extension. The [final decision](../../reviews/strategy-review-2026-12-10-final.md) leaves both reserves parked.
