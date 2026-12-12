# Cross-review of the 2026-12-09 draft (Claude, step 2): accept with fixes, but run no CP-SAT genus-10 search
1. **Value.** For cubic all-pairs 12-face surfaces, Euler gives g ≥ 6, and P1/P2 give g ≤ 11 (CLAIMED, plus exact checks in this review). A targeted search on 9 December found no published example of genus ≤ 10, so a genus-10 example would lower the known upper bound by one. A single example is an incremental result. A *method* would be a local move whose genus change is predicted in advance and that works again on a second solid.
2. **The six cases are confirmed by an independent exact recount.** Each parent has 24 directed moves. Each crosses exactly one triple point, and each flips exactly one of the 495 4×4 signs. The flipped quadruples form three D2 orbits of four, and the draft's representatives are correct. The two parents and the six neighbours are 8 pairwise non-isomorphic arrangements, and every neighbour has trivial symmetry.
3. **Overlap with the published search.** The pinned README ties the cell variables by symmetry (L85) and counts D2-symmetric surfaces (L38). None of the six is D2-symmetric, so none of them can appear in a D2-type search. Two things stay open: whether the 175-type lower-genus exclusion (L41) used tied or free cells, and whether it covers the parents.
4. **Decisive measurement.** The repository's CP-SAT model was given free cells, no hint and E = 96. It found no surface on either parent in 240 s (one worker) or in 120 s (eight workers). Yet each parent arrangement carries at least 10 exactly verified genus-11 surfaces. The draft's 90 s discovery gate would therefore fail, and, by forecast, its 60 s E = 90 units would end as timeouts.
5. **What does work.** Planted controls pass: the model accepts the published solids at 4–5 runs (0.65 s) and rejects them at 3 runs (0.015 s). The D2-tied model finds both symmetric solids in 47–118 s. A new fact: counting inside cells, in each arrangement the P2-type solid lies inside the P1-type one, which has 8 more cells. README L40 states the reverse; that matches only a complement count, and the convention is unresolved. The 8 cells form four 2-cell patches. Each patch alone, removed from the larger solid or added to the smaller one, keeps genus 11 and all 66 pairs.
6. **Fix to the week plan.** Item 1 keeps the registration and planted controls but drops its discovery gate. Item 2 changes from a solver search to an exact enumeration of connected ≤ 4-cell patches added to or removed from the four symmetric solids: about 3,000 per solid at 0.01 s each, about 0.05 core-h (projected from a 30-candidate timing sample). Its positive control is the set of 2-cell moves above. Success is any all-pairs surface with E ≤ 90. This is the draft's reserve item 3, now given a measured control.
7. **Strongest objection to my recommendation.** A negative at radius 4 says little about genus 10 in other arrangements, and the prior chance of a hit is low. A better engine might make the whole-arrangement route viable (SAT with lazy face clauses, as the author used, or longer multi-worker caps); I did not test that.
8. **What would change this verdict.** If an engine rediscovers a parent unaided with free cells within about 60 s, search the parents directly. If the author confirms that the parent exclusions used free cells, run the enumeration on the six neighbours instead. If the enumerator fails its control, keep the pause.
9. **Cost and scope of this review.** About 0.8 core-h of review checks (each ≤ 4 min wall, ≤ 9 cores). None of the CP-SAT checks asked for E ≤ 90. The exact scans of D2-invariant ±8-cell changes (1,041 unions) admitted any genus and found two valid surfaces, both with E = 96. The 30-patch timing sample also admitted any genus, and its outcome was not recorded. No ledger file was changed.

## 1. Scientific value (point 1)

