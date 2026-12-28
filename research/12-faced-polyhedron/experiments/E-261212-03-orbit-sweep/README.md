---
id: E-261212-03
title: Bounded baseline sweep of the remaining 224 inward orientation orbits on P1 and P2
date: 2026-12-12
status: done
direction: [DR12, DR18]
origin: [I-261212-05, E-261212-01, E-261212-02]
tests: [H-261212-04]
produces: []
preregistered: true
concluded: 2026-12-12
verdict: 219/224 cases UNSAT-SOLVER, 5 UNKNOWN @0.327 core-h, no hit (planning only)
---

## Goal

Exploit, T/D/F/G/R 2/2/2/2/2, J=2. Look for an embedded cubic S1 surface with twelve
faces, all 66 pairs and V≤60. This tests the remaining D2 orbits of inward masks,
including size-two orbits for the first time. The [week plan](../../ROADMAP-archive.md#week-plan-for-the-orbit-sweep-2026-12-12)
governs the run. The old pilots and their controls stay immutable.
Pre-registered in [PLAN](PLAN.md) with `sweep.py`, `allocation.py`, `run.sh`, `matrix.json` and `inputs.json`.
Done: controls passed, all 224 cases attempted, no model, five local timeouts; see [CONCLUSION](CONCLUSION.md).

## Before the first control

Work on `lab/2026-12-12`. Use experiment-start. Commit PLAN, a bounded runner, eight-shard
matrix, allocation rule and input hashes first. Set status to running, mark preregistration
true, update ROADMAP and refresh the graph in that commit. Include a prediction, stop rules,
the interpretation of partial coverage and the known limitation of the positive controls.
[allocation.py](allocation.py) supplies pure scheduling functions. [test_allocation.py](test_allocation.py)
uses synthetic data only. Neither file starts a search.

## Inventory and controls

* Use the original [P1 and P2 rows](../../witnesses/external_s1_g11/) in file order.
  Bit i of q means the positive side of row i is inward, indexed from zero.
  Reproduce both the [baseline screen](../E-261212-01-inward-orientations/orient12.py#L41)
  with [eligibility and rotations](../E-261212-02-paired-orientations/paired.py#L64) and the
  [independent inventory](../../reviews/strategy-review-2026-12-12b-checks/inventory.py).
  Retain size-two orbits as well as size-four. Compare every surviving mask, its eligible count
  and orbit members across implementations. Check the [fixed counts](../../reviews/strategy-review-2026-12-12b-checks/inventory.log).
  A count match alone is insufficient.
* Pass both complete partitions through `allocate(weights, orbits)`. Key the dictionaries by
  P1 and P2. Each weights entry maps every surviving mask to its eligible count. Each orbits
  entry lists full D2 orbits including singletons. Compare allocations. Exclude q in
  {0, 15, 240, 255} on each parent and the full orbits represented by P1 {820, 22}
  and P2 {407, 24}. Keep the minimum mask of every remaining orbit. Expect 22+87 on P1,
  19+96 on P2 in size order. Freeze and hash all 224 assignments before target work.
* Preserve the [baseline control groups](../E-261212-01-inward-orientations/PLAN.md#L19).
  Check the planted cap and strict slack, the small rungs, unhinted V=64 discovery on each
  parent, and the separate partial controls. Confirm the [row-sign check](../../reviews/strategy-review-2026-12-12b-checks/row_signs.py)
  on the fixed witnesses. The sign changes belong only to controls. They preserve the geometry.
* Include a forced local timeout and a successful next control on that same shard.
  Verify UNKNOWN, no surviving child and no false exhaustion. Require SAT and UNSAT controls
  per shard. Any unexpected failure or control cap blocks the sweep.

## Bounded enumeration

Use the [baseline formula](../E-261212-01-inward-orientations/orient12.py#L73) with
`Formula(a, 60, True, [mask])`. Keep all twelve mask units, free chambers, all pairs and
the live connectivity cuts. Start a fresh solver per case. No imported cuts, hints, symmetry
ties on cells, K limits or changes to offsets. Preserve CaDiCaL settings from the baseline.

The eight lists each contain 28 cases. Sort by parent, orbit size, eligible count and mask,
deal round-robin without resetting the cursor, then sort each shard by eligible count,
parent and mask. Record the orbit, rank, shard and position. Use independent shard budgets.
Call `allowance_ns(completed, spent_ns)` before each case. Include local timeouts in completed.
Accumulate the actual max of wall and CPU per case without rounding. The ceiling includes
case setup. Reserve termination margin inside each allowance. Enforce all deadlines externally,
including blocked solver calls, subprocess checks and shutdown. A zero allowance permits no launch.

Keep PROTOCOL §5 manifests, exact mask and input hashes, base and full formula hashes where
available, cut logs with last completed round, timings, caps and reasons. Retain every model
and checker transcript. Finalize hashes after verification. Reconcile all 224 case IDs.
Report attempted and decided counts separately by parent and orbit size.

## Decision

A local cap or incomplete cut loop gives UNKNOWN, then continue with the next case.
Stop all work on a model for candidate-check and [STRATEGY §1](../../STRATEGY.md#1-targets).
Require `verify_candidate.py FILE --all-pairs` PASS, F=12, embedded, cubic, E≤90 and all
66 multiplicities. At g=6 also check `--target S0`. Return a verified hit to the lead.
Stop on disagreement, failure or global cap. Distinguish interrupted cases from untouched
NOT RUN cases and preserve diagnostics. No proof replay, second attempt or automatic extension.

Use experiment-conclude. Only 224 completed UNSAT-SOLVER answers park this entire remaining
inventory for planning. No negative existence claim. Otherwise list unresolved IDs explicitly.
Reserve A and all other changes of geometry require a new decision.
