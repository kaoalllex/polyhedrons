# Strategy review, 10 December 2026 | Draft for owner discussion

## Owner digest

1. **Verdict: the strategy holds, and its own stop rule fires.** E-261209-01 is a complete controlled miss at 0.04
   core-h. STRATEGY §1 says this parks the family. S1 at (12, g ≤ 10) has no funded route left. Default: pause.
2. **Why the small patches failed** (EXACT, from the recorded per-patch data): each of the 164 valid boundaries with
   genus ≤ 10 loses at least one of the 66 pairs.
3. **Review checks sharpen this** (CP-SAT OPTIMAL, solver level, no certificate, planning only). Consider any valid
   solid in the P1 or P2 arrangement that moves at most K of the parent's single adjacencies (44 on P1, 48 on P2),
   with cells otherwise free. Then E ≥ 96 for every K ≤ 8. Each level took at most 2.5 min. So lowering the genus
   there means moving many single adjacencies at once.
4. **The unrestricted problem is out of CP-SAT's reach:** UNKNOWN at 150 s (P1, E = 96 and E ≤ 90). Minimising
   from the hint, CP-SAT found only another genus-11 solid on P1 and nothing on P2 in 240 s. Each K step costs
   about ×2 in time, and the full problem is K = 44 or 48.
5. **Decision for the owner:** (a) pause, which is my default; (b) one session piloting a new SAT encoding, scored on
   the K ladder above as its known answers. That is the only route to a complete answer on these arrangements.
   (c) Separately: contact the author (three questions, below).
6. **First item:** ledger consolidation, one lab session, no compute. No credence moves except retiring the
   relaxed 0.40 row, which was already approved on registration.

## Week plan (ready to paste into ROADMAP)

| Priority | Test and decision | Budget, kill rule and lab |
|---|---|---|
| 1. Ledger consolidation | STATUS: header to 2026-12-10. Add section 3br for E-261209-01 (≤ 8 lines) with the pair-loss tally and the review's K ladder (planning only). ROADMAP:296: retire the 0.40 relaxed row (witnessed at g = 11, registered). H-261101-08 to supported (external witness, EXACT replay). I-261209-01 to tried. Commit `reviews/strategy-review-2026-12-09-checks/`, which the approved final review cites (final:7) but git does not track. | One session, no compute. Sonnet 5.5 medium / Codex gpt-6.1-sol medium. Kill: none. |
| 2. Explore, only if approved: chamber CNF pilot (N1) | Question: can a CNF of the 165-cell problem with lazy face connectivity decide fixed 12-plane arrangements beyond CP-SAT's reach? R-a: Röst–Vígh's 8 planes, E = 36 found unaided and E ≤ 30 INFEASIBLE (agrees with Mizhaev Theorem 1, CLAIMED). R-b: P1 and P2 at K = 1, 2, 4, 6, 8, deciding E ≤ 90 INFEASIBLE in agreement with CP-SAT and at least as fast at K = 8. R-c: P1 free (K = 44), E = 96 found unaided within 10 min on 8 cores. Target: free E ≤ 90 on P1, then P2. | One prep session plus ≤ 0.5 core-h after a one-line owner permission. The planted P1/P2 selections must be accepted, and must be rejected at 3 runs per pair. Kill: a disagreement with CP-SAT or a rejected planted selection gets one fix, then parks. A slower R-b or an R-c timeout parks the engine and records the largest K reached. Opus 5.5 high / Codex gpt-6-astra high: a new encoder can silently over-constrain, and every negative rests on it. |

Follow-up tree for item 2, no lead needed. SAT at E ≤ 90 goes to candidate-check (Opus 5.5 high / Codex gpt-6-astra
high); success is `verify_candidate.py FILE --all-pairs` PASS at F = 12, E ≤ 90 (g = 6 also `--target S0`). INFEASIBLE
on both free targets is UNSAT-SOLVER at arrangement scope, no proofs, and parks S1 (12, ≤ 10) on the published
arrangements. Anything beyond P1/P2 (wall neighbours, other D2 arrangements, D2-tied replication) returns to the lead.

Answers to "For the lead" (CONTINUE_PROMPT.md:15):
* **Larger or mixed patches: no.** The K ladder already covers mixed changes of any size that move at most K single
  adjacencies (point 3). A lab rerun would add nothing that changes a decision. T + D = 2.
* **Author contact: recommended; the owner decides and sends it.** Three questions: (1) were cells D2-tied in the
  lower-genus search of the 175 types, with a per-type coverage list? (2) Are the P1/P2 arrangements among the 175?
  (3) Which nesting does README line 40 mean (we find P2-type inside P1-type)? The answers set item 2's novelty scope.
* **Free-cell coverage and parent membership:** unresolved until the author answers or item 2's R-c passes.