* Bounds: E = 3(F − 2 + 2g) = 30 + 6g ≥ 66 gives g ≥ 6, and V ≤ 2E/3 gives the same bound without cubicity (PROVED-1). The upper bound g ≤ 11 rests on P1/P2. Their bytes match the draft's hashes, and here they were checked by an exact cell-selection replay (`ladder_exact.verify`, V_E_F_chi (64, 96, 12, −20), EMBEDDED, all pairs). Label: CLAIMED plus a review-session exact check, not EXACT until it is replayed by verify_all.
* Nothing stronger was found (CLAIMED scope: web search in English and French on 2026-12-09, plus literature-review.md §7). Hashirama1337s excludes symmetric realisations only for the 59 single-adjacency maps (literature-review.md:125). pirozhkov's 59 formulas have not been run (:135). Mizhaev's Theorem 1 covers F ≤ 9. Arseneva et al. (2024) leave the closed-surface question open (:136). The README itself reports no genus-6 solution (L94). Deposits that exist only as data or code are poorly indexed, so a lower-genus example may exist unpublished.
* What a single genus-10 example gives: upper bound 10, one new arrangement type, x = 24 excess runs instead of 30. It says nothing about S0 (S0 needs x = 0 and every multiplicity equal to 1) and shows no mechanism, because the solver re-selects the whole solid.
* What would show a reproducible way down. The genus-10 cell set differs from a genus-11 solid by one connected patch C. The draft's identity Δg = χ(S∩C) − 1 (for an addition; removal is symmetric) matches a direct recount. The same patch type, written down before the test, also works on the other parent or on a second solid. Only that sequence earns sustained work (agreeing with draft L107).

## 2. The six cases (point 2): independent recount

