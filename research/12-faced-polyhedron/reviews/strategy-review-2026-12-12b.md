# Strategy review, 12 December 2026 | After the paired pilot

## Owner digest

1. Keep S1 at twelve faces and genus ≤10. No candidate. No impossibility claim.
2. Four new inputs finished with matching UNSAT-SOLVER outcomes. Park these inputs for planning.
3. The library lost the agreed comparison. Even preparation alone exceeded the entire promotion threshold.
4. It did block disconnected configurations. That explains a real saving inside the solve loop.
5. Park the library. Do not spend a new experiment on the old 149 s input.
6. Independent counting leaves 224 orientation orbits on the original planes, represented by 109 P1 and 115 P2 masks.
7. First choice, give each remaining orbit one bounded baseline attempt, with no imported clauses.
8. Preserve a small allowance for every case and let saved time increase later caps. Report unresolved cases by ID.
9. Decision requested after discussion, one laptop run within 0.5 core-h or pause. No further run approved here.
10. Reserve A remains the next change of geometry to consider. Do not expand automatically.

## Evidence since the previous decision

Only [E-261212-02](../experiments/E-261212-02-paired-orientations/CONCLUSION.md) concluded after
[the prior decision](strategy-review-2026-12-12-final.md). Review base 64ef5279. The [week plan](../ROADMAP-archive.md#week-plan-for-the-paired-pilot-2026-12-12)
is complete. The [handover](../CONTINUE_PROMPT.md#L12) predates the owner's push.
Diagnostics here are PROVED-1 conditional on the archives, timing observations NUMERICAL. No SAT call or new target case.
Reproduce the three checks from [this folder](strategy-review-2026-12-12b-checks/) using the activated research environment.

* [Archive check](strategy-review-2026-12-12b-checks/archive.py) and [output](strategy-review-2026-12-12b-checks/archive.log).
  All 54 source hashes, 22 manifests and 119 listed outputs checked. The dirty entries are budget and power logs.
  The registered code, input list and matrix were unchanged. The two versions have identical base hashes on each input.
  [Target construction](../experiments/E-261212-02-paired-orientations/paired.py#L220) keeps the twelve signs, free chambers,
  V≤60 and every pair. The [lab audit](../experiments/E-261212-02-paired-orientations/paired.py#L251) rebuilt the formulas and checked the 1,229 cuts.
  All four inputs also finished without any imported cut. No candidate required verification.
* [PLAN lines 46–53](../experiments/E-261212-02-paired-orientations/PLAN.md#L46) and [comparison code](../experiments/E-261212-02-paired-orientations/paired.py#L420).
  Four enhanced completions, two strict wins, 5.55 core-s in units plus 7.48 in preparation against 7.64 baseline.
  The limit was 5.73. Even a free solve after preparation would miss. With free preparation the win count still fails.
  The two losses were 0.01 and 0.09 s in single observations with 50 ms polling. No reliable slowdown estimate follows.
* [Baseline disclosures](strategy-review-2026-12-12b-checks/archive.log#L4). In every one of 43 + 18 discarded rounds,
  a committed pool clause is a subset of the literals known false together. This transfers the previous diagnostic to fresh masks.
  The enhanced version made one call in each target unit. The other two baselines already needed one call.
  A single call still has a variable cost, qualifying [CONCLUSION line 17](../experiments/E-261212-02-paired-orientations/CONCLUSION.md#L17).
  The summed solve loops took 2.501 vs 0.106 s. The [V=64 controls](strategy-review-2026-12-12b-checks/archive.log#L14) also saw fewer calls.
  These were sequential, baseline first, on source arrangements and source masks. They cannot change the gate.
  Repeating the old P2/240 with its own cuts would leak its search history into the benchmark.
* [Budget](../experiments/E-261212-02-paired-orientations/results/budget.jsonl). Charged 82.21 core-s overall, 45.37 s wall summed over stages including allowances.
  Only 13.19 core-s went to paired target units. Fixed costs dominate repeated tiny pilots. Retain one registration and one conclusion for the next decision.
  One power amendment before the run ([PLAN lines 60–62](../experiments/E-261212-02-paired-orientations/PLAN.md#L60)), no repair chain.
  Battery use was allowed for this job. Synchronized starts cannot guarantee identical throttling.

## Do we need a positive control on a new mask?

[Row-sign check](strategy-review-2026-12-12b-checks/row_signs.py) and [output](strategy-review-2026-12-12b-checks/row_signs.log), PROVED-1.
Each full control uses q=15. For each of its parent's two tested masks m, negate every plane equation and chamber coordinate
indexed by 15 XOR m. The halfspaces represented by the new inward bits are exactly the old ones. With all cells fixed,
the screen accepted m, deterministic propagation supplied a satisfying V≤64 assignment and no connectivity cut remained.
All eight recodings passed. All twelve individual bit errors per record contradicted a base clause with chambers pinned.
The P2 baseline control has trivial cell stabilizer, yet its inward orientation is invariant. These symmetries differ.

This checks bit handling. A change of sign convention also conjugates the action on signs. It cannot provide a genuinely
non-invariant positive. Require this check and the original discovery and rejection controls before a bounded attempt.
Do not require a previously unknown non-invariant all-pairs example just to start. Treat the absent control as a limitation
on discovery power, especially under a cap. No success rate or theorem follows from this design.

## Independent count and scope

[Inventory code](strategy-review-2026-12-12b-checks/inventory.py) and [counts](strategy-review-2026-12-12b-checks/inventory.log), PROVED-1.
This check uses the integer plane rows directly, without the lab arrangement or screen. With simple planes, chamber signs
occur at the octants of triple points. Unbounded directions occur around rays at infinity from two planes. Exact determinants,
rational line orders and midpoints give the complete sign lists, 299 chambers including 134 unbounded per parent.
For chamber c and exterior chamber u an inward path exists precisely when q agrees with u on every sign where c differs from u.
Necessity follows by monotonicity. For sufficiency join generic interior points by a segment. It crosses precisely the
separating planes, one at a time, always inward. Thus remove c for those q. Each required line needs an interval with
an eligible chamber on both inward sides. This is necessary only. The D2 turns permute the original signed rows and preserve
the predicates. An entire orbit shares existence by rotating the solid. A solver answer is still recorded for its exact input.

| Parent | Survivors | Fixed counts of four rotations including identity | Orbits | Remaining size two | Remaining size four |
|---|---|---|---|---|---|
| P1 | 404 | 404, 24, 16, 16 | 115 | 22 | 87 |
| P2 | 434 | 434, 18, 16, 16 | 121 | 19 | 96 |

Burnside's count agrees with direct partition and both saved size-four rankings. Remove four singleton orbits and two
tested size-four orbits per parent. The remaining 814 signed choices give 224 representatives. Of these, 112 have more
eligible cells than their parent's tested median. None of the 41 size-two orbits was priced. Eligibility supplies a ranking.
Its relation to runtime is unknown. A blanket extrapolation from the [pilot table](../experiments/E-261212-02-paired-orientations/CONCLUSION.md#L8) would be unreliable.

## Proposed week plan for ROADMAP

Only item 1 in the ranked queue is proposed. One registration, eight shards, at most eight cores, ten minutes wall
and 1,800 core-s combined. Laptop on AC under `caffeinate -dimsu` after separate permission. One preparation session.
Opus 5.5 high / Codex gpt-6-astra high for both stages because the coverage calculation, timeout isolation and any candidate need exact review.

| Stage | Work and decision | Ceiling |
|---|---|---|
| 1. Controls | Commit PLAN, driver, inputs and deterministic allocation rule first. Require agreement with both orbit counts and the complete representative lists from two implementations. Check sign transport, fixed positive and negative bounds, unhinted V=64 controls, partial controls, small rungs, and forced timeout with successful continuation on the next control. Any failure stops. | 240 core-s |
| 2. Bounded enumeration | One baseline decision per remaining representative. Same fixed P1/P2 planes, free cells, no hints or imported cuts, all 66 pairs and V≤60. Use eight lists of 28. No repeated inputs. | 8 × 168 = 1,344 core-s |
| Shared | Include preparation, driver, audit, external checks and shutdown. Hash the allocation before target work. Use per-shard SAT/UNSAT controls and PROTOCOL §5 manifests. | 216 core-s |

Use the minimum mask in each orbit. Within each (parent, orbit size) sort by eligible count then mask. Process groups lexicographically. Deal cyclically
to the eight lists, carrying the dealing index across groups. Sort each list by eligible count, parent and mask.
A fresh solver per case is mandatory. Start with 168 core-s per list. With r cases left after this one and B seconds
remaining before it, allow up to min(30, B−6r) seconds including case setup. This reserves six seconds for each later case.
Charge max(wall, CPU), enforce an external deadline with shutdown margin and account for overhead separately.
Keep an explicit UNKNOWN on a local cap, continue to the next unit. Mark untouched cases NOT RUN after a global stop.
Write each case's mask, rank, budget, last completed round, actual termination, hashes and any model. No DRAT or retry.

* Stop on a model for candidate-check and [STRATEGY §1](../STRATEGY.md#1-targets). Require `--all-pairs` PASS, F=12, cubic, E≤90, all multiplicities and the extra S0 check at g=6. On success return to the lead for predeclared transfer. On discrepancy or shared cap stop.
* If all 224 finish UNSAT-SOLVER, park the remaining representatives for planning and bring reserve A back for a decision. No family negative.
* Otherwise list UNKNOWN and unattempted cases separately. If many time out before cuts, the old library has no demonstrated remedy. If repeated cut rounds dominate, retain their traces for a later decision. No automatic continuation, night or change of geometry.

## Ranked queue and proposals

CONJECTURE. Scores are T D F G R, then jump. Rows 2–5 are unfunded. The choice is between a bounded baseline pass and a pause.

| Rank | Hypothesis and first check | Cost to decision and stop rule | Score |
|---|---|---|---|
| 1, exploit | A remaining orbit contains a target or can be parked cheaply. The earlier cases left this finite inventory untouched. | Week plan above, ≤0.5 core-h. Each completion affects whether to change the planes. | 2 2 2 2 2 / 2 |
| 2, explore | [Reserve A](../ideas/I-261212-02-two-pair-repair.md). Orient the three repaired triple sets. Balance both directions of every pair, contract forced single-pair signs. | One session, ≤0.10 core-h. Recover the unedited partial first. Park conflicting sets only. Survivors need compatible edge matchings and one cycle per face. | 2 2 2 2 2 / 2 |
| 3, explore | Any surviving map may admit a new line order at fixed normals. Test one matching by strict rational offset inequalities. | ≤0.25 core-h after a map. Reject only that order on contradiction. Check embedding on any feasible geometry. | 2 1 1 2 2 / 2 |
| 4, explore | A boundary cycle must lie in one biconnected block touching all eleven lines. Try as a filter only if a costly remainder appears. | One calibration, ≤0.05 core-h. Reject the filter on a false rejection or no extra pruning on a registered sample. | 2 1 2 2 2 / 2 |
| 5, explore | Deferred cut injection could keep the first call cheap. Require new capped traces with repeated rounds and an unseen comparison set before benchmarking. | No replay now. One future capped comparison with full accounting only if it can change a deployment decision. | 1 1 2 2 2 / 2 |

## Open inventory, forecasts and process

Planning scores (CONJECTURE). [Graph](../map/graph.json) at 64ef5279 has 118 open ideas, 30 open hypotheses and 21 planned experiments.
Reapply every [12 December group score, jump and first-decision cost](strategy-review-2026-12-12.md#inventory-and-scenarios)
including the parked-target groups separately as listed there. Compared with 7a2cb1c7, the only addition to the open inventory is H-261212-03,
scored 2 0 1 1 2 / 2 with no replay absent a named claim. Its four observations do not recalibrate unrelated approaches.
H-261212-02 is weakened. I-261212-03 and I-261212-04 were tried. A failed gate stops the current implementation.
Keep all [scenario weights](../ROADMAP-archive.md#decision-point). No new evidence on strict map types, the other face counts or S6.
The present S1 target remains unquantified. At adoption mark E-261212-02 complete in STRATEGY §1 and AGENTS / CLAUDE lines 5–8.
First three actions are owner discussion, fresh cross-review of the count and caps, then agreement on the week plan.

## Owner decisions

2026-12-12. The owner accepted the bounded baseline sweep. See the [decision](strategy-review-2026-12-12b-final.md)
and [week plan](../ROADMAP-archive.md#week-plan-for-the-orbit-sweep-2026-12-12). Laptop registration and execution follow separately.