## Evidence since the previous review

* **E-261209-01** ([CONCLUSION](../experiments/E-261209-01-genus-reduction-patches/CONCLUSION.md)): stage 1 EXACT
  (P1/P2 all-pairs PASS (64, 96, 12, −20) in `verify_all`); stage 2 EXACT computation at family scope: 11,468 patches,
  798 valid, 16 embedded all-pairs, all neutral at genus 11; controls passed; 0.04 core-h.
* **Pair-loss tally** (EXACT, review tally of `results/full/shard*.jsonl`): 164 valid boundaries reach genus ≤ 10
  (genus 8: 4, genus 9: 16, genus 10: 144). None keeps all 66 pairs.
* **Review checks** (`strategy-review-2026-12-10-checks/`, 4 CP-SAT workers per process, ≤ 8 cores; NUMERICAL timings).
  All use the repository model of E-261209-01 stage 1: ≤ 5 runs per pair, all 66 pairs, one disk face per plane,
  vertex manifold patterns. Its constraints are necessary conditions, and the planted P1/P2 selections pass it.
  So OPTIMAL 96 bounds E from below in each family (solver level).
  * C1, `lazy.py`: free cells, connectivity lazy. UNKNOWN at 150 s on P1, for both E = 96 and E ≤ 90. The 12-09
    checks, untracked, add: free UNKNOWN at 240 s (1 worker) and at 120 s (8 workers); with D2-tied cells, the first
    E = 96 solid took 59 s and the enumeration was still UNKNOWN at 120 s (`tied2_P1.log`).
  * C2, `lns.py`: hint plus Minimize(runs), 240 s. P1: FEASIBLE at 96, a new D2-asymmetric genus-11 solid of 78
    cells, 4 cells from P1, embedded and all-pairs; no E < 96. P2: UNKNOWN; the hint was not even returned.
  * C3, `freeze.py` and `frozen_min.py`: the run histograms match the published ones (P1 44/16/4/2, P2 48/12/0/6).
    Freezing the four cells around every single-interval 1-cell leaves 48 free cells on P1 and 20 on P2. Result:
    OPTIMAL 96 in 0.16 s, returning the parent.
  * C4, `pinned_min.py`: only the 80 (P1) and 112 (P2) single-interval 1-cells are required to stay edges; all 165
    cells free. OPTIMAL 96 in 0.21 s.
  * C5, `release.py` and `budget.py`: a K ladder, one Boolean per single pair and at most K pins dropped.
    * K = 1 as 92 separate units: all OPTIMAL 96, each ≤ 0.27 s.
    * As one model: K = 1, 2, 3, 4, 6 took 0.5, 2.6, 3.5, 6.9 and 24 s on P1, and 0.5, 1.9, 2.8, 7.2 and 16 s on P2,
      all OPTIMAL 96. K = 8: OPTIMAL 96 in 146 s (P1) and 78 s (P2). K = 10 at a 200 s cap: P1 UNKNOWN, P2
      FEASIBLE at 96, not proved optimal (solver-limited).
    * At K = 2, 6 and 8, other genus-11 solids 2 cells away were returned. Discovery works inside the ladder.
* **No new literature scan.** The 12-09 window closed the day before.

## Scores (planning judgments, CONJECTURE; T D F G R as in ROADMAP; J = jump; cost = to the first parking decision)

Groups are exactly the rows of the [12-09 table](strategy-review-2026-12-09.md), which is keyed to the 12-02 table.
Only the overrides and new rows below differ. Inventory: 119 open ideas, 29 open hypotheses, 21 planned experiments
(`map/graph.json`).

| Candidate | T D F G R | J | Cost to first kill |
|---|---|---|---|
| N1 chamber CNF pilot (item 2; H-261029-02 is its hypothesis) | 2 2 2 2 2 | 2 | one session, ≤ 0.5 core-h |
| K ladder pushed to the cap by the lab (about ×2 time per step) | 1 1 2 0 2 | 2 | ≤ 1 core-h; below gate, K = 8 decided, K = 10 solver-limited at 200 s |
| Mixed or larger patches on the four seeds (I-261209-01 extension) | 1 0 2 0 2 | 2 | subsumed by C5 for ≤ K moved singles |
| Whole-arrangement CP-SAT on P1/P2 or the six wall neighbours (parked 12-09) | 1 1 0 1 2 | 2 | re-entry gate failed again (C1, C2) |
| Arrangement-first E-261101-16, I-261101-08 (S0 form, parked) | 1 1 1 2 2 | 2 | after N1 passes |
| Eight-plane deletions I-261116-06 (serves the parked (8, 4)) | 2 1 1 1 2 | 0 | one (8, 3) batch |
| E-261101-08 relaxed S1 at 12 faces | superseded | 0 | answered externally at g = 11 |
| H-261101-08 (structured arrangement, ≥ 54 pairs) | supported | – | P1/P2: 66 pairs, D2 free on the planes |
| Author contact (process, owner) | – | – | zero compute |
| Parked-target groups (nine faces, (8, 4), S5, S6, S0) | as on 12-09 | 0 | unchanged, no new evidence |