Method: my own code, with exact Fractions and nothing reused from the draft. It takes the planes from the pinned P1.json/P2.json (SHA-256 c84bb82f…, 7d1900d7…, equal to the draft's). For each plane i, the critical offsets are n_i·v over all 165 triple points v of the other planes. In each direction the move crosses the nearest offset and stops at the midpoint of the next interval; the "one unit beyond" rule was never needed. All 495 4×4 and 220 3×3 signs are recomputed after each move. Orbits are taken under the plane permutations of (x, y, z) → (sx, ty, stz).
* Each parent: 24 directed moves. Each crossed offset carries exactly one triple, so exactly one degenerate configuration is crossed. Exactly that one 4×4 sign changes, the other 494 keep their sign and are non-zero, and the 3×3 normal signs do not change.
* The 12 flipped quadruples form 3 orbits of 4. The lexicographically least representatives equal the draft's: P1 (0,1,4,8), (0,4,8,11), (0,5,6,7); P2 (0,1,2,9), (0,1,4,8), (0,7,10,11). A class is fixed by its flipped quadruple, not by the plane that moved: up to three directed moves flip the same quadruple, and every move flipping it gives the same chirotope. The label (0,1,4,8) occurs for both parents but names two different arrangements.
* Comparison across parents: I computed a canonical form of the crossing order along all 66 lines (up to relabelling and reversal; an arrangement invariant, blind to mirror images and reorientation). It gives **8 distinct classes among the 2 parents and 6 neighbours**: no two cases coincide, and no case equals a parent. The number of labellings that attain the minimum is 4 for each parent (exactly D2) and **1 for each neighbour**. So no neighbour is a D2-symmetric type in any realisation (review-session exact computation; the argument is PROVED-1).

## 3. Overlap with the published 175 (point 3)

* Primary source: the pinned README (commit 6f45447, the only commit). L85: "Symmetry ties the cell variables together". L38: "carries exactly two D2-symmetric face-neighbourly surfaces". L41: "in 175 nearby arrangement types that carry a solution, the solver proves that no face-neighbourly surface of lower genus exists". L90: the search code is unpublished. The method therefore restricts the *surface*, not only the planes. Whether the L41 exclusion kept the ties is not stated.
* Our six have trivial symmetry (§2), so they cannot be types of a D2-symmetric family. If the 175 are D2 types, as the method suggests, the six are not among them. With no list published, identification is impossible either way.
* Still open (unresolved; the answer needs the author or the code): (a) whether the 175 exclusions used tied or free cells; (b) whether the parents' own types are among the 175; (c) what "nearby" means. Draft L8 says that "an unrestricted repeat on the original planes [is] a poor first test". That presumes (a) means free cells, and the README does not say so. The genus-11 surfaces without D2 symmetry found here (§4) lie outside the L38 count, which illustrates the gap. Asking the author is an outward step, so it is for the owner.

## 4. Feasibility (point 4)

Implementation (file:line):
* Asymmetric surfaces are admitted: one free Boolean per bounded cell, no ties (`code/solid_cpsat.py:79`).
* Five runs is unrestricted: there are at most 9 bounded segments per line, hence at most 5 runs (PROVED-1). But `stage_a.py:54-55`, reused by arm B (`armb.py:1-3`), hard-codes `max_runs=3` and `edges_at_least=True`. Reused as is, it would reject both positives, and with "E ≥ 90" it would close a unit as SOLID on an E = 96 surface. The lab must call `best_solid(target_edges=E, edges_at_least=False, max_runs=5)` directly and keep stage_a's exact `verify` and its V_E_F_chi assertion (`stage_a.py:58-64`).
* All 66 pairs are forced (`solid_cpsat.py:169-170`). Disk faces come from per-plane χ = 1 (:159), flow connectivity (:166) and the no-pinch clauses (:151-155); simplicity is then checked exactly by `verify`.
* Line orders: `pilot.arrangement` is already exact (Fraction sorting with a float cross-check that raises; `E-261103-05…/pilot.py:52-96`). `code/solid_first.Arrangement` sorts floats (`solid_first.py:46`), and the lab must not use it.
* Scope: E = 90 *exactly* leaves genus 6–9 untested on the same arrangement. Prefer E ≤ 90, i.e. g ≤ 10 (needs a one-line `<=` option), or state the scope.

Measured in this review, CP-SAT with one worker unless stated (not registered controls):

| Check (12 planes, 165 bounded cells) | Result |
|---|---|
| exact arrangement build and Tables | 0.05 s and < 0.01 s (`stage_a.OVERHEAD` allows 30 s) |
| planted published solids, ≤ 4 or ≤ 5 runs / ≤ 3 runs | OPTIMAL in 0.65 s, verify (64, 96, 12, −20) / INFEASIBLE in 0.015 s |
| free discovery, E = 96, ≤ 5 runs, P1 and P2, 240 s | UNKNOWN, 0 solutions (both) |
| the same with 8 workers, P1, 120 s | UNKNOWN (960 core-s) |
| the same with ≤ 3 runs, 120 s | UNKNOWN on both (neither found nor refuted) |
| E = 96 within Hamming radius 8 or 12 of the published solid (itself excluded), 120 s | UNKNOWN in all 4 runs, though valid solutions lie at distance 2 and the model accepts them when they are planted |
| published solid as hint | 3.9 s (returns the hint) |
| D2-tied cells, E = 96, enumerate | P1 arrangement: P2-type at 59–63 s, P1 at 118 s; P2 arrangement: P2 at 47–52 s, P1-type at 62 s; exhaustion not proved at 125 s |
| exact check of D2-invariant ±8-cell changes | P1 − 8 cells = P2-type (74 ⊂ 82); P2 + 8 = P1-type (70 ⊂ 78); the difference is four 2-cell components. Each one alone, removed from the larger solid or added to the smaller, gives an EMBEDDED, all-pairs (64, 96, 12, −20) surface that the model accepts when planted. That is 4 + 4 per arrangement, none D2-symmetric (the change is two free orbits of 4 cells), so each arrangement carries at least 10 genus-11 surfaces. These are CANDIDATES, not results; no candidate-check was run |
| connected patches on P1's solid, sizes ≤ 3 / ≤ 4 | 1,107 / 2,989 (additions plus removals); 0.009–0.015 s per exact check (timing sample of 30, no E filter) |

Budget. On paper the draft fits: 2 × 90 + 6 × 60 = 540 core-s, plus about 1 s of measured build, within 900 core-s and 10 min wall. The content does not work: the control fails at its cap, and the job stops at item 1. Forecast, not measured: the six E = 90 units at 60 s would end UNKNOWN. The model cannot find known feasible E = 96 solutions in 120–240 s, even at radius 8, and no enumeration closed within 125 s, so infeasibility proofs look further out still. The patch enumeration below is priced from measurement: about 4 seeds × 3,000 × 0.015 s ≈ 3 core-min.

## 5. Verdict and week-plan diff (point 5)

**Accept with fixes.** Do not fund the CP-SAT search on the six neighbours. Keep item 1 without its discovery gate, and replace item 2. Items 4–6 and the parks are unchanged. Planning judgments follow; the recommendations are untested.

| Item | Proposed text | Budget, stop, lab |
|---|---|---|
| 1. Register and control (replaces draft row 1) | Attribution, CC BY 4.0 and the two hashes; convert once; exact replay of P1/P2 through verify_all. Record the planted acceptance at ≤ 4 runs and rejection at ≤ 3 in `best_solid`. Record the measured nesting (inside cells: P2-type ⊂ P1-type) and its disagreement with README L40 as a question for the author, not as an erratum. No unaided-discovery gate and no target job: the free model's discovery limit at 12 planes is recorded as a measured limitation (this review, §4). | One session, no compute beyond seconds. Sonnet 5.5 medium / Codex gpt-6.1-sol medium. |
| 2. Explore: local patches on the genus-11 solids (replaces draft rows 2 and 3) | H: one facet-connected patch of ≤ 4 bounded cells, purely added to or purely removed from one of the four D2-symmetric solids (P1- and P2-type in each parent arrangement, exact `pilot.arrangement`), gives an EMBEDDED all-pairs surface with E ≤ 90. Seeds are built without CP-SAT: each published solid by exact ray parity at the cell centroids, and its partner by the exact D2-invariant ±8-cell scan. For every valid patch record χ(S∩C), the predicted Δg and the recounted Δg. Positive control (gate): the 4 + 4 genus-neutral 2-cell moves per arrangement are recovered with Δg = 0. Negative control: the same enumeration on the eight-face genus-3 solids returns no genus-2 surface (Mizhaev Thm 1, CLAIMED). | 8 shards; ≤ 0.05 core-h expected, cap 0.25 core-h and 10 min wall. A hit goes to candidate-check, and the patch type is predicted on the other parent before it is tested. No hit means: no genus ≤ 10 surface within one facet-connected ≤ 4-cell pure addition or removal from the four seeds (family scope). Then (12, 10) parks, and the six neighbours wait for an author answer or a hit. A failed control means stop and keep the pause. Sonnet 5.5 medium / Codex gpt-6.1-sol medium; Opus 5.5 high / Codex gpt-6-astra high for a candidate. |

Re-entry rule for any whole-arrangement solver search: an engine that rediscovers a parent with free cells, unhinted, within the unit cap on ≤ 8 cores. Until then the six neighbours (and the parents) are not run. If they are run later, the parents go first: control and target then share one arrangement, and README L85 leaves their asymmetric surfaces uncovered.

## Scores where I disagree (T D F G R, J)

| Candidate | Draft | Cross-review | Reason |
|---|---|---|---|
| Wall-crossing CP-SAT search (draft new 1; override of I-261101-08, E-261101-16, H-261101-08) | 2 2 2 2 2, J 2 | 1 1 0 1 2, J 2 | The cheap test (unaided control) fails at its cap (§4). The likely outcome is a timeout that changes no plan, so T + D = 2 < 3 and it fails the ROADMAP gate. |
| Patch enumeration (draft new 2, Euler identity of a cell attachment) | 2 1 1 2 2, J 2 | 2 2 2 1 2, J 2 | It now has a measured positive control and costs minutes. A hit carries its own mechanism, and a miss parks the local route. |

## Points on the draft (file:line)

* Draft L8 and L42: "poor first test" on the original planes, and "lower-genus exclusion". Both rest on README L41, which does not say the cells were free; L85 suggests they were tied (§3).
* Draft L42, "nested P1/P2-type solids differing by eight cells", is confirmed in size. The draft gives no direction. Counting inside cells, the measured direction is P2-type ⊂ P1-type; README L40 states the reverse, which matches only the complement count (83 ⊂ 91 of 165). This is unresolved and does not affect P1/P2 validity.
* Draft L52: the 90 s unaided discovery gate cannot pass with this model (§4). The planted half passes.
* Draft L53 and L59: E = 90 exactly. Prefer E ≤ 90, and send any g = 6 surface to `--target S0`.
* Draft L53: "match the line orders" is already met by `pilot.arrangement`; name it explicitly and forbid `solid_first.Arrangement`.
* Draft L95: scores as in the table above. Draft L99–L102: I agree (equivelarity premise retired, 0.40 forecast retired on registration, other credences unchanged). For (12, 10) I would state no credence. The claimed D2-tied exclusions in 175 types weigh only against symmetric genus-10 surfaces nearby.

## Reproduction

The scripts and their logs are in `reviews/strategy-review-2026-12-09-checks/`, untracked: walls.py for §2; timing.py, planted.py, local.py, tied2.py, orbits*.py and price.py for §4. Each takes the path of a pinned P1/P2 file and loads the unchanged `code/solid_cpsat.py` source. That source is patched in memory only for no-good enumeration, cell fixing, worker count, D2 ties or a Hamming radius. The final session decides whether to commit them.
