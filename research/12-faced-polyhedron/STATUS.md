# Status ledger (single source of truth for "where are we")

As of **2026-12-28** (owner's decisions on the [strategy review](reviews/strategy-review-2026-12-28.md#owners-decisions-2026-12-28)). Definitions: `SPEC.md`; targets: `STRATEGY.md`; next steps: `ROADMAP.md`; chronology: `experiment-log.md`.
This file holds the foundations and the current target. The rest, with unchanged section numbers, is in [STATUS-archive.md](STATUS-archive.md): sections 2 and 3a to 3bu, the partial searches 3bw to 3cn that a later result replaced, and the claims and compute of the parked targets. Read it only when a task names a section of it.

## 0. State

**The question: for which n is there a closed polyhedron with n pairwise adjacent faces (S1, genus free)?**

| Faces n | Answer | Level | Where |
|---|---|---|---|
| 4, 7 | yes, the tetrahedron and Szilassi's solid; with 7 no other | EXACT; "no other" UNSAT-SOLVER | 3cg |
| 5, 6 | no | PROVED-1 | FD12 |
| every even n >= 8 | yes, one formula | PROVED-1; that they exist also in Lean | FD13, 3by, 3cl |
| 9 | none in the complete list of arrangements; none with a symmetry | UNSAT-SOLVER, two programs; FD14 | 3ci, 3ca |
| 11 | yes, one family with 8 holes, 12 types of planes | EXACT | 3bv, 3ck |
| every odd n >= 13 | open | | 13: 3cp; 15: 3cp to 3cs |

* **12 faces**: solids with 8, 10 and 11 holes are known (EXACT, 3by, 3co, 3cp). 6 holes would be the strict problem S0: impossible with a symmetry (FD5), claimed impossible altogether by a third party (CLAIMED, archive 3bw). 7 and 9 holes are open (3cs).
* **16 faces**: two kinds of solids, the family of the rule with at least 128 face maps and a second kind with 284 (EXACT, 3cr, 3cs).
* **Nearest to 15 faces**: 103 of 105 pairs (EXACT, 3cq, 3cr); no solid in 60 core-hours of growth with a half-turn (NUMERICAL).
* **Parked, not abandoned**: S0, S5, S6, eight faces at genus 4 (`STRATEGY.md` §1).

## 1. Foundations (rely on these)

| # | Statement | Level | Evidence | Caveat |
|---|---|---|---|---|
| FD1 | Face-plane formulation; open realization space; general position WLOG; integer certificates exist | PROVED-1 | `theory/mathematical-model.md` §1-§5; adversarial review ACCEPT (`verification/foundations-report.md`) | reviewers were AI agents (not independent, SPEC §5); PROVED after a human review |
| FD2 | Lemma 5.1: embedding = 176 forbidden-triple conditions on the chirotope of 12 planes + plane at infinity; `IN` predicate | PROVED-1 + EXACT tests | foundations report; 2.5 M predicate evaluations, 0 mismatches; Szilassi check in `verify_all` | same |
| FD3 | Exactly 59 types; automorphism groups (39 trivial) | EXACT | two independent enumerators; bijection with HackerPoet and Lutz lists; `verify_all` check 1 | known since Altshuler-Bokowski-Schuchert 1996 - replication, not discovery |
| FD4 | OM-SAT encoder (GP, triples, REFLEX1, POC, symmetry, normalisations) | EXACT tests | 0 mismatches vs exact geometry; cross-check with Track 4 (`results.md` Track 3) | single encoder; immersion families have no second implementation |
| FD5 | No symmetric embedding (all C2, C3 classes, hence all groups) | CERTIFIED | 25/25 UNSAT-VERIFIED, drat-trim (`experiments/E-261029-13-symmetric-embedding-certificates/results/sym/`) | encoding soundness rests on FD2 (PROVED-1); CNF + DRAT files published (release `state-2026-11-01`, `verification/certificates/symmetric_drat/`); reproduces Moki & Julio 2026 |
| FD6 | **No polyhedral immersion with a non-trivial rotational symmetry** (no global clauses); improper isometries (mirror, point reflection) excluded by the lemma I-261101-16, pending review | EXACT (DRAT-checked) for rotations; PROVED-1 for improper isometries; CERTIFIED after E-261101-10 | 25/25 UNSAT-VERIFIED (`experiments/E-261029-15-symmetric-immersion-certificates/results/symimm/`; CNF + DRAT in release `state-2026-11-01`); plan `proof-no-symmetric-immersion/` | the 25 instances encode det rho = eps = +1 (rotations only, `code/omsat_sym.py`); write-up, soundness proofs of REFLEX1/POC/SIMPLE/SYM, the improper-isometry lemma and a second encoder pending |
| FD7 | Gauss-map degree = 1 - g in the gauge, positive covering, >= 2g+1 saddles; local lemma; face-winding identity; parity theorem; handle decomposition D_{M+tau} = D_M + k_tau | PROVED-1 (classical fact in polyhedral form; the normal-only exact filter is ours) | `theory/theory-notes.md` 2.1 + PI addendum; held on 232/232 realizations (nights 4-5), tetrahedron, cube, Szilassi, Roest-Vigh | covering is checked on sampled directions only (SPEC §4) |
| FD8 | Fixed normals make every condition linear in the offsets; exact SMT decides a normal set in seconds-minutes | PROVED-1 + EXACT | `theory/theory-notes.md` 3.1; `fixed_normals_gauge.py`; positive controls SAT | UNSAT is scoped to that normal set, gauge and bounds |
| FD9 | Fixed-normal obstruction is cohomological (36 handle periods); face simplicity is an independent strong wall | NUMERICAL (~200 normal sets) | `reviews/fresh-eyes-review.md` 2.3; `period_defect.py`; night 2 | observation, not a theorem |
| FD10 | Exact verifiers (`ladder_exact`, `verify_solid`, `planes.check_embedding`) and the one-command suite | EXACT | caught 4 optimizer exploits; `verification/verify_all.py` (14 checks incl. the S0 negative control and the research graph, all PASS 2026-11-01) | rational rounding at 1e-9 (SPEC §3) |
| FD11 | All 1005 known near-misses (HackerPoet) fail the Gauss class (wrong degree, or failed covering for the 12 seeds with degree -5) and none is an immersion (every seed has >= 4 vertices with two reflex corners; min 4, median 14, max 22) | EXACT per instance | `results.md` PI sections; re-check of all 1005 in `reviews/strategy-review-2026-11-01.md` A.2 | the earlier wording ">= 7" held for the first 300 seeds only |
| FD12 | No closed polyhedron of the kind S1 has 5 or 6 faces | PROVED-1, with an exact search | [note](../../proofs/five-and-six-faces.md), `planes56.py`: all surfaces in all arrangements of 5 and 6 planes | one AI author, unreviewed; three faces at every vertex; the number of arrangements of seven lines (11) is taken from the literature |
| FD13 | For every even n >= 8 there is a closed polyhedron of the kind S1 with n faces, of genus (n - 2)(n - 4)/8 | PROVED-1; that such a solid exists for every even n >= 8 is also proved in Lean (2026-12-28, [page](lean/EVEN_RULE.md)); every checked size EXACT | [proof](../../proofs/even-number-of-faces.md), `rule.py`, `proof_check.py`, `reviewer/referee.py`; one entry in `verify_all.py` | AI author, AI referee, no human review; the genus is not in the Lean theorem; many pairs share several edges; the solids are extremely thin |
| FD14 | No closed polyhedron of the kind S1 with nine faces has a symmetry other than the identity, at any genus. No S1 solid with five or more faces has a mirror symmetry (Lemma M) | computation CERTIFIED (two formulas, LRAT proofs accepted by `cake_lpr`); written argument PROVED-1 | [soundness](../../proofs/nine-faces-have-no-symmetry.md), [logs and hashes](experiments/E-261223-01-nine-faces-one-formula/results/run2), a second program with the same answers | AI author, AI referee, no human review; three faces at every vertex; nothing about solids without symmetry or about symmetries of the face map alone |
| FD15 | If an S1 solid with n faces has a rotation of order k >= 4 as a symmetry, n is a multiple of k and n >= 2k. For odd n >= 5 every symmetry is a rotation, and the group is trivial, C2, or C_k or D_k with odd k. With order 3 the numbers of edges, vertices on the axis and faces are tied by a [count](../../proofs/rotations.md#order-3-what-the-numbers-allow): 13 faces never with 10 or 13 holes, 7 faces only with 3 or more | PROVED-1 | [proof](../../proofs/rotations.md); the main part found by two sessions independently ([reports](reviews/2026-12-25-blocks/reviewer)) | AI author; only the part on order 3 was read by a second AI system, nothing by a human; exact symmetry only |
| FD16 | Not every S1 solid is built around a core tetrahedron. There are S1 solids with 12 faces and genus 10 such that, for any four face planes and any choice of their sides, some part of the solid is outside two of them | EXACT, three face maps | [witness](witnesses/README.md#s1-with-12-faces-genus-10-without-a-core-provenance-and-scope), `reviews/2026-12-27-outer-shape/shape.py`; one entry in `verify_all.py` | 61 of the 64 solids of E-261226-04 have exactly one core; every near-solid with 15 faces looked at (59) has one, so the searches start from one family ([I-261227-12](ideas/I-261227-12-starts-without-a-core.md)) |

## 2. Exact witnesses

Listed in [`witnesses/README.md`](witnesses/README.md), re-checked by `verify_all.py`; the older table is in the [archive](STATUS-archive.md#2-exact-witnesses-objects-re-checked-by-verify_all).

## 3. Directions

One line each; evidence, budgets and the meaning of the verdicts: [archive](STATUS-archive.md#3-directions-ledger). No direction is REFUTED.

| # | Direction | Verdict |
|---|---|---|
| DR1 | Genus ladder / branching ladder / archive + bandit (`genus_ladder`, `beam_ladder`, `archive_climb`) | LOW-YIELD@nights 3-5 for S0 |
| DR2 | Normals first + exact offsets; k-drift (`normals_first`, `kdrift`, `nf_control`) | LOW-YIELD@150 core-h, low power |
| DR3 | Gauss class as a necessary filter (gate, T1, test 2.2) | FOUNDATION as a filter |
| DR4 | Closure-first (`pdefect`, `sdefect`, T^3 relaxation) | LOW-YIELD@night 2 |
| DR5 | Near-miss repair (relocation, ILS, polar duals, dual-mesh planes) | LOW-YIELD |
| DR6 | Black-box engines on the unchanged energy (SA, CMA-ES, GA, ILS, NGOpt, DE, LNS, floors) | LOW-YIELD@sessions 2-5 |
| DR7 | Solid-first + exact CP-SAT inner step | OPEN-LOW |
| DR8 | Exact asymmetric decision per type (OM-SAT, cube-and-conquer, certificates) | PROMISING, but only below about 2,000 core-h per type |
| DR9 | Rank-3 (normals-only) SAT per type with degree, covering, saddle, face-winding clauses | PROMISING, not run |
| DR10 | Proof mining: UNSAT cores of fixed-normal offset problems (Q1 sphere; r = 0 drift seeds) -> geometric lemmas | PROMISING |
| DR11 | Local immersion theory (one reflex corner per vertex, crossing parity, minimal cores of symmetric instances) | PROMISING |
| DR12 | Relaxed S1 with symmetric arrangements | OPEN at genus <= 10 on P1 and P2, parked |
| DR13 | Chirotope chambers of the realization spaces (type-0 variants, archive) | OPEN |
| DR14 | Chain-consistent normals (Q1), projective ladder (P1), flips through degeneration (Q3), spine-seeded solids | OPEN-LOW |
| DR15 | n = 8 genus-2 rung, S5 (8,2) | FOUNDATION: exact formula decisions |
| DR16 | Gauss clauses as SAT speed-up; kappa-CSP prefilter; symmetric plane sets; screw orbits; tangent planes of smooth surfaces; Szilassi embryo | LOW-YIELD |
| DR17 | Configuration-space planning / rigidity (stress matrices) / homotopy continuation between levels | OPEN |
| DR18 | Arrangement first, with free chamber choices | OPEN, parked |
| DR19 | S5 exact pipeline: census of the candidate maps (E-261103-01), OM-SAT per map with multiple adjacencies and symmetry clauses (E-261103-02, -03), realization or final polynomial; the dress rehearsal of the S0 pipeline at 10 elements | PROMISING, parked with S5 |
| DR20 | Growth by gluing: a known solid keeps its type, a smaller solid is laid over four of its planes | thin sheets closed for planning (3cp); free growth LOW-YIELD@60 core-h at 15 faces, control with 16 valid (3cr) |

## 3bv. S1 solids with 11 and 16 faces by joint annealing of planes and cells (2026-12-22)

* Found in a lead review session, not in a pre-registered experiment ([draft review](reviews/strategy-review-2026-12-22.md), [tools and logs](reviews/2026-12-22-joint-annealing/README.md)).
* 11 faces, genus 8, (V, E, F) = (50, 75, 11), one half-turn. 16 faces, genus 21, (112, 168, 16), three half-turns. All pairs adjacent, some pairs share several edges, so S1 only, not S0, S5 or S6. EXACT (`verify_all.py`, from the links and from the cells; data in [`witnesses/`](witnesses/README.md)).
* A third checker, written by a separate AI agent, accepted both. No human has reviewed them. That they are new rests on literature searches (2026-12-22) only.
* Polished copies with the same face maps are on the site. Narrowest gap 2.8e-3 (11 faces) and 2.1e-5 (16 faces) of the diameter.
* Flips that keep the symmetry reach 4 face maps with 11 faces and, with 16, 112 classes of solids that hold at least 128 face maps (corrected 2026-12-23, 3bz; [log](reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log), NUMERICAL, each solid passed one exact check). No 16-face map of this family can be made thicker than 3.8e-5 (NUMERICAL).
* Misses (NUMERICAL, never exclusions): 9 faces 2.0e10 steps, 10 faces 6.0e10, 15 faces with D3 7.6e9. 19 and 20 faces had one-minute pilots only. Not run: 15 faces from merged 16-face solids.
* For n = 1, 2 (mod 4) some pair must share an even number of edges (PROVED-1, [notes](../../proofs/parity.md)).

## 3by. Pairwise adjacent faces for every even n >= 8 (2026-12-23, E-261222-04)

* **One formula gives a closed polyhedron with n pairwise adjacent faces for every even n >= 8** (FD13), V = n(n - 2)/2, genus (n - 2)(n - 4)/8 ([rule](experiments/E-261222-04-the-rule/README.md#the-rule), [proof](../../proofs/even-number-of-faces.md)).
  PROVED-1: written by an AI session, [read in three rounds by a second AI system](experiments/E-261222-04-the-rule/REVIEW.md), by no human. It replaces the CONJECTURE of 3bx. S1 only, not S0, S5 or S6.
* EXACT: all 81 sizes from 2, 4, 6 with 8 to 24 faces (`rule.py battery 24`), 625 sizes in the program of the second system. `verify_all.py` runs the sizes with 8 to 14 faces and two larger ones.
* Registered with polished copies: 10 faces, genus 6, and 12 faces, genus 10 ([witnesses](witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope)). Added to the viewer on 2026-12-23. Genus 10 at twelve faces is the old target "at most ten"; before, 11 was the lowest known.
  Later the same day 14 faces, genus 15 ([witness](witnesses/README.md#s1-with-14-faces-from-the-rule-provenance-and-scope), EXACT), in the viewer. In the evening a thicker solid with 16 faces and a more compact one with 10 replaced the shown ones (same counts and genus, EXACT, [witnesses](witnesses/README.md)). The 24-face solid stays out: its narrowest gap does not grow above 2.3e-6 of the diameter (NUMERICAL).
* Literature: four web searches (2026-12-23) found no infinite family and no other solid with 10 or more than 12 faces. This is no proof of novelty.
  The author of P1 and P2 reports ([site](https://totocaedres.fransys.io/en/totocaedres), read 2026-12-23, CLAIMED) searches from 5 to 16 faces with hits at 7, 8 and 12 only; the two solids with 10 faces (4 and 5 holes) there are listed under "most holes", not as face-neighbourly.
* Odd n stays open from 9 and 13 on. [Exploratory tests](experiments/E-261222-04-the-rule/README.md#odd-numbers-of-faces-exploratory) had no hit; two short arguments there say why the rule stays even (PROVED-1).

## 3ca. Nine pairwise adjacent faces have no symmetry (2026-12-23, E-261223-01)

* **No S1 solid with nine faces has a symmetry other than the identity, at any genus** (FD14). A mirror is excluded by hand; the rotation by 120 degrees and the half-turn by one unsatisfiable SAT formula each, with the planes, the cells and the genus unknown. The LRAT proofs (17.2 and
  14.9 GB, deleted, hashes kept) were accepted by the verified checker `cake_lpr`. A second AI system wrote its own program with the same answers. [CONCLUSION](experiments/E-261223-01-nine-faces-one-formula/CONCLUSION.md).
* It replaces the map census of symmetric nine-face objects (3be to 3bh, 3bm), which ended at genus 4. Nine faces without symmetry stay open; this method would need more than about 1,500 core-hours for them.
* **`lrat-check` of the drat-trim repository is unsound for the last step** (it accepts an empty clause without a conflict). Only this experiment used it, before any claim. Use `cake_lpr` for LRAT proofs. The checks with `drat-trim` itself are not affected by this error.

## 3cg. All solids with seven and eight faces (2026-12-23, E-261223-08)

* Every simple arrangement of 7 and 8 planes was tested once (11 and 2,628 types). Exactly one carries a solid with seven pairwise adjacent faces, the Szilassi polyhedron, and exactly two carry one with eight, the two known maps of genus 3; no other genus occurs. The solids are EXACT; that there are no others is UNSAT-SOLVER, with an argument for completeness that is PROVED-1 at most.
  [CONCLUSION](experiments/E-261223-08-all-solids-with-eight-faces/CONCLUSION.md).
* Observation (exploratory): all known solids with 10 to 16 faces that were looked at contain eight planes that lie as in one of these two solids ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)).
* Two more programs, the search of E-261223-10 and an independent one by the Codex reviewer, went through both lists later on the same day and kept exactly the same arrangements.

## 3ci. All arrangements of nine planes: no solid with nine faces (2026-12-24, E-261223-10, E-261223-11)

* **None of the 9,276,595 simple arrangements of nine planes carries a solid with nine pairwise adjacent faces, at any genus** (UNSAT-SOLVER, two programs with independent searches, 58.0 and 45.3 core-hours, all 37,200 and 4,640 controls right). Complete for S1 with nine faces if the argument is right (PROVED-1 at most). Conclusions: [first program](experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md), [second](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md).
* It covers and closes the partial searches at nine faces (3cb, 3cd, 3cf, 3ch) and makes the night of E-261223-07 needless ([killed](experiments/E-261223-07-nine-faces-equal-corners/CONCLUSION.md)).
* The part that both programs share, the list and the cells, was checked by a program that shares nothing with them: every type is in the list exactly once, all cells are right ([check](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md)).
* Not a theorem: no certificate, and no human has read the [argument](../../proofs/nine-faces.md); a second AI system refereed it ([REVIEW](experiments/E-261223-11-nine-planes-second-program/REVIEW.md)).

## 3ck. All known solids with 11 faces are one shape over the even rule (2026-12-26, item 3 of the week plan)

* The eight inner planes of all 12 types are the arrangement of the rule (2, 2, 2, 2). Beam and Szilassi polyhedron share **one sheet of each of the four plates**, not two whole plates as the pages of 2026-12-25 say ([page](reviews/2026-12-26-why-the-beam-fits/README.md), NUMERICAL).
* Nine positive numbers describe the planes, 119 inequalities are common to all types, four more expressions tell them apart. One example has coefficients up to 16 and passes both exact checks (EXACT; the face maps were known).
* Two of the four plates can be as thin as one likes, the other two cannot, so a formula with four thin plates does not give these solids.
* E-261226-01 (2026-12-26, NUMERICAL): two more sheets in one thin plate gave no solid with 13 faces, in both none with 15, for all 30 known solids with 11 faces and with valid controls. No exclusion; the power for 13 is weak ([conclusion](experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md)).

## 3cl. Solids with 10, 11 and 12 pairwise adjacent faces, proved in Lean (2026-12-26 and 27, items 5, 10 and 16 of the week plan)

* Lean 4 with Mathlib accepts `ExistsWithFaces 10` and `ExistsWithFaces 11` (also 4 and 7) with the three standard axioms only: the solids of `witnesses/s1_10_genus6_polished.json` and `s1_11_genus8_polished.json` satisfy the [definition](lean/PairwiseAdjacentFaces/Definition.lean), which was committed before any proof.
* It confirms the known EXACT result by a third program; no new number of faces. What is left to trust is the definition. It passed its [tests](lean/README.md#tests-of-the-definition); a second AI session read it blind and found that it says S1. No person has read it.
* **2026-12-27**: `ExistsWithFaces 12` (solid with genus 8), and a [second statement](lean/PairwiseAdjacentFaces/Holes.lean) that counts corners and edges as sets in space: 12 faces with 8 holes, 11 with 8, 10 with 6. That these numbers mean holes is the classification of surfaces, not proved there. Two kernels that are proved sound, con-leche and con-ron, accept all of it ([commands](lean/README.md#two-verified-kernels)).
* **2026-12-28: the even rule (FD13) in Lean**: `even_rule : ∀ n, Even n → 8 ≤ n → ExistsWithFaces n`, the same definition, three standard axioms, built twice from nothing ([proof in five steps](lean/EVEN_RULE.md)). Not claimed there: genus, V and E, a bound for eps and delta. What is left to trust is the definition; no person has read it.

## 3co. A solid with 12 faces and genus 8, and four corrections (2026-12-26, week plan item 6)

* **12 pairwise adjacent faces with genus 8**, (V, E, F) = (52, 78, 12), one half-turn, 54 pairs share one edge and 12 two. EXACT (`verify_all.py`; four programs agree, one of them by another author; [witness](witnesses/README.md#s1-with-12-faces-genus-8-provenance-and-scope)). S1 only, not S0. The lowest genus known to us with all pairs adjacent was 10. The same four counts were published before, by Mizhaev in January 2026 (`L:mizhaev2026c`) and on the site of fransys-code, but with 60 of 66 pairs both times. Novelty not established.
* Found by joint annealing from random planes, with all planes near one point and its image; without this restriction the same family came up, too (pilots of [E-261226-04](experiments/E-261226-04-annealing-without-filters/PLAN.md)). All nine solids with 12 faces of the pilots stand on types of planes that our list did not have (nor 6 of 24 older solids with three half-turns), so the list (2,647 types, made by walks from known solids) is far from complete.
* **Balance is no law** (3cj, night filter of E-261225-01): the new family is 36 to 60 steps away from it.
* **The list of the 12 types with 11 faces is closed** under steps across one wall: the eight open sign patterns have no planes, with or without a half-turn (EXACT, [proof of four lines](reviews/2026-12-26-judgement/README.md#no-planes-for-the-eight-sign-patterns); that the other 96 neighbours carry no solid is UNSAT-SOLVER).
* The descent with 15 planes of E-261226-03 was underpowered: its node limit hid better steps. The frame of the hub fits every second random set of planes, so it explains little; as exact limits it holds all four solids with 8 faces and two with 12. As a place to search it is good: 13 solids with 12 faces against one without it in the same time ([amendment 1](experiments/E-261226-04-annealing-without-filters/PLAN.md#1-result-of-tune-12-and-a-second-part-by-day-2026-12-26-written-before-its-run)).
* [E-261226-04](experiments/E-261226-04-annealing-without-filters/PLAN.md) (NUMERICAL, 13.1 core-hours, each solid exact): 64 solids with 12 faces from random planes, 22 of genus 8 (one face map), 34 of genus 10 (26 maps), 8 of genus 11 (4 maps), none of genus 7 or 9. None with 11, 13 or 15 faces in 2.0, 1.0 and 1.0 core-hours: no control for odd numbers, no exclusion.

## 3cp. Symmetric solids with 12 and 10 faces, and no way from 11 to 13 and 15 (night to 2026-12-27, week plan items 8, 9, 15, 17 to 19)

* **12 faces with three half-turns** ([E-261227-01](experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md), NUMERICAL, nearly complete list of 7.77 million types of planes; each solid EXACT): 759 types carry 1,254 solids, all with 11 holes and one of two face maps, those of P1 and P2 (by fransys-code). Up to the order of the axes these are 127 arrangements; all carry P2, 83 also P1. So a solid with fewer holes has at most one half-turn, as far as this list goes.
* **10 faces have no symmetry** (same program, NUMERICAL): no solid on 3.29 million types with a half-turn, on about 5,400 with a threefold and one with a fivefold axis. The lists are nearly complete by the measure of the experiment (a last pass over all neighbours finds less than 0.1 % new types); that is no proof; other symmetries are excluded ([rotations](../../proofs/rotations.md), PROVED-1).
* **Threefold axis** (same program, NUMERICAL): none with 12 faces on 6.45 million types ([E-261227-03](experiments/E-261227-03-threefold-axis-all-types/CONCLUSION.md); not complete as planned, the list holds 93 % of a test sample), none with 15 on 7.7 million types that also have three half-turns. With order 5 done, a symmetric solid with 15 faces would have one half-turn or a threefold axis alone, as far as these lists go. 13 faces with this axis: walks without a valid control, no statement.
* **Pattern** (CONJECTURE, [I-261222-03](ideas/I-261222-03-second-parity-invariant.md)): solids with a half-turn are known for 4, 7, 8, 11, 12 and 16 faces, and for 5, 6, 9 and 10 there are none: n = 0 or 3 (mod 4). Topology alone cannot prove it: two closed surfaces with six curved faces and a half-turn break it ([check](reviews/2026-12-27-night/six_faces.py)). The only strong evidence is 10 faces: P1 and P2 have two even swapped pairs on every axis, so such pairs are not forbidden.
* **13 faces with a half-turn** ([E-261226-05](experiments/E-261226-05-walks-in-the-hub/CONCLUSION.md)): 3,649 walks, none, at least one missing pair orbit. The search ended there because of the line above, which is a guess and no reason to call 13 faces with a half-turn impossible.
* **12 faces with 7 holes**: not found; no exclusion by a list of face maps, two samples of 75 s have 235,332 different maps and none in common ([page](reviews/2026-12-27-night/README.md)).
* **Thin sheets on the solids with 11 faces** ([E-261227-02](experiments/E-261227-02-new-sheets-led-by-missing-pairs/CONCLUSION.md), NUMERICAL): none with 13 or 15 faces, while the same program finds 220 solids with 10 and 12 faces. Searches that ended without an answer: 0.15 % for 13 faces, 14.5 % for 15 with the half-turn, 64.7 % for 15 without it, so the last row says next to nothing. Nearest: 15 faces with 101 of 105 pairs, a closed polyhedron (EXACT), not a solution.

## 3cq. Near misses with 15 and 12 faces, and one formula for all face maps (day of 2026-12-27)

[Page](reviews/2026-12-27-day/README.md); trials of one session, each under an hour, half-turn throughout. No solid with 13 or 15 faces.

* **15 faces, genus 17, 103 of 105 pairs adjacent** (EXACT, V 94, E 141; before: 101). Not S1. Three face maps of this kind up to names, met 41 times by the growth. Its gap cannot be closed in place: the corner that would be needed is already used (exact).
* **12 faces, genus 6, 62 of 66 pairs adjacent** (EXACT, V 44, E 66, all faces 11-gons in two cases; 58 pairs share one edge, 4 two, 4 none). The numbers are those of S0, the solid is not S0. 24 face maps; none misses only one pair orbit. 7 holes: none found, the control with 8 holes failed too, so no statement. As starts for S0 they are poor: no solution shares four complete face outlines with one of them (93 of 94 choices UNSAT-SOLVER, one open); for 7 holes nothing is refused.
* **One formula with the face map unknown** (UNSAT-SOLVER, [I-261227-03](ideas/I-261227-03-one-formula-for-all-maps.md)): accepts all 584 real solids tried; finds the solids with 7 and 8 faces from nothing and one with 11 from near-solids in 15 s. For 15 faces it shows why two of the three best maps are dead ends: no S1 solid with a half-turn, whatever its holes, has the outlines of four of their faces. **A third of the outlines is enough**: from 2 of 6 orbits it finds the solids with 11 faces in seconds (60 of 60), from 3 of 8 orbits the one with 16 in 3 to 7 s, without symmetry from 5 of 14 faces the one with 14 in 102 s. Control with near-solids as guesses: 11 faces found, 1 right guess of 336. With 15 faces nothing yet.
* **Walk through sign tables** ([I-261227-04](ideas/I-261227-04-walk-through-sign-tables.md), NUMERICAL): a face may fall into pieces on the way. It goes from near-solids with 11 faces to full ones; with 15 faces it raised the number of maps with one missing orbit from three to seven and passed tables in which all 105 pairs of planes touch while two faces are in two pieces.
* **Lists**: 13 faces, 8 holes, threefold axis: none of 2,629 maps has planes (UNSAT-SOLVER; the list is NUMERICAL). The same program finds exactly the two known solids among 756 maps with 8 faces and 3 holes.
* **Why these near-solids lead nowhere** ([I-261227-15](ideas/I-261227-15-the-missing-eleven.md), NUMERICAL): 37 of them hold complete solids with 7, 8 and 12 faces, none holds one with 11, while every known solid holds its smaller ones. Their region is nearly used up: 112 face maps with at most three missing orbits, of 37 met in the last core-hour 33 were known. The night [E-261227-04](experiments/E-261227-04-fifteen-from-eleven/PLAN.md) grows from the 12 types with 11 faces instead.
* **From 7 to 11 faces by one rule** ([I-261227-13](ideas/I-261227-13-surgery-from-seven-to-eleven.md)): four faces cut into the map of Szilassi's solid give all four known maps with 11 faces, which are one map with two swaps of an edge. The same rule on 11 faces gives no map with 15 that has signs (180 of 180 places UNSAT-SOLVER).
* **Beam**: in all 30 known solids with 11 faces its three long faces have one outline ([I-261227-02](ideas/I-261227-02-outline-of-the-beam.md), NUMERICAL). The number of different maps at each count of missing pairs tells early whether a search is worth going on.

## 3cr. The code on the axis: new maps with 16 faces, none with 15 (night to 2026-12-28, ROADMAP items 21 and 22)

* **Every even number of faces from 8 on, in Lean** (3cl, FD13): `even_rule`, standard axioms only, accepted by three kernels.
* **16 faces** (EXACT, [13](experiments/E-261227-04-fifteen-from-eleven/results/solids/16-faces.json) and [240 solids](experiments/E-261227-04-fifteen-from-eleven/results/solids/16-faces-walk.json), in `verify_all.py`): 253 face maps with 21 holes (284 with 3cs), none among the 128 of the known family. The first 13 were grown from solids with 12 faces with only a half-turn required, also without any hint, the others reached from them by walks; no step leads from the known family anywhere (NUMERICAL, H-261222-02).
* **15 faces** (NUMERICAL, [E-261227-04](experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md)): none in 60 core-hours from all known solids with 11 and 12 faces, half-turn, while the same procedure finds 16 faces in 4. Ten new near misses with 17 holes and 103 of 105 pairs (EXACT); in all of them, as in that of 2026-12-27, the face on the axis lacks one pair. No statement about solids without a half-turn or without such a smaller solid inside.
* **The code on the axis** (NUMERICAL, [I-261228-01](ideas/I-261228-01-pattern-on-the-axis.md)): where the edges on the axis of the half-turn end and whether they are convex. One code for all solids known with 7 and one for all with 11 faces; given the code, solids come hundreds of times as fast (11 and 12 faces) or about fifteen times (16).
* **15 faces with a fivefold axis** (NUMERICAL): no solid on 19,425 types of planes, nearly all there are (`scan.cpp`, C5; the last pass over all types found 83 new ones). With FD15 and E-261227-01 this leaves for 15 faces a half-turn, a threefold axis alone, or no symmetry.
* **Last pair of handles** (UNSAT-SOLVER, [evening page](reviews/2026-12-27-evening/README.md)): 889 full maps with 15 faces that had stayed open are refused with a larger limit.

## 3cs. Two laws, switches, and holes by parity (2026-12-28, checks of the strategy review)

[Page](reviews/strategy-review-2026-12-28-checks/README.md); trials of minutes, about four core-hours. The parity claim, the two laws and the three codes were checked again by a second AI system with its own programs, all hold ([page](reviews/2026-12-28-three-claims/README.md)).

* **Two laws without an exception** in 751 stored solids with 7 to 32 faces and 920 codes on the axis (CONJECTURE beyond them, [H-261228-01](hypotheses/H-261228-01-no-corner-with-three-concave-edges.md)): no corner has three concave edges; an edge on the axis is convex exactly if it ends by entering the inner side of its end plane, except at the two outermost pairs. Of 143 million codes with 15 faces the second law leaves 2.7 million. The second census is wider, 1,117 stored records with 462 face maps, again without an exception; but 398 of the maps have 16 faces, so the sample is a few families. The concave half of the second law follows from the first (PROVED-1).
* **16 faces, second kind**: its codes are three independent switches. The three codes that the night had not seen were foretold and all carry solids: 31 more face maps, 284 in all (EXACT; that none is among the 128 of the first kind was checked by two programs outside `verify_all.py`, 16 of the 128 by fingerprint only). Halves of the two kinds do not mix (NUMERICAL).
* **15 faces**: 112 codes made after real ones, none looks right (NUMERICAL). In both dead ends with 103 of 105 pairs the kept face X can touch the second pair above it or the second pair below it, never both, on 32 sets of planes. No reason known; with 11 faces it touches both.
* **12 faces**: if all six pairs meet on the axis the number of holes is even ([parity](../../proofs/parity.md), Lemma 5, PROVED-1), so the search for 7 holes in the night of 2026-12-28 could not succeed. With a half-turn 7, 9 and 11 holes need two silent pairs, or all six silent ([I-261228-02](ideas/I-261228-02-two-silent-pairs.md)). The changed growth finds 11 holes in minutes; with at most 9 it came to one missing orbit, with at most 7 to two, in 32 core-minutes each. No statement about 9 or 7.

## 4. What may and may not be claimed

May: the rows above with their labels.

May not:
* that 13, 15 or any other odd n >= 13 is impossible: only searches, each with its scope;
* "nine faces are impossible" as a theorem: the search is complete only if its argument (PROVED-1 at most) is right, and it has no certificate;
* the genus of the even rule as proved in Lean, or novelty of any solid as established;
* the two laws of 3cs beyond the solids they were read from;
* an S1 object as S0 or S5; anything from a timeout; an UNSAT beyond its formula.

For S0, S5 and S6: [archive](STATUS-archive.md#4-what-may-and-may-not-be-claimed).