## Proposed queue (in order)

1. **Ledger consolidation** (exploit, no compute), as in the week plan.
2. **N1 chamber CNF pilot** (explore). Hypothesis: a CNF with lazy connectivity decides P1/P2 at K = 44 or 48, where
   CP-SAT stalls. Cheapest falsifying test: R-b at K = 8, against the CP-SAT times above. A pass gives a complete
   arrangement-scope decision on the only arrangements known to carry all 66 pairs. A failure parks S1 (12, ≤ 10)
   for the laptop until there is new evidence. Budget: one session plus ≤ 0.5 core-h. Stop at the first failed rung.
3. **Author contact** (owner, zero compute). It changes item 2's novelty scope, not its controls.
4. **Pause.** This is the default if item 2 is not approved or is killed. Nine faces, (8, 4), S5, S6 and S0 stay
   parked, as in STRATEGY §1.

Single first item: item 1.

## New ideas (untested proposals, not evidence)

* **N1, chamber CNF with lazy connectivity** (SAT modulo graphs as in MonoSAT; lazy clause generation). Cells, 1-cell
  parity, vertex manifold patterns, run starts, a totalizer on runs, a pseudo-Boolean χ = 1 per plane; connectivity cuts
  added incrementally (CaDiCaL through pysat; kissat installed). Why: CP-SAT propagates the run cardinality and the χ
  equalities poorly, and the eager flow adds integers on every 2-cell link. Benchmark: the K ladder (C5).
* **N2, symmetry halving** (orbifold, Riemann–Hurwitz bookkeeping). The author tied cells under D2; one tied half-turn
  leaves about 85 orbit variables. A genus-10 surface with one half-turn has 22 − 4h fixed points, h the quotient
  genus (PROVED-1 parity, not a construction). Cheapest test: N1's engine on P1 with one half-turn tied.
* **N3, the K ladder as a distance** (fix-and-optimise LNS from operations research; C3–C5): the number of single
  adjacencies relocated from a known all-pairs solid. It gives scoped, complete solver-level neighbourhood statements
  for any future witness at seconds per level, and a power rung for any new engine.

## Audit

* **Ledger lag** (no compute to fix): ROADMAP.md:296 still says "0.40 pending registration" (registered 12-09);
  STATUS.md:3–4 is "As of 2026-12-09" with E-261202-01 as latest and no section 3br; H-261101-08 open though
  externally supported; I-261209-01 open after its test.
* **Unreproducible cited evidence.** The approved final review (final:7) cites logs and scripts in
  `reviews/strategy-review-2026-12-09-checks/`, which is untracked (216 KB). Commit it in item 1.
* **Manifest gap.** E-261209-01 CONCLUSION.md:3 records no `manifest.txt` because the shards ran from a one-line loop.
  This breaks PROTOCOL §5. The shard summaries and counts close the gap for this run. Future lab runs use `run.sh`.
* **Weak negative control.** The Röst–Vígh stand-in (PLAN amendment 2026-12-10) has no embedded neighbour at all,
  so it shows only that the enumerator invents nothing. Discovery power rests on the 16 neutral moves, which is
  adequate.
* **Cost.** From 69d27f8b to HEAD the lab changed 10 Markdown files (+88/−12) for one 0.04 core-h experiment. That is
  light. There is no amendment chain and no underpowered verdict, and the miss is scoped correctly
  (CONCLUSION.md:8–9).
* **Follow-up rule.** Larger patches and a lab K ladder fail it: a miss would change no decision.

## Scenario credences (CONJECTURE)

Unchanged, since no new evidence touches them: (8, 4) 0.35; nine faces 0.28; S0 0.20 / 0.55 / 0.25; S5 (8, 2) and
(9, 3) 0.01 / 0.99 / 0 each; (10, 4) 0.10 / 0.50 / 0.40; S6 (10, 3) 0.25.
Retire the relaxed (12, g ≥ 7) 0.40 row: it is witnessed at g = 11 and registered EXACT. (12, ≤ 10) stays
unquantified. C1–C5 bound E only near the two parents and measure solver power. They give no rate over the
arrangement space.

## First three actions

1. Owner: choose between the pause and item 2, and decide on the author contact.
2. Codex cross-review of this draft (cycle step 2). Rerun C3–C5 (seconds) and C1–C2 if disputed.
3. Final version. Then the lab runs item 1, and item 2 only if approved.

## Owner's decisions

Pending discussion.
