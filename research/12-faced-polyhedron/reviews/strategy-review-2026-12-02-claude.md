# Cross-review of the 2026-12-02 strategy draft (Claude; the roles are swapped, Codex drafted)

Draft: `strategy-review-2026-12-02.md` (commit `3770316a`). Checks K1-K6 are session checks, not ledger evidence
(`strategy-review-2026-12-02-checks/`: `c4_slice.py` -> `c4_slice.json` and the class lists, `price_8_4.py` ->
`price_8_4.out`; 6 s and 8 s wall on 8 processes). Planning numbers are CONJECTURE.

## Owner digest

1. **The direction holds, the sizing does not.** Consolidate, then (8, 4) as the one next target; but the C4 slice is 112 classes and its formulas cost about 30 core-s, not 3 core-h.
2. **Theorem 1 scope, checked in the PDF:** closed orientable embedded surfaces, trivalent, simple planar faces, distinct planes for adjacent faces, several edges per pair allowed, counted up to reversal; F in {8, 9}, g <= 3 only. Genus 4 is never mentioned. Table 1 reads 2, 42 122, 203 (the HTML's "22" for (8, 2) is a rendering artefact).
3. **C4 checked on data.** Each known map has exactly one C4 of face type (4, 4): Roest-Vigh's is orientation-preserving inside Aut = D4 (order 8), Mizhaev's is orientation-reversing and is all of Aut. My own construction is complete: at genus 3 it returns exactly the 38 census classes with such an automorphism, both known maps among them. The bound 19 548 is right; the true genus-4 count is 112 classes.
4. **Map symmetry is not solid symmetry.** Roest-Vigh's solid has only D2 (their Theorem 1), so its combinatorial C4 is not geometric; Mizhaev's S4 is. The draft's plain, symmetry-free formula is therefore the right tool.
5. **A counter-signal the draft omits.** Every realized face-neighbourly type is equivelar, and (8, 4) cannot be (84 sides on 8 faces). At genus 3, 0 of 42 071 non-equivelar classes and 0 of the 14 non-equivelar C4 classes are SAT. My planning guess for a verified object from this item: about 10 %.
6. **The |Aut(M)| counterexample holds:** Mizhaev's matrix has |Aut(M)| = 16; the M key keeps 32 labellings in two words. The coverage proof is unaffected.
7. **Changes:** add the free Klein-four slice (201 classes, bound 146 124 confirmed, Roest-Vigh inside at genus 3) and a seconds-long arm on the two known arrangements at E >= 42; one session, <= 0.25 core-h; no two-stage price gate; Sonnet medium, Opus high only for a SAT.
8. **Stop:** all UNSAT-SOLVER / INFEASIBLE -> (8, 4) parked at formula scope on these slices and the project pauses after consolidation; no automatic expansion.
9. **Stopping now without a search is legitimate,** but it gives up a significant object for about one cheap session. I recommend the bounded search.
10. **Credences:** (8, 4) exists 0.35 (new); nine faces stays 0.28; (8, 2) and (9, 3) 0.01 / 0.99 given the external certificates (optional).

## Checks

* **K1, automorphisms of the known maps** (own side-dart code, both senses): Roest-Vigh Aut+ = 8, Aut- = 0 (identity,
  five free involutions, two elements of type (4, 4): D4); Mizhaev Aut+ = 2, Aut- = 2 (the two (4, 4) elements are
  inverse and orientation-reversing: C4). Each has exactly one (4, 4) subgroup (draft line 47 holds). Free Klein four:
  Roest-Vigh yes, Mizhaev no (draft line 82 holds). Realizations (`literature/primary-reads-2026-11-01.md`:48-53, :77):
  Roest-Vigh's solid has symmetry exactly D2, Mizhaev's has C4 = its full map group.
* **K2, the M key** (E-261123-02 PLAN definition, own code): Roest-Vigh |Aut(M)| = 128, 128 survivors, one word; Mizhaev
  |Aut(M)| = 16, 32 survivors, two words of 16. "Exactly |Aut(M)| per map" (`STATUS.md`:667, E-261123-02
  `CONCLUSION.md`:32) is false; the global minimum always survives, so soundness and coverage stand (EXACT count).
* **K3 + K4, the families.** Construction: triple orbits under the fixed group, pair tests (count positive, even),
  matchings invariant under each pair's stabilizer, single-cycle face walks, a coherent orientation, classes by a
  minimum breadth-first code over both senses. Census filter: the 42 122 admissible (8, 3) classes of E-261123-01 with
  an automorphism of either sense in the family.

| Family | genus 3: census filter = construction | genus 3 subsets / passing / bound | genus 4 subsets / passing / bound / invariant / valid / classes | genus 4 profiles; Aut |
|---|---|---|---|---|
| C4 = <(0123)(4567)> | 38 = 38, both known maps | 3003 / 111 / 2115 | 3432 / 172 / 19 548 / 16 092 / 1792 / **112** | 11^4 10^4: 42, 12^4 9^4: 70; all Aut = C4, reversing generator |
| free V4 | 25 = 25, Roest-Vigh only | 3003 / 127 / 9591 | 3432 / 212 / 146 124 / 83 916 / 9616 / **201** | 125 and 76; Aut 4 (200), 12 (1), all preserving |

  Completeness (PROVED-1, this review): in an admissible map vertices are distinct triples and each face pair's edges
  a perfect matching of its triples; an automorphism with face permutation conjugate to the fixed group permutes both,
  and conversely invariant data with single-cycle walks and an orientation define such a map. Every (4, 4) permutation
  and every free Klein four on eight faces is conjugate to the fixed one. The two families are disjoint at genus 4.
  Genus-3 statuses (E-261123-01): C4 2 SAT of 38 (both in 9^8; the 14 classes of 10^4 8^4 UNSAT-SOLVER), V4 1 of 25.
* **K5, price** (`price_8_4.out`): eight C4 classes, four per profile, seed 2612020101, the E-261123-01 plain formula
  (9 elements, ~5480 variables, ~40 200 clauses), kissat cap 60 s: 8 UNSAT-SOLVER, mean 0.21 s, max 0.30 s (NUMERICAL;
  planning only, rerun inside any experiment). Whole C4 slice ~30 core-s; with V4 ~1.5 core-min.
* **K6, sources.** Theorem 1, §2 scope and Table 1 read in the arXiv PDF; §2 also proves that a face triple labels at
  most one vertex (our admissibility). An extended web search found no eight-face face-neighbourly polyhedron of genus 4
  (CLAIMED absence in the searched sources).

## Points

| # | Draft point | Verdict |
|---|---|---|
| 1 | Theorem 1 scope and overlap (lines 6, 20) | Agree. The g <= 3 cut is a choice: (8, 4) meets E >= 28. Our three counts and the two survivors match (CLAIMED for his side) |
| 2 | (8, 4) significance (line 8) | Agree that a verified (8, 4) passes the owner's filter: a new genus for eight faces, beyond Theorem 1, and the first non-equivelar face-neighbourly polyhedron. Add the equivelar counter-signal (digest 5) to the case |
| 3 | Both controls carry the action (line 47) | Agree (K1). Add the D2 / S4 distinction (digest 4) |
| 4 | Bound 19 548 (line 43) | Agree (K4); the true count is 112 classes, all with a reversing C4 generator |
| 5 | Budget 1 + 2 core-h, price-then-project gate (lines 30-31) | Disagree: compute is ~0.01 core-h (K5). One pass, hard cap 0.25 core-h; the cost is the session |
| 6 | Opus high for the enumeration (line 30) | Disagree: the review's class lists and the genus-3 census equality catch a coverage error as a mismatch; Sonnet medium, Opus high for a SAT |
| 7 | Klein four held in reserve (line 82) | Disagree on timing: run it in the same item (~1 core-min); a later review cycle costs more than the run |
| 8 | Stop rules (lines 30-33) | Partly: keep "failed control -> stop"; add count mismatch -> stop, TIMEOUT -> one 600 s retry, the genus check (`verify_candidate.py`:65-66 checks pairs, not genus) and a pause after a negative |
| 9 | 790 free-involution codes as the pool (line 47) | Correct (a (4, 4) square is a preserving free involution) but not needed: the full census filter takes seconds |
| 10 | Counting errata (lines 90-91) | Agree (K2; `STATUS.md`:653 says 69 strata outside the equivelar one, there are 68 + 1; `ROADMAP.md`:353 S6 row stale) |
| 11 | Genus-eight OFF count (line 22) | Not rechecked; it moves no decision |
| 12 | Note deferred, O4 (line 7) | Agree; also record that Theorem 1 pre-empts the side-track note's novelty: a write-up would be a replication |
| 13 | Vertex-word refutation off the queue (line 83) | Agree (D = 0 under O5) |
| 14 | Credences (lines 94-95) | Agree; add (8, 4) 0.35; (8, 2), (9, 3) 0.01 / 0.99 (independent DRAT-checked pipeline, CLAIMED) |

## Proposed diff to the week plan (replaces draft items 1-2 and the reserve row 4)

**Item 1, (8, 4) symmetric slices and the known arrangements** (one experiment, PLAN first; explore, J 2; 2 2 2 1 2).
* Arm A: the C4 and free Klein-four families (the review construction or a reimplementation; classes by the
  `census.py` canonical code). Stage A, the first test: at genus 3 each family equals the E-261123-01 census filter
  (38, 25), both known maps in C4, Roest-Vigh's in V4; at genus 4, 112 + 201 classes, code for code equal to
  `C4_classes_8_4.json`, `V4_classes_8_4.json`. Any mismatch -> stop, lead.
* Formulas: the E-261123-01 plain formula, kissat seed 0, cap 60 s, no proofs, 8 shards, the runner's pinned and convex
  controls; genus-3 statuses reused. TIMEOUT -> one 600 s retry, then an open ID for the lead.
* Arm B (new): `code/solid_cpsat.best_solid(..., target_edges=42, edges_at_least=True, max_runs=3)` on Roest-Vigh's and
  Mizhaev's planes and the four SOLID cells of E-261113-03, 60 s each; control: target_edges = 36 returns each known
  solid. E-261113-03 asked its cells for any all-pairs solid with E >= 30: its 25 527 INFEASIBLE cells already exclude
  genus 4 there (UNSAT-SOLVER), but its four SOLID cells returned the known map and were never asked for E >= 42.
* Tree: SAT -> existing bridge -> `--all-pairs` PASS with (28, 42, 8, -6) -> `candidate-check`; an unrealized model ->
  lead. All UNSAT-SOLVER / INFEASIBLE -> (8, 4) parked on these slices (planning, not a negative result), pause. No
  free-C2 slice, full (8, 4) census, genus 5 or nine faces without a new review.
* Budget: one session, <= 0.25 core-h, one job <= 10 min on 8 cores. Lab: Sonnet medium / Codex gpt-6.1-sol medium;
  a SAT or SOLID conclusion Opus high / gpt-6-astra high.

**Item 2, consolidation remainder** (no compute, may share item 1's session): E-261123-02 dated erratum; `paper/OUTLINE.md`
B1-B3, B9 cite Theorem 1. The ledger, literature and strategy edits are applied at final approval.

## The no-search alternative

Ending after consolidation costs nothing and is defensible: nine faces is parked, the side track is pre-empted, and
the equivelar pattern argues against (8, 4). Against it: the target's price is now measured (one Sonnet session,
minutes of compute), and both symmetric families caught all realizable maps at genus 3 (C4 both, V4 one). A bounded
item with a pre-registered pause loses at most one session; skipping it leaves the cheapest open question unasked.

## Reserve (not proposed this week)

The free-C2 family at (8, 4): at genus 3 it holds both known maps (790 classes, 2 SAT); at genus 4 the orbit-subset
space is C(28, 14) = 40 116 600 before pruning, so it needs a pruned enumerator and a genus-3 equality control (790)
before any price. Lead decision after item 1.
