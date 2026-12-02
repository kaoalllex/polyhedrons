# Strategy review 2026-12-02, final (cycle step 3, roles swapped): consolidate, then S1 at (8, 4) by two symmetric slices and the known arrangements; pause if negative

Inputs: the Codex draft `strategy-review-2026-12-02.md` (`3770316a`), my cross-review `-claude.md` and its checks
(`strategy-review-2026-12-02-checks/`, session checks, not ledger evidence), Mizhaev's preprint (arXiv:2611.28066, PDF).
Prices and credences are planning judgments (NUMERICAL / CONJECTURE).

## Owner digest
1. **Next target: S1 at eight faces and genus 4, (8, 4)**, after consolidation. A verified one passes your filter (new genus beyond Mizhaev's Theorem 1, first non-equivelar face-neighbourly polyhedron); the chance is low (~10 %), the price is one session and minutes of compute.
2. **The draft's C4 search is sound but over-budgeted:** 112 classes, formulas ~0.2 s each; budget one session and <= 0.25 core-h instead of 3 core-h. The free Klein-four slice (201 classes) and the two known arrangements at E >= 42 join the same item.
3. **If every unit is UNSAT-SOLVER / INFEASIBLE:** (8, 4) is parked on these slices and the project pauses after consolidation.
4. **Consolidation:** Theorem 1 recorded (it pre-empts the side-track note's novelty), the |Aut(M)| and strata-count errata, stale ROADMAP rows.
5. **Your approval now:** §2 (week plan), §3 (`STRATEGY.md` text, credences). Later: the one-line permission for item 1's job (8 cores, 10 min).

## 1. Decisions on the disagreements (A accept, R reject; the draft's line, the evidence)
| # | Point | Decision and basis | Label |
|---|---|---|---|
| 1 | Is (8, 4) significant enough (draft:8; Codex's answer to the owner) | A, with the counter-signal recorded: realized face-neighbourly types (tetrahedron, Szilassi, V2, Roest-Vigh) are all equivelar; (8, 4) never is; 0 of 42 071 non-equivelar (8, 3) classes SAT (STATUS 3bo) | CONJECTURE (filter), UNSAT-SOLVER (data) |
| 2 | Theorem 1 scope (draft:6, :20) | A. PDF §2: orientable, embedded, trivalent, simple planar faces, distinct adjacent planes, multi-edges allowed, up to reversal; F in {8, 9}, g <= 3; Table 1: 2, 42 122, 203, as ours. Genus 4 not mentioned | CLAIMED |
| 3 | C4 on both controls (draft:47) | A. Roest-Vigh: preserving C4 in Aut = D4; Mizhaev: reversing C4 = Aut. Solid symmetry differs: D2 for Roest-Vigh, S4 for Mizhaev, so the formula imposes none | EXACT (session) |
| 4 | Completeness and the bound 19 548 (draft:37-45) | A. Own construction = census filter at genus 3 (38 = 38); genus 4: 19 548 bound, 16 092 invariant, 1792 valid, 112 classes (11^4 10^4: 42, 12^4 9^4: 70), all Aut = C4 with a reversing generator | PROVED-1, EXACT (session) |
| 5 | Budget 1 + 2 core-h, price-then-project gate (draft:30-31) | R. 8-class price: mean 0.21 s, max 0.30 s, all UNSAT-SOLVER (`price_8_4.out`); one pass, <= 0.25 core-h | NUMERICAL |
| 6 | Klein four in reserve (draft:82) | R. Run now: 201 classes, bound 146 124 confirmed, genus-3 control 25 = 25 with Roest-Vigh's map; ~1 core-min | EXACT (session) |
| 7 | Opus high for the enumeration (draft:30) | R. The review's class lists plus the genus-3 census equality expose a coverage error; Sonnet medium, Opus high for a SAT | - |
| 8 | Stop rules (draft:30-33) | A + additions: count mismatch -> stop; TIMEOUT -> one 600 s retry; genus checked beside `--all-pairs` (`verify_candidate.py`:65-66 checks pairs only); pause after a negative | - |
| 9 | Arrangement arm (new, cross-review) | A. E-261113-03's four SOLID cells returned the known map at E >= 30 and were never asked for E >= 42 (`code/solid_cpsat.py`:168); seconds | - |
| 10 | |Aut(M)| claim (draft:90) | A. Mizhaev: |Aut(M)| = 16, 32 survivors in two words; Roest-Vigh 128 = 128. Coverage proof unaffected | EXACT (session) |
| 11 | Note, O4, vertex-word run, nine faces 0.28 (draft:7, :83, :94) | A as drafted | CONJECTURE |

## 2. Week plan (for `ROADMAP.md`; replaces the 2026-11-23 plan; branch `lab/2026-12-02` after the end-of-week PR of `lab/2026-11-23`)
Rules: <= 10 cores, 8-10 shards, no proofs (every UNSAT is UNSAT-SOLVER), PLAN and tests first; jobs <= 50 min wall the lab launches after a one-line permission; elapsed budget and stop reason in every manifest; success only as in §3.
1. **(8, 4) symmetric slices and the known arrangements** (one experiment, PLAN first; explore, J 2; 2 2 2 1 2; tests the new (8, 4) hypothesis).
   * Arm A, first test (stage A): the C4 = <(0123)(4567)> and free Klein-four families (the review's construction,
     `reviews/strategy-review-2026-12-02-checks/c4_slice.py` K4, or a reimplementation; classes by the `census.py` canonical code). At genus 3
     each equals the E-261123-01 census filter (38, 25 classes), both known maps in C4, Roest-Vigh's in V4; at genus 4, 112 + 201 classes, code for
     code equal to `C4_classes_8_4.json`, `V4_classes_8_4.json`. Any mismatch -> stop, lead.
   * Formulas: the E-261123-01 plain formula (9 elements, code orientation), kissat seed 0, cap 60 s, no proofs, 8 shards, the runner's pinned and
     convex controls; genus-3 statuses reused (C4 2 of 38 SAT, V4 1 of 25). TIMEOUT -> one 600 s retry, then an open ID for the lead.
   * Arm B: `code/solid_cpsat.best_solid(target_edges=42, edges_at_least=True, max_runs=3)` on Roest-Vigh's and Mizhaev's planes and the four SOLID
     cells of E-261113-03, cap 60 s each; control: `target_edges=36` returns each known solid.
   * Tree: a SAT model -> the existing bridge -> success check -> `candidate-check`, report to the owner; a model not realized -> lead with the class
     ID; a SOLID -> exact verifier, success check, `candidate-check`. All UNSAT-SOLVER / INFEASIBLE -> (8, 4) parked at formula scope on these
     slices (planning, not a negative result); the project pauses. No free-C2 slice, full (8, 4) census, genus 5 or nine faces without a new review.
   * Budget: one session; <= 0.25 core-h (expected ~0.02); one job <= 10 min wall on 8 cores. Lab: Sonnet, medium / Codex gpt-6.1-sol, medium;
     a SAT or SOLID conclusion: Opus, high / Codex gpt-6-astra, high (a new geometric object is possible).
2. **Consolidation remainder** (no compute; may share item 1's session): dated erratum in E-261123-02 `CONCLUSION.md` and `PLAN.md` (the
   |Aut(M)| claim, K2); `paper/OUTLINE.md` B1-B3, B9 cite `L:mizhaev2026b` as prior work. Lab: Sonnet, medium / Codex gpt-6.1-sol, medium.

Deferred: the free-C2 (8, 4) slice (pruned enumerator and a genus-3 control of 790 first; lead decision), O4 replays, the vertex-word run (D = 0).
Parked: nine faces (O5), with all their deferred items unchanged.

## 3. `STRATEGY.md` text and credences
* §1, under "Focus", replace the O5 and "First" bullets by:
  * "**Current (owner, 2026-12-02, lead review 2026-12-02 final): S1 at eight faces and genus 4, (8, 4)**: eight mutually adjacent planar faces,
    cubic, embedded, (V, E, F, chi) = (28, 42, 8, -6). It lies outside Mizhaev's Theorem 1 (F in {8, 9}, g <= 3; CLAIMED) and cannot be equivelar,
    while every realized face-neighbourly type so far is. One bounded route: the complete C4 and free Klein-four map slices (112 and 201 classes) by
    plain formulas and the two known arrangements at E >= 42; one session, <= 0.25 core-h. If every unit is UNSAT-SOLVER or INFEASIBLE, (8, 4) is
    parked at formula scope on these slices and the project pauses after consolidation; another family (free C2, a full census) needs a lead review
    with a genus-3 control and a price. Success is only `verify_candidate.py FILE --all-pairs` PASS with (V, E, F, chi) = (28, 42, 8, -6) (the
    arrangement arm: eight faces, genus >= 4), then `candidate-check`."
  * "**Nine faces (S1, genus free): parked (owner, 2026-11-23, decision O5)** after both gates closed (E-261123-01, STATUS 3bo; E-261123-02, 3bp);
    not refuted. The symmetric route ended at genus 4 and P6 at the equivelar slice; P3-sym parked; mirror families only by plain formulas; no
    nine-plane sampling night without a rung-below rate; the C2 (9, 5) remainder deferred. A return needs the owner and new evidence."
* Side track, after "The note is deferred": "**Pre-empted (2026-12-02):** Mizhaev's Theorem 1 (arXiv:2611.28066; DRAT-checked certificates in his
  archive, CLAIMED) classifies the cubic (8, 2), (8, 3) and (9, 3) cases; our counts (2, 42 122, 203) and the two survivors agree. A write-up of
  the side track would be an independent replication, cited as such."
* Log: "2026-12-02 (owner's approval of `reviews/strategy-review-2026-12-02-final.md`; Codex drafted, Claude cross-reviewed): consolidation
  (Theorem 1 recorded, the side-track note pre-empted, two counting errata); next target S1 at (8, 4) by the C4 and free Klein-four slices and the
  known arrangements, one session, then a pause if negative; credences (8, 4) 0.35 (new), (8, 2) and (9, 3) 0.01 / 0.99. Stance, S0 parking unchanged."
* Credences (CONJECTURE): **(8, 4) S1 exists 0.35** (new: (8, 3) exists with 8 extra edges, (8, 4) has 14; against: never equivelar, 0 of 42 071
  non-equivelar (8, 3) SAT); **(8, 2), (9, 3): 0.01 / 0.99 / 0** (were 0.02 / 0.98 and 0.03 / 0.97: an independent DRAT-checked pipeline agrees,
  CLAIMED); nine faces 0.28, (10, 4) 0.10 / 0.50 / 0.40, S6 (10, 3) 0.25, relaxed twelve faces 0.40, S0 0.20 / 0.55 / 0.25 unchanged (no new datum).

## 4. Applied at approval (this session)
`STRATEGY.md` (§3 text, log), `ROADMAP.md` (focus header, §2 week plan, the (8, 4) scenario row and credences, the stale S6 (10, 3) and nine-face
rows), `STATUS.md` (focus, §6 literature line, the 68 + 1 strata count and the |Aut(M)| wording at 3bo / 3bp), `literature/README.md`
(`mizhaev2026b`), a hypothesis file for (8, 4) and an idea file for arm B, the root `CLAUDE.md` / `AGENTS.md` focus sentence, `CONTINUE_PROMPT.md`,
the local `TODO.md`. One commit on `lab/2026-11-23`, no push.

## 5. Owner decisions
Approved by the owner as written (2026-12-02); this session applied §4; the experiment, the PR and any push wait for the owner.
