# Strategy review, 12 December 2026 | Codex draft for discussion

## Owner digest

1. Keep S1, twelve faces, all 66 pairs and genus at most ten. No hit. Park the eight tested cases.
2. All eight finished. UNSAT-SOLVER supports planning only. There is no checked proof.
3. No audit finding changes those decisions. Fix the timeout summary before reusing the driver.
4. The inward side of each face was invariant under the rotations. The solid could break them.
5. The other 228 surviving orientation orbits on these planes were outside the pilot.
6. A face must reach all eleven neighbours. This turns the old connectivity cuts into stronger reusable rules.
7. With each mask held out, these rules block 1,011 of 1,019 logged disconnected models by their disclosed literals.
8. That is retrospective coverage. New masks could behave differently and a larger formula may cost more.
9. First choice, explore reserve B on four new cases, each with and without the rules. Reserve A waits.
10. Decision requested after cross-review, one paired pilot within 0.5 core-h or pause. No further run approved here.

## What changed

[The conclusion](../experiments/E-261212-01-inward-orientations/CONCLUSION.md) agrees with [STATUS §3bs](../STATUS-archive.md#3bs-e-261212-01-eight-inward-orientations-2026-12-12).
[The prior decision](strategy-review-2026-12-10-final.md) stopped at this point. Only E-261212-01 has concluded since.
The pilot fixed q on each P1/P2 arrangement, with no parent hint, patch radius or cell symmetry. For cubic F=12,
V=20+4g, E=30+6g (PROVED-1). The bound V≤60 includes every possible g from 6 to 10 with 66 pairs.
Discovery at V=64 and the two partial recoveries at V=60 are controls. The latter lack (0,11) and (2,4).
No inference about new arrangements, movable offsets, the 175 reported types or the strict S0 question follows.
[The orbit count](strategy-review-2026-12-10-codex-checks/orbits.log) leaves 111 and 117 orbits after the four singletons per parent.
These were deliberately chosen cases. There is no frequency estimate to extrapolate from eight misses.

## Audit of the laptop run at 7a2cb1c7

PROVED-1 review checks on the archived files, NUMERICAL for timings. No solver run, proof replay or external human review.
For reproduction in the research environment run [audit.py](strategy-review-2026-12-12-checks/audit.py) then [reuse.py](strategy-review-2026-12-12-checks/reuse.py).
Both read the lab archive. The first reuses its arrangement and CNF builder. The graph separation test and transfer analysis are new.

* The parent commit e92fbc66 holds PLAN, matrix and encoder. No code change between registration and conclusion.
  [Audit log](strategy-review-2026-12-12-checks/audit.log) checks all 15 manifests, 73 listed output hashes, 43 recorded passing checks, base and full formula hashes.
  The two launches cost 397.4 core-s and 159.92 s wall. Adding the [recorded rebuild](../experiments/E-261212-01-inward-orientations/results/rebuild.log) gives about 399 core-s, or 0.11 core-h.
  Seven controls plus eight targets, no repair or amendment. A single PLAN and CONCLUSION were proportionate. Human preparation time is unknown.
  The controls ran in seven units per PLAN, below AGENTS' usual 8–10. Give the new timeout test its own eighth control unit.
* [Encoder lines 73–120](../experiments/E-261212-01-inward-orientations/orient12.py#L73) and lines 320–340 implement the upper bound and one mask.
  Base clauses after the twelve sign units and the segment graphs agree across the four masks of each parent.
  We decoded XOR clauses against the incident chamber parities and checked each of the 66 line requirements.
  For every saved cut, deleting the tail segments separates two forced anchor segments in a common face graph.
  This checks the necessity of 19,384 cuts, conditional on the arrangement and encoding. The final UNSAT answers remain unchecked.
* [P2/240](../experiments/E-261212-01-inward-orientations/results/target/shard6/manifest.json#L18) exited normally in 149.22 s of 150.
  All eight have exit 0 and one more solver call than cut rounds. Both q=240 units exceeded the earlier suggested 60 s cap.
* **Before reuse** fix [driver lines 423–427 and 454–455](../experiments/E-261212-01-inward-orientations/orient12.py#L423).
  Killing a timed-out unit records UNKNOWN but can leave the summary at `exhausted`. Require all unit statuses to justify exhaustion.
  Lines 398–401 snapshot hashes before checker logs at 437–449. Include final transcripts and input dependencies in the next manifests.
  Budget the checker subprocesses under the same external deadline. None of these issues changes a completed unit here.
* [Handover lines 14–21](../CONTINUE_PROMPT.md#L14) predate the push. At adoption, mark the pilot complete in STRATEGY §1 and AGENTS / CLAUDE lines 5–8.
  Keep H-261212-01 open mathematically. No new proof request or tenfold speed claim for H-261029-02.

## A transferable cut from the neighbour requirement

PROVED-1, conditional on the same segment graph, literal meanings and all 66 required pairs.
An archived cut has two negative anchor terms and a disjunction B of crossing segment literals.
Suppose all of B are false. Delete every segment with one of those labels, including all copies of a shared literal.
The connected boundary on this face must lie inside one remaining component. That component needs an edge on each
of the eleven lines shared with the other faces. Every segment a inside a component missing any line must therefore
be absent. This proves the clause (¬a ∨ B). If no component covers eleven lines, B itself is necessary.
For each source cut take the shortest such subset of the original or keep the original, breaking ties lexicographically.
The rule uses no q, V or model ID. Never transfer raw numbers to a different arrangement or use this eleven-line rule on partial controls.

[Retrospective test](strategy-review-2026-12-12-checks/reuse.log), PROVED-1 conditional on the recorded batches being emitted as in
[lines 130–169](../experiments/E-261212-01-inward-orientations/orient12.py#L130). All cut literals in a round were false together.
For each held-out mask, build the library only on its three peers on the same parent. Count one hit if any clause
is a subset of the disclosed false literals. The test only sees part of each discarded model, so a miss is inconclusive.

| Library | Distinct clauses pooled over four masks, P1 / P2 | Held-out rounds blocked of 1,019 |
|---|---|---|
| Original | 9,764 / 8,802 | 824 |
| One shortest subset per cut | 6,480 / 6,044 | 1,011 |
| All derived clauses plus originals | 96,997 / 86,326 | 1,014 |
| Greedy cover of training rounds | 105 / 100 | 437 |

All pooled libraries retain each parent's archived V=64 discovery control. The one-subset version misses three rounds on P1 and five on P2.
Three extra blocked rounds cost over 170,000 more clauses with full expansion. The greedy cover fits all its training rounds but transfers poorly.
Use the one-subset version. No estimate of runtime gain follows. The cases are correlated, the choice is exploratory,
and a changed search visits different models. None of the 228 other orbits was tried here.

## Proposed week plan for ROADMAP, subject to owner approval

One experiment. Explore, J=2. First item is to register the paired test of reserve B with the stronger cuts.
One prep session. Opus 5.5 high / Codex gpt-6-astra high for both stages because a wrong clause silently removes solutions.
Laptop on AC under `caffeinate -dimsu`, separate one-line job permission. At most 8 cores, 10 min wall and 1,800 core-s total.
Commit PLAN, matrix, runner, input hashes and selection rules first. Count preparation computations, checks and shutdown in the caps.

| Stage | Work and stop rule | Max core-s |
|---|---|---|
| 1. Controls | Fix the driver issues above in the new runner. Force a test timeout. Recheck SAT/UNSAT, strict slack, published P1/P2 plants, unhinted V=64 controls with both versions and unmodified partial controls. A failed gate or control cap stops the pilot. | 240 |
| 2. Four pairs | For each P1/P2 use size-four orientation orbits only. Take the least mask per orbit, sort by eligible chamber count then mask. Pick ranks 1 and ceil(N/2) for each parent. Run each once per version as eight single-worker shards, ≤180 s each. | 1,440 |
| Shared | Include logging and independent checks, enforce the global limits, reserve time for verification. A kill or incomplete required check leaves that unit UNKNOWN. | 120 |

Keep the P1/P2 planes, V≤60, 66 pairs and free chambers. Use the same solver, options, lazy loop and base clauses on both sides.
Add only the one-subset library from the same parent's four archived masks to the second version. Regenerate from semantic segment keys,
check the literal mapping and hash the ordered pool. Include common setup once in the total and charge library setup to the enhanced arm.
Keep SAT and UNSAT controls per shard. Predeclare a balanced launch order and report per-case times, cut rounds and limits.
The enhanced positive control must recover an unhinted V=64 example on both parents. A known positive must survive every imported clause.
No DRAT. Stop on discrepancy, failed control, verified hit, aggregate budget or exhaustion. No retries or automatic extension.

* Candidate first. Apply candidate-check and [STRATEGY §1](../STRATEGY.md#1-targets) including `--all-pairs`, the full multiplicity table, and the S0 check at g=6. Return a hit for a predeclared transfer. Conflicting SAT and UNSAT results on the same input require diagnosis.
* With no hit, promote the library for future pricing only if all four enhanced units finish, at least three win on unit wall, and total enhanced cost including library setup is ≤75% of baseline. Charge each unit timeout 180 s for this comparison only. A driver interruption or missing pair voids the comparison. Record UNKNOWN separately.
* If the gate fails, park this optimization. If both are capped, recommend A or a pause. Four distinct inputs answer a cost question only. No campaign, author contact, offset move or merge follows automatically.

## Ranked queue and untested proposals

CONJECTURE. Rows 2–5 are alternatives for later decisions. Only row 1 is proposed for this week. Scores give T D F G R, then jump.

| Rank | Hypothesis and cheapest discriminating check | Cost and consequence | Score |
|---|---|---|---|
| 1, explore | [B](../ideas/I-261212-03-other-orientation-orbits.md) with the eleven-line rule above can decide new cases more cheaply. | Paired pilot above. Cap at 0.5 core-h. Keep or drop the library by the registered gate. | 2 2 2 2 2 / 2 |
| 2, explore | [A](../ideas/I-261212-02-two-pair-repair.md) may restore both gaps. First orient the 60 dual triangles of each of the three proposed incidence sets. Each pair needs equal forward and reverse counts. Contract the forced signs on pairs with two incidences. | One session, ≤0.10 core-h. Recover the unedited partial example with its own pair set first. A conflict parks only that set for planning. Survivors still need compatible endpoint matchings and one cycle per face. | 2 2 2 2 2 / 2 |
| 3, explore | Fixed normals may realize a surviving matching from A. For one order, test linear offset inequalities and exact geometry. | Only after a valid oriented map. One session, ≤0.25 core-h. A contradiction drops that order only. A feasible order needs full verification. | 2 1 1 2 2 / 2 |
| 4, explore | A smaller graph filter could reject a mask before SAT. Any simple boundary cycle lies in one biconnected block of its possible segment graph, and the block must cover all eleven lines. | One control session, ≤0.05 core-h. On known controls use their actual pair sets. Drop on false rejection or no extra pruning on a prespecified sample. | 2 1 2 2 2 / 2 |
| 5, scope | A source inventory might establish which of the reported types used tied cells or allowed other inward orientations. | One primary-source read if new documentation appears. If inconclusive leave CLAIMED. No contact. | 1 1 2 1 2 / 0 |

## Inventory and scenarios

CONJECTURE, first decision costs. [Graph at 7a2cb1c7](../map/graph.json) has 118 open ideas, 29 open hypotheses and 21 planned experiments.
Use [2 December ID groups](strategy-review-2026-12-02.md#candidate-scores), adding I-261202-01 and H-261202-01 to map orbits,
removing supported H-261101-08 and placing H-261212-01 below. Every ID receives its row score unless overridden.
I-261209-01 and I-261212-01 are tried. The two parked reserves are ranked separately above.

| Group | T D F G R | J | First decision cost |
|---|---|---|---|
| Plane search and sampling | 1 1 1 1 1 | 2 | One calibrated family |
| Changing maps or assigning signs without a census | 1 1 1 2 1 | 2 | One control session |
| Local shape, multiplicity and realization spaces | 1 1 2 2 1 | 0 | One lemma |
| Scope, novelty and process | 1 1 2 1 2 | 0 | One source |
| Exact formula optimizations and controls | 1 0 2 2 2 | 0 | One benchmark |
| H-261212-01, eight cases parked | 2 0 1 1 2 | 2 | No replay without a named claim |
| Parked eight-face map orbits / calibration | 1 0 2 1 2 / 1 1 2 1 2 | 0 | Reopening / one control |
| Parked nine faces / other genera including S5 and S6 | 1 0 2 1 2 / 1 0 2 2 2 | 0 | O5 reopening / named claim |
| Relaxed twelve-face existence already witnessed | 0 0 2 1 2 | 0 | Registration done |
| Parked S0 decisions / obstructions | 1 0 1 2 2 / 1 0 1 2 1 | 0 | One subinstance / lemma |
| Parked S0 geometry and ladders / dossier | 1 0 1 1 1 / 1 0 2 1 2 | 0 | One calibration / scope check |
| Overrides I-261101-08 and E-261101-16 in S0 form / I-261116-06 | 1 1 1 2 2 / 2 1 1 1 2 | 2 / 0 | Reopening / one (8,3) control batch |

Keep [ROADMAP scenario weights](../ROADMAP-archive.md#decision-point). No strict-type or oriented-matroid evidence moved S0.
No data on the other face counts or S6. Genus ≤10 stays unquantified. Only a verified target and predeclared transfer warrant sustained work.
First three actions are owner discussion, a fresh Claude cross-review of the separator argument and budget, then reconciliation before adoption.

## Owner decisions

2026-12-12. The owner accepted the paired pilot directly. See the [decision](strategy-review-2026-12-12-final.md).
[The current week plan](../ROADMAP-archive.md#week-plan-for-the-paired-pilot-2026-12-12) governs the lab.
