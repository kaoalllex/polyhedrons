---
id: E-261212-02
title: Four new inward orientations on P1 and P2 with and without strengthened connectivity cuts
date: 2026-12-12
status: done
direction: [DR12, DR18]
origin: [I-261212-03, I-261212-04, E-261212-01]
tests: [H-261212-02, H-261212-03]
produces: []
preregistered: true
concluded: 2026-12-12
verdict: 4/4 cases UNSAT-SOLVER @0.023 core-h, no hit (planning only); cut library missed its cost gate
---

## Goal

Explore, T/D/F/G/R 2/2/2/2/2, J=2. Look for an embedded cubic S1 surface with F=12,
all 66 pairs and genus ≤10. Separately test the effect of importing strengthened connectivity
cuts on decision cost. Four new geometric cases, eight single-worker target units.
The [week plan](../../ROADMAP-archive.md#week-plan-for-the-paired-pilot-2026-12-12) governs both stages.
Pre-registered in [PLAN](PLAN.md) with `paired.py`, `run.sh`, `matrix.json` and `inputs.json`.
Done: controls passed, no model in any of the four cases, cost gate missed on very easy cases; see [CONCLUSION](CONCLUSION.md).

## Implementation handover

Use experiment-start on `lab/2026-12-12`. Register PLAN, code, input hashes and matrix before
any pilot, including controls. Set status to running, mark preregistration true and refresh
the graph in that commit. Freeze the selection algorithm, rank slots, pairing and launch order
before measuring. Record the derived mask IDs and pool digests before solving any target case.
Keep the [previous experiment](../E-261212-01-inward-orientations/) and review archives immutable.

### Four inputs

Use the [registered planes](../../witnesses/external_s1_g11/) in file order with unchanged signs.
Bit i of q is 1 for the positive inward side of row i, starting at zero. Use the all-pairs screen
and count the bounded cells remaining eligible after inward implication closure for each mask.
See the [screen and pool](../../reviews/strategy-review-2026-12-10-codex-checks/orient.py)
and [group action](../../reviews/strategy-review-2026-12-10-codex-checks/orbits.py).
On each parent verify that the D2 orbits partition the survivors and reproduce
[the archived counts](../../reviews/strategy-review-2026-12-10-codex-checks/orbits.log).
Keep only orbits of size four. Take the smallest integer mask in each. Sort these representatives
by (eligible cell count, mask) ascending. One-based slots are 1 and 45 of 89 on P1, 1 and 49 of 98
on P2. Record orbit members and the full ranking. Neither the old invariant masks nor the other
members of a chosen orbit are target inputs.

### Two versions per input

* Baseline uses the [previous target encoding](../E-261212-01-inward-orientations/orient12.py#L320).
  Freeze all twelve sign bits, permit free chamber choices and require all pairs with V≤60.
  No parent hints, missing pairs, K limit or cell symmetry. Check identical base hashes per pair.
* Enhanced adds only the one-shortest-subset library from the same parent's four archived
  `results/target/shard*/cuts.jsonl` files. Both versions use fresh solvers, identical settings,
  the same live lazy cuts and no sharing of new results. Balance launch order across versions.
* See [the argument](../../reviews/strategy-review-2026-12-12.md#a-transferable-cut-from-the-neighbour-requirement),
  [audit](../../reviews/strategy-review-2026-12-12-checks/audit.py) and
  [reference selection](../../reviews/strategy-review-2026-12-12-checks/reuse.py).
  Verify source hashes and segment identity by face, line and endpoint triples, including shared
  literals and polarity. Select in the original numbering. Among subsets of a source clause,
  including itself, minimize (length, sorted literal tuple). Deduplicate per parent.
  Match [the pooled counts](../../reviews/strategy-review-2026-12-12-checks/reuse.log) of 6,480 and
  6,044 respectively. Verify the remapping, order deterministically and hash the ordered pool.
  Never import across parents or apply the eleven-line clauses to partial or smaller controls.
  A mandatory positive failing any imported clause is a discrepancy.

### Controls and evidence

Retain the [prior seven control groups](../E-261212-01-inward-orientations/PLAN.md#L19).
Include both versions for full P1/P2 plants and unhinted V=64 discovery. Keep the original partial
V=60 pair sets, Röst–Vígh strict slack, Szilassi and the SAT and UNSAT controls per target shard.
Make control eight a forced local timeout in an isolated test. Expect UNKNOWN in the test unit,
an incomplete test summary, no surviving child and no false exhaustion. Only correct handling passes.
A real control cap or failure blocks all targets.

Fix the [old driver issues](../../reviews/strategy-review-2026-12-12.md#audit-of-the-laptop-run-at-7a2cb1c7)
in the new runner. Enforce wall and core limits through model building, external verification and
shutdown. Record why each unit ended. Finalize PROTOCOL §5 manifests after the checker, with all
input and output hashes including transcripts, base and augmented formulas, masks and added cuts.
Keep SAT models, raw times, CPU, setup charges, cut rounds and solver calls per unit.

## Decision

Apply [STRATEGY §1](../../STRATEGY.md#1-targets) and candidate-check to any model. Stop on a verified
hit or discrepancy. A hit requires `verify_candidate.py FILE --all-pairs` PASS, F=12, cubic, E≤90,
embedding and all 66 multiplicities. At g=6 check `--target S0` too. Report to the lead for a
predeclared transfer. A verified model conflicting with UNSAT on the paired input requires diagnosis.

For a valid no-hit comparison charge max(wall, CPU) in core-seconds per unit. Count common setup
once in the shared budget. Charge library preparation once to the enhanced cost, without charging
twice against the global cap. Compare strict wins by unit wall. Price a local timeout at 180 s for
comparison only, report UNKNOWN and retain actual resource use. A missing pair, external interruption,
invalid check or disagreement voids promotion. No proof replay. No time-based negative conclusion.

Keep the library for future pricing only with four enhanced completions, ≥3 strict wins and
enhanced cost ≤0.75 × baseline cost. Record the two outcomes separately using experiment-conclude.
No retries, additional orbits or changes to offsets. Reserve A requires a new lead decision.
