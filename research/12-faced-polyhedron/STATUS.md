# Status ledger (single source of truth for "where are we")

As of **2026-12-28** (owner's decisions of [2026-12-22](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22) and [2026-12-25](reviews/strategy-review-2026-12-25-final.md)).
Latest completed experiment E-261227-04 (3cr). Latest results: the even rule proved in Lean, a second kind of solids with 16 faces (253 face maps), no solid with 15 faces with a half-turn from known smaller ones (3cl, 3cr); near misses with 15 faces (103 of 105 pairs) and with 12 faces and 6 holes (62 of 66 pairs), and one formula for all face maps with a half-turn (3cq); complete lists for symmetric solids with 10 and 12 faces (3cp, NUMERICAL); an S1 solid with 12 faces and genus 8 (3co, EXACT); the solids with 10, 11 and 12 faces proved in Lean; no S1 solid with nine faces in the complete list of arrangements (UNSAT-SOLVER, two programs); S1 solids for every even number of faces from 8 on (FD13, PROVED-1).
Next step: the week plan in `ROADMAP.md`. See `SPEC.md` for definitions,
`STRATEGY.md` for targets, `ROADMAP.md` for next steps and `experiment-log.md` for chronology.

At a glance (2026-11-16): S5 (8, 2), (9, 3) decided at formula scope (section 3d); (10, 4) all 1117 admissible maps
UNSAT-SOLVER (3ad, 3ao; planning only, replay parked); (11, 5) priced out for a full sweep (3aq), the half-turn formulas of its 20 Aut+ = 2 maps UNSAT-SOLVER (3bc). S6 (10, 3): all 20
normalised formulas UNSAT-SOLVER (3ar, 3as), symmetric formulas too and the T family empty (3ag), no embedded polar chart
(3at); planning only, no checked proof. Ninth-plane Stage A without a candidate (3ae), Stage B parked (3ak). The lead
review's (8, 3) census size check (`reviews/strategy-review-2026-11-16b-census-8-3.json`) and the dialogue's K13, K14
and orbit checks (`reviews/dialogue-2026-11-16-strategy-checks/`) are session checks, not ledger evidence. S0 parked; the note deferred. No credence change applied.

## 0. State in one paragraph

**Focus since 2026-12-22. The spectrum problem: for which n does a closed polyhedron with n pairwise adjacent faces
exist (S1 at any n, genus free)?** Known n: 4, 7, 11 and every even n >= 8 (FD13); all but 4, 7, 8 and 12 come from this project (3bv, 3bx, 3by). Excluded: 5 and 6 (FD12). Nine: none in a complete search with two programs (3ci, UNSAT-SOLVER, no theorem yet); with a symmetry excluded (FD14). Open: every odd n >= 13; 15 comes first, then 13 (final review of 2026-12-25).

**From 2026-12-09 to 2026-12-22 the focus was S1 at twelve faces and genus at most ten.** The external genus-11 controls
are registered and the pure-patch search is parked (3br). The ordered search attempted all 236 inward
orientation orbits on P1 and P2 with free chamber variables. 231 are UNSAT-SOLVER, five UNKNOWN (3bs–3bu).
No model was found. The tested (8,4) slices remain parked (3bq).

**From 2026-11-16 until O5 (2026-11-23) the focus was** nine
mutually adjacent faces (S1, genus free), behind two gates (lead review 2026-11-23, final): the full (8, 3) rung (E-261123-01: closed, only the two known maps SAT, section 3bo) and P3 with guarded label breaking on the known negatives (E-261123-02: parked, no (8, 30) cube decided, section 3bp); both gates are closed and the owner parked nine faces to consolidate (O5, 2026-11-23); the lead review of 2026-12-02 planned it. The symmetric route (C3 3+3+3, C2 4 x 2 + 1) ended at genus 4 on the laptop: every per-map uniform symmetric formula at (9, 4) UNSAT-SOLVER (section 3bf), no C3 map at (9, 5) (3bg), the C2 (9, 5) random 10 % UNSAT-SOLVER (3bm; remainder postponed by the owner). Main line since 2026-11-22: P6, the equivelar slice by plain per-map formulas (E-261117-04: the (8, 3) rung with an enrichment control, then the (9, 4) census and plain pass; the (8, 3) rung passed, only the known maps SAT, 3bk; the (9, 4) census has 1071 admissible classes, 3bl; all 1071 plain formulas UNSAT-SOLVER, 3bn; P6 ends at the equivelar slice); no constructive result yet. The week of 2026-11-19: P3-sym power ladder (E-261119-01: discovery passed, refutation undecided, section 3bd), the symmetric nine-face census (E-261119-02, sections 3be-3bh), lemmas (E-261116-09, 3bi), face-transitive genus 7 (E-261119-03, 3bj). The week of 2026-11-18: the deletion sieve E-261118-04 (OPEN-LOW, section 3az), N1b E-261118-01 (section 3ba), P3-sym
E-261118-02 (rung passed, nine faces UNDERPOWERED, section 3bb). The week of 2026-11-17: N1 (Cayley census, E-261117-01; slice empty, section 3au), N2 (moved chart,
E-261117-02; gate passed, section 3av), P3 v2 (E-261116-07; no model at eight faces in its budget, parked, section 3aw), the P4 probe (E-261117-03; works at seven faces, nine elements out of reach, section 3ax) and one C3 night (E-261110-04; no nine-face hit in 63.8 core-h, section 3ay);
(11, 5) one plane-only price probe (E-261118-03: all 20 Aut+ = 2 maps UNSAT-SOLVER, closed for the laptop, section 3bc; E-261116-06 withdrawn); S6 parked after (10, 3) (all 20 normalised formulas
UNSAT-SOLVER, section 3as), its replay priced for the paper (E-261116-08); S5 (10, 4) all admissible maps UNSAT-SOLVER
(sections 3ad, 3ao); the S0 price probe withdrawn. Run so far: ninth-plane Stage A (no candidate,
section 3ae), the S6 (10, 3) night (20/20 TIMEOUT, section 3af) and its symmetric runs (no candidate, section 3ag). **From 2026-11-08 to 2026-11-10 the focus was S5 at (10, 4)**, a maximal face-neighbourly polyhedron with 10 faces and genus
4, gated by a speed-up benchmark (E-261103-07: 10/10 TIMEOUT, section 3w); from 2026-11-03 to 2026-11-08 the focus was
(9, 3), now decided at formula scope (below); its negative result is a side track towards a note marked as not
independently reviewed. No geometric witness is known; the paired exact pilot is complete (section 3e); the candidate-map census is complete (section 3c; EXACT computation, coverage PROVED-1): 240 classes
at (9, 3), 203 admissible, 8 with a free C3, 2 at (8, 2), 1183 at (10, 4), 1117 admissible. The exact route
(OM-SAT per map at 10 elements) has decided every admissible (9, 3) plain formula UNSAT-VERIFIED (EXACT, formula scope; geometric reading conditional PROVED-1, section 3d); its multi-adjacency encoder
passes the bounded controls (E-261103-02, EXACT). Both plain (8,2) warm-up formulas are now
UNSAT-VERIFIED (E-261103-03, section 3d; geometric interpretation conditional PROVED-1). Uniform fixed-face C2/D3 formulas cannot decide those
geometric symmetry families (PROVED-1 scope warning in the experiment). **S0 (Szilassi-12) is parked, not abandoned**: the paragraph below and
every row of this file are its snapshot at parking time and stay valid.

Combinatorics is finished (59 types). Impossibility side: no symmetric embedding (25/25 cases, CERTIFIED) and
no polyhedral immersion with a rotational symmetry (25/25 DRAT-checked, EXACT; mirrors and point reflections rest on the unreviewed lemma I-261101-16; CERTIFIED after E-261101-10); the asymmetric case is open. Construction side: the best exact object
has genus 3 (48 of 66 adjacent pairs; 94 realizations of 4 types, one of them on a map that is
combinatorially completable to a target map); **genus 4 was never reached** in five nights (ten engines); the nights-4/5 "pinned hemisphere margin" was a measurement artefact (E-261101-07), so the drift evidence about the class wall is void. Every Gauss-admissible normal set tried so far
is exactly UNSAT for the offsets (12,202 decisions in nights 4-5 alone, 0 SAT), but the positive control shows these decisions have low power. No candidate
for genus 6 exists; no type has been excluded. The question is open in both directions.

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

## 2. Exact witnesses (objects, re-checked by `verify_all`)

The ones shown on the site are listed in `witnesses/witnesses.json` (`witnesses/README.md`).

| Object | Target | Files | Value |
|---|---|---|---|
| Type-0 genus-3, 48/66 pairs, **combinatorially extendable** to type 0 (3 explicit handles) | S3 | `experiments/E-261030-03-genus-ladder-type0-genus3/results/type0_genus3_extendable*.json` (5 geometric variants of ONE map); `verification/certificates/type0_handle_completion/` | best positive result; candidate for a referee-style dossier (`ROADMAP.md` E-261101-03) |
| Solid-first genus 3, other map (face sizes 5,6,7,7,8,8,8,8,9,9,10,11), dead end (reach 54) | S3 | `experiments/E-261030-02-solid-first-exact-inner-n12/results/genus3_12faces_48pairs*.json` | benchmark |
| Archive: 247 realizations (153 genus 2, 94 genus 3; types 15: 54, 53: 33, 0: 6, 39: 1) with chirotopes | S3 | `experiments/E-261030-10-realization-archive-climb/results/arch/archive.json` | dataset: chambers of realization spaces |
| Szilassi from random planes without a map; Roest-Vigh 8-face control (degree -2, 20 single + 8 double) | S4 / S1 | `experiments/E-261030-02-solid-first-exact-inner-n12/results/`, `code/control_rost_vigh.py` | positive controls |
| Type-58 chain-consistent normals (all 7 levels in class), sphere level UNSAT | - | `experiments/E-261030-09-chain-consistent-normals-q1/results/` | the Q1 counterexample to "class => realizable" |

Novelty of the genus-3 maps is **not checked** (they differ from the regular Dyck map {8,3} and from the 8-face
objects; catalogues of genus-3 maps not searched). Say "exact constructions new to this project".

## 3. Directions ledger

Verdicts: **FOUNDATION**; **PROMISING** (worth the next compute); **OPEN** / **OPEN-LOW** (not tried enough /
low expected value); **LOW-YIELD@budget** (tried; the measured yield at the stated budget was low; not refuted, so
a run that changes something - objective, ansatz, power, scale - is legitimate; an unchanged re-run is expected to
repeat the result); **REFUTED** (only with a proof, at least PROVED-1, that the method cannot reach the target).
No direction is REFUTED today.

| # | Direction | Evidence | Budget spent | Verdict |
|---|---|---|---|---|
| DR1 | Genus ladder / branching ladder / archive + bandit (`genus_ladder`, `beam_ladder`, `archive_climb`) | genus 3 for 4 types, genus 4 never (best 4.0 events, 11 arms nights 4-5); on the benchmark ladder (E-261102-04, section 3b) the search realizes a genus-3 map from its genus-2 parents in ~1/2 of the seeds, never from random planes | nights 3-5 + 17.8 core-h (night 7) | LOW-YIELD@nights 3-5 for S0 (genus 3 reached, genus 4 never); the Gauss gate (DR3) explains the plateau for type 0; keep the data |
| DR2 | Normals first + exact offsets; k-drift (`normals_first`, `kdrift`, `nf_control`) | 12,202 UNSAT, 0 SAT (nights 4-5); k-drift reached the class 153 times, but the reported "margin exactly 0" was a floor of `gauss_gate.hemisphere_margin` (E-261101-07), so what happens beyond the hemisphere wall is unmeasured | ~150 core-h | LOW-YIELD@150 core-h as a climbing engine; **low-power evidence** (control SAT only at r = 0.05, one trial); E-261101-04 measures the power |
| DR3 | Gauss class as a necessary filter (gate, T1, test 2.2) | explains the type-0 genus-4 plateau (k_tau = 0 on 21/21 = 7 realizations x 3 arms of one map; unchanged in 40 projective charts of one witness, so not a chart artefact) and 93 % of failed ladder levels | cheap | FOUNDATION as a filter; insufficient alone (Q1, DR2) |
| DR4 | Closure-first (`pdefect`, `sdefect`, T^3 relaxation) | 9 zero defects, all with >= 11 non-simple faces | night 2 | LOW-YIELD@night 2: zero defects only with >= 11 non-simple faces; reopen only with simplicity in the model |
| DR5 | Near-miss repair (relocation, ILS, polar duals, dual-mesh planes) | wrong topological class (FD11) | session 1-2 | LOW-YIELD: every known near-miss fails the Gauss class (FD11, EXACT), so none is close in that invariant; not a proof that repair cannot work |
| DR6 | Black-box engines on the unchanged energy (SA, CMA-ES, GA, ILS, NGOpt, DE, LNS, floors) | all solve n = 7; none breaks n = 8 (1-2) or genus 4 | sessions 2-5 | LOW-YIELD@sessions 2-5: solve n = 7, plateau at n = 8 and genus 4; a new objective would make a new run informative, more seeds would not |
| DR7 | Solid-first + exact CP-SAT inner step | S0: genus 3 from random planes, dead-end maps; S5 variant passes known (8,3) and random D2 recovery controls (section 3g) | night 2-3 | OPEN-LOW as a generator of new maps / benchmarks |
| DR8 | Exact asymmetric decision per type (OM-SAT, cube-and-conquer, certificates) | never run to completion; `immersion` 8/8 timeouts at 2.2 h; third-party pilot 2 maps in 648.5 core-h (CLAIMED); night 6: k-face sub-instances on the greedy face set SAT for 27 types at k = 8 and 15 at k = 9, every k = 10 a timeout at 20 min, 0 UNSAT, 0 of 42 models realized (E-261101-23); chirotope-first k = 7 models for 6 of 27 seeds, none realized (E-261101-25); both UNDERPOWERED by a final-polynomial LP hang (see their `CONCLUSION.md`); E-261102-01 completed the sweep: k = 8 SAT for all 59 types, k = 9 SAT for 33, TIMEOUT for 25, 0 UNSAT, 0 realized, 3 exact final polynomials, checked by an independent standard-library checker in `verify_all` (2026-11-03, `verification/certificates/final_polynomial/`, EXACT; each excludes one SAT model, no type) (LOW-YIELD for exclusion on the greedy face set, `CONCLUSION.md`); the chirotope-first engine scored on known answers (section 3b, E-261101-26, E-261102-03): its frontier is the full 12-face genus-3 map, also with the alternation cap lifted (0/12 at 120 min; SAT calls of minutes at k = 10-11); E-261102-02 killed; segment-order cubes on (10,4) maps 96, 85 cost >= 0.92x monolithic kissat, parked (E-261113-04, section 3aj) | ~18 core-h + 104 (night 6, ~14 productive) + 4.2 + 6.6 + 35.9 (night 7) | PROMISING, but only after E-261101-06/E-261101-09 show a cost below ~2,000 core-h per type |
| DR9 | Rank-3 (normals-only) SAT per type with degree, covering, saddle, face-winding clauses | proposed (review 2026-10-30 dir. 6), not run | 0 | PROMISING: cheap, outcomes decisive either way |
| DR10 | Proof mining: UNSAT cores of fixed-normal offset problems (Q1 sphere; r = 0 drift seeds) -> geometric lemmas | Q10 found cores empty of global triples (local + period conditions) | ~1 h | PROMISING |
| DR11 | Local immersion theory (one reflex corner per vertex, crossing parity, minimal cores of symmetric instances) | REFLEX1, parity theorem PROVED-1 | - | PROMISING (turns computation into lemmas) |
| DR12 | Relaxed S1 with symmetric arrangements | fransys-code P1/P2 registered at genus 11 (EXACT, 3br) | see 3br–3bu | OPEN at genus ≤10. On the P1/P2 planes 231 of 236 orientation orbits UNSAT-SOLVER, five UNKNOWN (3bs–3bu) |
| DR13 | Chirotope chambers of the realization spaces (type-0 variants, archive) | 247 chirotopes stored, not analysed | 0 | OPEN (cheap, data exists) |
| DR14 | Chain-consistent normals (Q1), projective ladder (P1), flips through degeneration (Q3), spine-seeded solids | Q1: normals found, sphere UNSAT | ~1 h | OPEN-LOW; Q1 feeds DR10 |
| DR15 | n = 8 genus-2 rung, S5 (8,2) | Both plain census-map formulas UNSAT-VERIFIED in E-261103-03; CNF/DRAT retained, controls pass (section 3d) | pilot 0.009883229479 core-h; recheck separately recorded | FOUNDATION: exact formula decisions; geometric exclusion conditional on PROVED-1 census/encoding |
| DR16 | Gauss clauses as SAT speed-up; kappa-CSP prefilter; symmetric plane sets; screw orbits; tangent planes of smooth surfaces; Szilassi embryo | E-261029-09, E-261029-10 | minutes each | LOW-YIELD@minutes each (small budgets; see the sprint board) |
| DR17 | Configuration-space planning / rigidity (stress matrices) / homotopy continuation between levels | proposed, not tested | 0 | OPEN: E-261101-19 (barrier continuation with a non-saturating measure) and E-261101-17 (geometry of the realization spaces) are its first cheap tests |
| DR18 | Arrangement first, with free chamber choices | Pure patches parked (3br). Ordered discovery passed its registered controls (PROVED-1), 231 of 236 orientation orbits UNSAT-SOLVER, five UNKNOWN (3bs–3bu). The eleven-line cut library missed its cost gate (3bt) | see 3br–3bu | OPEN, next step with the lead. The S0 catalogue stays parked. |
| DR19 | S5 exact pipeline: census of the candidate maps (E-261103-01), OM-SAT per map with multiple adjacencies and symmetry clauses (E-261103-02, -03), realization or final polynomial; the dress rehearsal of the S0 pipeline at 10 elements | E-261103-01 census complete (section 3c); E-261103-02 multi-adjacency encoder controls pass (EXACT), soundness PROVED-1; free C2/C3 calibrated, fixed-face C2/D3 uniformity obstruction documented, both plain (8,2) formulas now UNSAT-VERIFIED in E-261103-03 (section 3d), partial (9,3) decisions (sections 3e-3f) | ~0.4 core-h (sampler) + 0.02273 recorded (census) + 0.058735 recorded (encoder controls) + 0.009883 recorded (decision pilot; control recheck separately manifested) | PROMISING (the queue since 2026-11-03) |
| DR20 | Growth by gluing: a known solid keeps its type, a smaller solid is laid over four of its planes | all 12 known types with 11 faces are 8 + 7 - 4, two thirds of the types with 12 faces known on 2026-12-25 are 8 + 8 - 4 (3cj); no solid with 15 faces yet | review checks, about 25 core-h (estimate), nearly blind; E-261225-01, day and night 1, 89 core-h, E-261226-01, 8 core-h, and E-261226-03, 5 core-h, valid controls | OPEN: no beam found on the solid of the even rule with 12 faces, nor at the first places of all 494 types (3cj); night 2 over their other places is ready; the beam uses one sheet of each plate, and the thin plates of the solids with 11 faces took no further sheets (3ck); nor did any other plane of them (E-261227-02, 10.6 core-h, 3cp), so growth by thin sheets is closed for planning |

## 3a. Competing hypotheses

Each hypothesis is a file in `hypotheses/` (statement, rival, evidence, status in the header). The experiments
that test it are listed on the map (`map/index.html`). A hypothesis is never "accepted" by a search that failed.
Standing constraint: any S0 realization is asymmetric (FD5), so symmetric ansatzes are for S1-S4 only.

The competing hypotheses that drive the queue:
- `H-261101-01`: Szilassi-12 exists;
- `-02`: a short structural obstruction kills many types;
- `-03`: the Gauss class is the binding barrier above genus 3;
- `-04`: the normals-first UNSATs are real evidence;
- `-05`: the type-0 witness is correct and new;
- `-06`: a per-type exact decision is affordable;
- `-07`: maximal face-neighbourly polyhedra exist for genus 2-5;
- `-08`: some structured arrangement carries an all-adjacent solid of genus >= 4 (asymmetric solid allowed);
- `-09`: the realization regions are thin and shrink per handle, so sampling has no power at any genus;
- `-10`: handles are the wrong move: no genus-3 realization space reaches an in-class handle;
- `-11`: the symmetric obstructions have cores on <= 6 faces that recur across classes;
- `-12`: some types are OM-SAT with only non-realizable models;
- `-13`: no immersion has a mirror or point-reflection symmetry (lemma, unreviewed);
- `-14`: a fold-map identity constrains the convex region of the Gauss map beyond the known counts;
- `-15`: the obstruction is local in faces: every type has an UNSAT sub-instance on <= 9 faces (the face ladder is
  monotone, the genus ladder is not);
- `-16`: guided by the Farkas certificate, the normals reach offset-feasible configurations that annealing never found.
- `-17`: core-guided SAT under the rank-3 assumptions of a geometric seed reaches embedding models of the full
  12-face instance in minutes (algorithm v2, E-261101-25).
Added 2026-11-01 from `reviews/strategy-review-2026-11-01.md` and its follow-up; H-261101-04 is demoted (its rival is
-09).

## 3b. Engine scores (benchmark ladder, E-261101-26)

Tasks with known answers, exact judge only (`experiments/E-261101-26-engine-benchmark-ladder/`); successes / seeds,
median time to success, budget per seed. No construction engine runs on the target before it has a row here
(PROTOCOL 8a).

| Engine (configuration) | R1 Szilassi, random | R4 type-15 g3, random | R4 type-0 g3, random | R5 type-15 g3, from parents | R6k k = 7 / 8 / 9 (type-15 g3) | Core-h | Frontier |
|---|---|---|---|---|---|---|---|
| chirotope-first, E-261102-02 settings (`--alt 20`, 2026-11-02) | 20/20, 0.2 s, 5 min | 0/10, 40 min | 0/10, 40 min | 0/10, 40 min | 5/10 (2.0 min), 1/10 (0.6 min), 1/10 (1.3 min), 20 min | 6.6 | R4 / R5 (furthest: k = 9 realized, R5); every failure cut by the 20-alternation cap, not by the time (16-36 % of the budget used) |
| chirotope-first, cap lifted (`--alt 100000 --timeout 300`, E-261102-03, 2026-11-03) | - | 0/4 at 40 and 120 min | 0/4 at 40 and 120 min | 0/4 at 40 and 120 min | not run, 4/4 (28.6 min), 4/4 (27.8 min), 120 min; at 40 min 2/4, 3/4 | 35.9 | R4 / R5 (furthest: k = 10 realized in 3 of 12 units, k = 11 never); failures ended by time (7) or the 300-s SAT timeout at k = 10-11 (5) |
| genus-ladder search (`archive_climb` floor, E-261102-04, 2026-11-03) | 20/20, 0.1 min, 5 min | 0/5 at 40 min, 0/2 at 120 min | 0/5 at 40 min, 0/2 at 120 min | 5/10 at 6 min (2.7 min), 3/5 at 40 min (same seeds) | not addressable (takes a full map) | 17.8 | R4 (best energy 1-3, every failure by time); the outcome per seed is decided in ~3 min |

R2 / R3 (the 8-face objects) were not expressible in the original OM-SAT encoder and were not run with the
genus-ladder search. E-261103-02 closes the encoder gap (2026-11-03, EXACT controls: own-map Eval / pinned CNF,
predicate comparisons and S0 hashes; `experiments/E-261103-02-s5-omsat-multi-adjacency-encoder/CONCLUSION.md`).
This is validation on supplied planes, not an engine score from random planes. Fixed-face C2/D3 require a
nonuniform encoder for symmetry-preserving geometric decisions (PROVED-1). Other engines (solid-first, normals-first, black-box DR6): not scored yet. **R4 is the first rung
where every scored engine fails** for the parked S0 campaign. The current S1 pilot scores unhinted
discovery on fixed planes separately under the approved week plan. This gives no random-plane R4 score.

## 3c. Focus target S5: candidate-map census (2026-11-03)

E-261103-01 exhausted the four required cases and the K12 control. Evidence and provenance:
`experiments/E-261103-01-s5-map-census/CONCLUSION.md`; datasets `results/maps_F_g.json` in that folder.
**EXACT** computations are checked by `verify_all.py`, including a fresh exhaustive (9,3) run.
**PROVED-1** completeness: the written coverage argument for the enumeration has no human review.
These are abstract dual maps, not geometric S5 witnesses.

A map is loopless, oriented and triangular, with F vertices and E = 3(F + 2g - 2) edges, underlying
simple graph K_F. Mirror images are identified. **Admissible** means every corner triple is distinct;
this is necessary for realization on distinct planes, not sufficient. Dart codes retain parallel-edge
pairings, including on inadmissible maps; `links` alone need not determine them.

| (F, g) | classes | admissible | symmetry of admissible maps | label |
|---|---:|---:|---|---|
| (7, 1) | 1 | 1 | Aut+ = 42, chiral | EXACT; coverage PROVED-1 |
| (8, 2) | 2 | 2 | both have a half-turn, neither is reflexible; Aut+ = 2 and 6 | same |
| **(9, 3)** | **240** | **203** | Aut+ 1:173, 2:22, 3:6, 6:2; **8 with a free C3** (2 with Aut+=6), 24 with an involution, none reflexible | same |
| (10, 4) | 1183 | 1117 | Aut+ 1:1021, 2:83, 3:11, 4:2; 85 with an involution, one reflexible | same |
| (12, 6), S0 control | 59 | 59 | equals all FD3 classes, automorphism orders and reflexibility flags | same |

The (8,2) and (9,3) code sets equal the previous sampled sets, including inadmissible maps. A separate
C3 triangle-orbit exact cover with equivariant edge gluing gives exactly the same eight admissible
free-C3 maps. The two C2 maps at (8,2) and the C3/C2 lists at (9,3) are ready for E-261103-03;
E-261103-02 has validated its encoder (read its fixed-face C2/D3 uniformity restriction). The (9,3) face sizes remain in {8,9,10,11}; 18 admissible maps
have a tripled pair (10 with a doubled pair on a shared face, 8 with it disjoint; EXACT recount, `reviews/strategy-review-2026-11-08.md` M1). Chirality at (8,2) and (9,3) follows at the census' coverage level (PROVED-1).

The (8,3) family is not censused here. The review's >=22,666 sampled classes and its checks of the
Roest-Vigh and Mizhaev maps remain session checks only. Nothing geometric has run on any focus map.

## 3d-3f, 3h-3i. E-261103-03 exact decisions at (8, 2) and (9, 3) (2026-11-04)

* **(8, 2):** both plain formulas and both uniform free-C2 formulas UNSAT-VERIFIED (EXACT; 0.0099 core-h). The geometric
  exclusion is PROVED-1 and conditional on census coverage, encoder soundness and general position; not CERTIFIED.
* **(9, 3) free C3:** all 8 uniform free-C3 formulas UNSAT-VERIFIED (EXACT). A conditional coverage draft for the
  geometric C3 family is in CONCLUSION (PROVED-1, AI review only).
* **(9, 3) plain**, solver cap 60 s unless stated: UNSAT-VERIFIED for 28 maps (5, 6, 30 in the paired pilot; 40, 48 at
  62.5 and 75.7 s in the 60/300-s grid; 19, 20, 29, 31, 43, 52, 58, 59, 60, 66, 67, 75, 83, 90 in the 80-map tranche;
  94, 100, 102, 111, 123, 171, 177, 184, 199 in unit (a); 0-4, 10, 12, 36, 38, 39, 41, 42, 74, 174, 176, 181, 200 in the
  long-cap launch at 1800 s, all 2026-11-08): 45 in total before item 5a; item 5a decided the other 158 (below), so 203 of 203, 0 SAT. Checker time is separate (map 40: 62 s).
* Solve time depends on the multiple-adjacency pattern (NUMERICAL): patterns (1,2,3) and (2,2,2) are 13 of 13
  UNSAT-VERIFIED in 22-76 s; (1,1,1,3) is 14 of 14 (solves 32-215 s; the five that timed out at 60 s, a cap
  inside the solve-time range, finished at 69-215 s); spread-out doubled pairs time out (`reviews/strategy-review-2026-11-08.md` §3.1, `-08b`).
* **Unit (a)** of week item 1 (2026-11-08): the 13 unattempted 11-gon maps at 60/120 s, one shard, 822 s wall
  (0.23 core-h), controls passed; 9 UNSAT-VERIFIED, 4 TIMEOUT. Prediction (>= 10/13) missed; item 3 kept (>= 7/13).
  Scope: these plain formulas at these caps; the TIMEOUTs are no evidence either way.
* **Long-cap launch** (item 1, 2026-11-08, `CONCLUSION` last section): 10 shards, 2.74 core-h, solver 1800 s. Controls passed (`control-f9`
  SAT, `control-f9-neg` UNSAT-VERIFIED; genus-0 submap controls). All 17 maps UNSAT-VERIFIED, 0 TIMEOUT, 0 SAT: the five (1,1,1,3) maps
  (69-215 s) and 12 maps of `1^6` (5, 523-914 s), `(1^4,2)` (5, 127-317 s) and `(1,1,2,2)/(2,3)` (2, 89-136 s; the lowest indices, not
  a sample). **Every 11-gon (9,3) plain formula (24 maps) is UNSAT-VERIFIED** (EXACT, formula scope; geometric reading PROVED-1, conditional).
  Not claimed: anything about the 60 unresolved and 98 unattempted maps, or genus-3 behaviour of the controls.
* **Item 5a** (2026-11-08, `CONCLUSION` last section): 10 shards, 18.51 core-h, longest shard 2.36 h, solver 1800 s. Controls passed in
  every shard. All 158 remaining maps UNSAT-VERIFIED (cadical 31-1239 s, slowest 69 % of the cap), 0 TIMEOUT, 0 SAT; all 158 CNFs rebuild
  to their recorded hashes. **Every admissible (9, 3) plain formula, 203 of 203, is UNSAT-VERIFIED** (EXACT, formula scope). Geometric
  reading: no S5 polyhedron at (9, 3), symmetric or not (PROVED-1, conditional on census coverage, encoder soundness with the uniformity
  reduction, one encoder, no human review). Not claimed: a CERTIFIED or reviewed theorem, archived proofs, a second implementation.
  Untested parts (lead review 2026-11-08d, A1-A2): no positive control has a pair of multiplicity >= 3 (18 of the 203 maps
  and one (8, 2) map have one); the full census has one enumerator. Week items 1, 3, 4 address them.
* **Core study E-261108-02** (week item 3, 2026-11-08, 0.07 core-h wall): PARK. 0 of the 24 11-gon plain formulas have an UNSAT
  sub-formula on <= 6 faces (clause subsets indexed by constraint face tuples, k = 3..6 exhaustive, 0 TIMEOUT; k = 7 also none;
  k = 8 undecided, 94 TIMEOUTs); controls C0/C1/C2 pass, comparators equal. Scope: this grouping and cap 20 s (CONCLUSION).
* Tranche verdict LOW-YIELD@60 s for its frozen queue; no cap above 300 s has been tried (ROADMAP week item 1). All
  manifests total about 2.0 core-h (tranche 1.50 incl. its pilot); itemised sums, hashes and `results/tranche_audit.json`
  in CONCLUSION. Large proofs are local-only with hashes in git; external certificate publication is pending.

## 3g. E-261103-05 solid-first explore controls (2026-11-04)

BENCHMARK-PASS. The disk-aware CP-SAT inner solver (1-3 runs per pair, connected disk faces) recovers both (8, 3)
objects unseeded on their own planes; random D2 seeds 0-3 are INFEASIBLE, seed 4 gives an auxiliary S1 (8, 3) object
isomorphic to Roest-Vigh's map: (24, 36, 8, -4), 28 pairs, 20 single + 8 double, eight simple 9-gons (EXACT, re-solved
by the quick suite; disk-encoding argument PROVED-1). 0.0052 core-h. Engine calibration, not a focus witness.

## 3j-3s. E-261103-04 genus ladder on 9 faces (2026-11-04 to 2026-11-07, concluded)

* The legacy triangle-to-links conversion fails on parallel-edge maps; the dart-preserving surgery gives reversible
  chains to simple spheres for all 203 admissible (9, 3) maps, Szilassi and both (8, 3) controls (PROVED-1).
* Geometric recovery: Szilassi recovered; Roest-Vigh rejected at genus 1 and Mizhaev at genus 2 (non-simple faces),
  also in the 180/600-s grid: hinge ladder UNDERPOWERED, it fails both (8, 3) controls.
* OM audits of the intermediates: Roest-Vigh g1 OM-SAT; Mizhaev g2 formula UNSAT-VERIFIED; an alternative Mizhaev
  first removal is OM-SAT and its descendants give a checked combinatorial/OM chain to a sphere (CHAIN-PASS).
* Saved-OM realization: Roest-Vigh g1 (16, 24, 8, 0) and Mizhaev g1 (16, 24, 8, 0), g2 (20, 30, 8, -2) realized,
  verifier and separate rational checker PASS (PROVED-1, auxiliary, not S5).
* Verdict: hinge ladder parked; OM-first realization of intermediates works (a tool for a future SAT model) but adds no
  (9, 3) power. About 0.47 core-h in all manifests. Details: E-261103-04 CONCLUSION.

## 3t. E-261107-01 nine-plane solid-first pilot (2026-11-07)

30 uniform 9-plane arrangements (c3 / d2p1 / random, 10 each), hard model 36 pairs, E = 39: all 30 INFEASIBLE,
5.9-21 s each (cap 180 s), controls pass (E-261107-01 CONCLUSION). EXACT computation, geometric reading PROVED-1
via the E-261103-05 encoding; no DRAT. Best Phase B pair count 32 (diagnostic only). Recorded cost 0.38
core-h; the configuration remains parked. Owner reinterpretation 2026-11-12: withdraw LOW-YIELD as an inference
about the family; recovery did not measure discovery power. No hypothesis, credence or witness change.

## 3u. E-261103-06 embedded-first R1 pilot (2026-11-07)

Szilassi map on a 28 x 28 torus mesh, damped block-coordinate flattening with a discrete intersection check: all 4
valid starts BLOCKED after 3-6 steps at energy 84-118 (start 150-191); controls pass. Local folds at mesh ring <= 1
are the rejected steps. EXACT, instance scope; UNDERPOWERED, not a refutation; idea parked, R2' not run
(E-261103-06 CONCLUSION). No hypothesis, credence or witness change.

## 3v. E-261108-01 arrangement-source sweep (2026-11-08)

300 exact 9-plane arrangements (100 Roest-Vigh + random ninth plane, 100 Mizhaev + ninth, 100 random C2-invariant),
hard model 36 pairs, E = 39, cap 60 s, 10 shards: all 300 INFEASIBLE (6-28 s each), 0 SOLID; 40/40 controls pass
(E-261108-01 CONCLUSION). EXACT computation, geometric reading PROVED-1 via the E-261103-05 encoding; no DRAT. Density
bound < 1 % pooled under an i.i.d. assumption. Recorded cost 1.33 core-h; configuration parked.
Owner reinterpretation 2026-11-12: withdraw LOW-YIELD as a family inference; discovery power was unmeasured.
The pooled bound is not a bound for another source or genus. No hypothesis, credence or witness change.

## 3w. E-261103-07 (10, 4) cost probe (2026-11-08)

10 (10, 4) admissible maps (one per fast pattern, two per slow pattern), E-261103-03 plain S5 formula, 10 shards, 2.53 core-h
(sum of shard wall times): 20/20 controls pass; 0 SAT, 0 UNSAT, **10/10 TIMEOUT** (fast 300 s, slow 1800 s). NUMERICAL, instance
scope; a timeout is not a result for any map. Pre-registered rule: "needs a speed-up first" before any full (10, 4) run; F is only
bounded below (> 3.3 over all maps, > 11 for `(2,2,2)/(2,2,2)`). No hypothesis, credence or witness change
(E-261103-07 CONCLUSION).

## 3x. E-261108-03 (10, 4) speed-up benchmark (2026-11-08/09)

10 shards, 8.59 core-h (sum of shard wall times), 2.38 h wall, no DRAT (UNSAT-SOLVER), controls pass in every shard. (10, 4) maps
96, 85, 146, 845 (solver s): kissat 1073, 2749, 693, 188; CaDiCaL `--unsat` 3119, 8420, 1415, 367; default CaDiCaL 1970, 6454 (96, 85 only);
0 SAT, three solvers agree. Best measured speed-up 2.35x (kissat on 85), `--unsat` slower than default; the 10x goal is not met.
Winner kissat (sum B 380 against 777 core-h): P(4) = P(16) = 475 core-h without DRAT (n = 1-2 per stratum, a scenario, not a bound).
NUMERICAL, instance scope; UNSAT-SOLVER is not a negative result and (10, 4) UNSATs carry the item 1 caveat. Next by the follow-up tree: Actions
calibration (I-261108-07); no holdout (P(4) > 160). No hypothesis, credence or witness change (E-261108-03 CONCLUSION).

## 3y. E-261109-01 grooved-box multiplicity control (2026-11-09)

Box with k = 2, 3 pyramidal notches across one edge, exact planes, EMBEDDED by `ladder_exact` (F 12 / 15, top/front pair shares
3 / 4 segments). E-261103-02 encoder, `submap=True`: pinned own map SAT (k = 2, 3), same planes with a swapped segment pairing
(valid map, not embedded) UNSAT-VERIFIED, unpinned k = 2 SAT. EXACT, instance scope (other multiple-segment positions, m >= 5,
unpinned k = 3 not run); lifts the item 1 caveat on the (9,3) and (10,4) UNSATs (E-261109-01 CONCLUSION).

## 3z. E-261109-02 independent census of (8,2) and (9,3) (2026-11-09)

A second enumerator (triangle-by-triangle growth, own canonical form, C search) reproduces E-261103-01 exactly: (7,1) 1,
(8,2) 2, (9,3) 240 classes with 203 admissible, same canonical sets, |Aut+| and reflexibility; 120 s for (9,3). EXACT as a
computation; coverage arguments still PROVED-1 (AI-written, no human review); the census is now two-algorithm for the class
lists. (10,4) not run (E-261109-02 README).

## 3aa. E-261109-03 second encoder on six (9,3) maps (2026-11-09)

An encoder written independently of `omsat.py` / `pilot.build` (`enc2.py`: Lemma 5.1, line-interval crossing parity, no
INCONS/RFCONS/REFLEX1/POC) matches exact geometry on 8 objects (0 mismatches, ~1,300 perturbed instances, both classes
present) and decides (9,3) maps 40, 43, 10, 30, 48, 5 UNSAT-VERIFIED in 20-81 s, as the first encoder does; all pinned
controls and unpinned Szilassi / Roest-Vigh SAT behave as expected. EXACT as a computation; the encoder's soundness is
PROVED-1 (AI-written). The (9,3) caveat now reads "two encoders agree on six maps and all controls"; the other 197 maps
are covered by the first encoder only.

## 3ab. E-261109-04 union of two matched solids (2026-11-09)

Boolean union of Szilassi with a projectively matched Szilassi (k = 4) or a tetrahedron (k = 1), exact boundary from the plane
arrangement; controls pass (identical copies return Szilassi, a distant copy fails). 128 valid samples per source: 0 boundaries
with 10 simple faces, genus 4 and a connected solid (best clean-faced A sample: genus 2, 35 of 45 pairs; B: genus 1 only).
Sampled negative at this resolution (EXACT computation, float arrangement); both sources parked, nothing excluded.

## 3ac. E-261109-05 face-contraction sieve (2026-11-09)

Owner request (lead review addendum 2026-11-09 §2). For each of the 203 admissible (9, 3) plain formulas and each face, the
clauses whose chirotope signs all contain that face (the rank-3 contraction): 0 of 203 maps killed, every sub-formula SAT
(EXACT per sub-formula), controls pass (planted core found exactly). I-261108-06 parked; the (10, 4) sweep stays unsieved.
0.052 core-h (CONCLUSION).

## 3ad. E-261109-06 (10, 4) stratum C sweep (2026-11-09/10)

Week item 1, one owner night, 10 shards, 63.84 core-h (cap 80), 6.87 h wall, controls pass in every shard. kissat rel-4.0.4,
no DRAT, cap 3600 s: all 358 queued maps UNSAT-SOLVER (148-2041 s), 0 SAT, 0 TIMEOUT; with 845 and 146 (3x) all 360 stratum C
maps decided, 1.25x the review scenario. Measured factor f = 7.16 prices A + B at 485 core-h = 6.06 laptop nights (> 4):
Actions route after week item 2. NUMERICAL, instance scope; UNSAT-SOLVER is not a negative result, strata A and B not run.
No hypothesis, credence or witness change (CONCLUSION, per-pattern table there).

## 3ae. E-261112-01 ninth-plane Stage A (2026-11-12/13)

Week item 1, one owner launch, 10 shards, 8.01 core-h (cap 12), 49 min wall, controls (C0/C1 SOLID, C2 INFEASIBLE)
pass in every shard, pilot gate passed. All 2,004 certified near-copy cell orbits (Roest-Vigh 1,006, Mizhaev 998) of the
frozen hard model (36 pairs, edge runs >= 39, genus free) INFEASIBLE in CP-SAT without proofs, 0 SOLID, 0 open.
NUMERICAL, instance scope; UNSAT-SOLVER is not a negative result; nine-plane discovery power unmeasured; Stage B cells,
walls and other sources not run. OPEN@8.01 core-h; no hypothesis status, credence or witness change (CONCLUSION).

## 3af. E-261110-02 S6 (10, 3) twenty-map night (2026-11-13)

Week item 2, one owner launch, 10 shards, 20.03 core-h (cap 80), 2.0 h wall, controls pass in every shard (bridge gate
and pilot in prep). kissat rel-4.0.4, no proofs, cap 3600 s, `submap=True`: all 20 maps of Lutz's (10, 3) list TIMEOUT,
0 SAT, 0 UNSAT. NUMERICAL, instance scope; a timeout says nothing about existence. OPEN@20.03 core-h, solver-limited;
"> 20 % timeouts" rule -> escalated. No hypothesis status, credence or witness change (CONCLUSION).

## 3ag. E-261113-01 symmetric S6 (10, 3) (2026-11-13)

Week item 1. (a) Lutz #15 with rotation group T (planes `|x| = |y| = |z| = 1`, `n_i . p = t`): 0 EMBEDDED over all 48
equivariant labellings and every interval and wall of `t`; family scope, exact computation (`tetra.py`, not in
`verify_all`), reduction PROVED-1, unreviewed. (b) one owner launch, 10 shards, 0.034 core-h, controls pass: the ten
uniform C3 / free C2 `submap=True` formulas all UNSAT-SOLVER in <= 4.1 s (kissat, no proofs), 0 SAT: instance scope,
ranks these ansatzes below the asymmetric formulas, no negative claim. Not run: fixed-face C2, improper symmetries.
OPEN@0.034 core-h; no hypothesis status, credence or witness change (CONCLUSION).

## 3ah. E-261113-02 (10, 2) calibration rung (2026-11-13)

Week item 2. 50 of Lutz's 865 (10, 2) maps plus the witness map #739, kissat seeds 0-2, `submap=True`, no proofs, one
owner launch, 0.239 core-h, controls pass: 153/153 SAT, median 0.83 s, max 5.2 s, no timeout, no seed spread; the
frozen bridge realized 16 of 153 models (13 maps, `--target S6` PASS in the run; control objects, not headlines).
Readings: LIGHT (the (10, 3) timeouts read "probably UNSAT" for planning only), BRIDGE < 50 %, CHEAP (full 865 next).
Instance scope, NUMERICAL timing; nothing about (10, 3) existence (CONCLUSION).

## 3ai. E-261110-05 immersion-only and segment-free formulas (2026-11-13)

Week item 3. Eight maps ((8, 2) #0, #1; (9, 3) #40, 43, 10, 30, 48, 5), kissat, no proofs, cap 900 s, 0.44 core-h,
controls pass. V2 (no SEGMENT_DISJOINT) UNSAT-SOLVER on all eight; V1 (immersion-only) UNSAT-SOLVER on both (8, 2) maps,
SAT on five (9, 3) maps, TIMEOUT on #5. Readings: H-261110-01 weakened (planning evidence); triples carry the (9, 3)
refutation; LOCAL at (8, 2) -> one core-mining session. Instance scope, no negative claim (CONCLUSION).

## 3aj. E-261113-04 cube-and-conquer pilot on (10, 4) maps 96 and 85 (2026-11-13)

Week item 4, gate of E-261110-06. march_cu not buildable in the prep session, so segment-order cubes (three order
literals per doubled pair, 512 cubes per map), kissat, no proofs; one owner launch, 1.08 core-h, controls pass,
speed calibration 0.92. Summed cube time >= 1.07x (96) and >= 0.92x (85) the monolithic time before the arm cap,
0 SAT: **PARK** for these cubes at this budget (NUMERICAL, instance scope; not a verdict on march_cu or other cubes).
E-261110-06 takes its "one explore night" branch, scheduled only by a lead review (CONCLUSION).

## 3ak. E-261113-03 rung-below cell census (2026-11-13/14)

Week item 5, gate of Stage B. Pilot plus one owner day run, 10 shards, 15.97 core-h (cap 20), 1 h 36 min wall,
controls pass in every shard (planted cells P0, P4 SOLID unaided). All 25,531 certified generic eighth-plane cells over
seven planes of Roest-Vigh (deletions 0 and 4), frozen Stage A model at eight faces (28 pairs, edge runs >= 30, genus
free), CP-SAT without proofs: 25,527 UNSAT-SOLVER, 4 SOLID (the two planted cells and one far cell per deletion), every
SOLID with Roest-Vigh's map (genus 3), exact check in the worker; 0 open. Discovery power of the cell method measured at
this rung; one map class (H0). EXACT for the four cells, NUMERICAL otherwise, instance scope; one solid per cell, walls
and other sources not run. Stage B parked at this budget; OPEN@15.97 core-h; no hypothesis status, credence or witness
change (CONCLUSION).

## 3al. E-261114-02 bridge recovery control (2026-11-14)

**ADEQUATE** (NUMERICAL recovery rates, saved-file exact checks; control-instance scope).
The registered known-realizable chirotope recovery gate passes, and the five discovery maps each recover.
Use at least thirty models per target SAT; no realizer detour. H-261110-03 and A/B/C stay unchanged.
These are (10,2) controls, not a (10,3) result. Counts, CPU accounting and limits:
`experiments/E-261114-02-bridge-recovery-control/CONCLUSION.md`.

## 3am. E-261114-01 normalised S6 prep and pilot (2026-11-14)

**NO-DAY-RUN**, OPEN / solver-limited at the registered pilot budget. Soundness argument PROVED-1,
control-instance checks pass; normalized target pilots both TIMEOUT, no negative claim (SPEC §4).
The full day run was not started. Registered next step: E-261114-03 (week item 4) before item 2.
H-261110-03 and A/B/C unchanged. Counts, NUMERICAL timings, scope and accounting limits:
`experiments/E-261114-01-normalised-s6-10-3/CONCLUSION.md`.

## 3an. E-261114-03 hull-vertex chart pilot (2026-11-14)

**UNRESOLVED / OPEN, solver-limited** (NUMERICAL timing, control-instance checks; lemma PROVED-1).
Re-charting and orientation-mutation controls pass; all small-pilot cubes TIMEOUT. The full pilot
was not run; neither a speedup nor a kill ratio is established against the censored baselines.
No geometric negative or new focus witness. H-261101-06 and A/B/C unchanged; next: week item 2.
Counts, saved verification and accounting limits: `experiments/E-261114-03-hull-vertex-chart-pilot/CONCLUSION.md`.

## 3ao. E-261110-06 normalised S5 (10,4) A+B owner run (2026-11-14)

**COMPLETE-UNSAT-SOLVER** (NUMERICAL timings, SPEC §4 instance scope).
The frozen A+B queue is complete, with no SAT, timeout or error; no checked proof or geometric negative.
Saved controls and source/environment provenance match; record, coverage and solver-log checks PASS.
No candidate to verify. H-261101-07 and A/B/C unchanged; no FD or witness row changes.
Week item 2 done; item 5 next. Proof replay and the (11,5) probe go to the lead.
Counts, costs and evidence: `experiments/E-261110-06-s5-10-4-strata-ab-remainder/CONCLUSION.md`.

## 3ap. E-261114-04 immersion face-group cores (2026-11-14)

Week item 5 completed; park. Exhaustive normalised V1 restrictions on both (8,2) maps;
controls and provenance/coverage audit PASS, checked Boolean SAT assignments.
NUMERICAL planning evidence, instance scope; UNSAT-SOLVER only, no geometric exclusion.
The core uses all face groups while circuits retain all eight planes; see
`experiments/E-261114-04-immersion-core-8-2/CONCLUSION.md`. Hypotheses and A/B/C unchanged.

## 3aq. E-261116-01 S5 (11,5) census and cost probe (2026-11-16)

**NO-SWEEP-SYMMETRIC-SLICE**; completed owner probe, no SAT or candidate.
NUMERICAL, SPEC §4 instance scope; censored pricing closes the full-sweep and S0-probe gates.
Census coverage retains its existing PROVED-1 argument; controls reused, provenance audit PASS.
No geometric exclusion, discovery-power claim or change to H-261101-07 / S0 credences.
Registered (11,5) follow-up: I-261116-04; next week item: E-261116-02.
Counts, costs and checks: `experiments/E-261116-01-s5-11-5-census-cost-probe/CONCLUSION.md`.

## 3ar. E-261116-02 S6 (10,3) cube pilot (2026-11-16)

**BOTH-DECIDED-UNSAT-SOLVER**; the registered owner-night gate passes.
NUMERICAL, SPEC §4 instance scope; both pilot methods agree, no checked proof or geometric negative.
Fresh formula-hash, control, provenance, coverage, log and budget audit PASS; no candidate.
Select monolithic `kissat --sat` for the follow-up; prepare its PLAN and launcher, reusing pilot decisions.
H-261110-03 and S0 A/B/C unchanged; other asymmetric maps not run with these settings.
Counts, costs and accounting limits: `experiments/E-261116-02-s6-10-3-cube-pilot/CONCLUSION.md`.

## 3as. E-261116-05 S6 (10,3) SAT-oriented owner run (2026-11-16)

**ALL-20-DECIDED-UNSAT-SOLVER**: Lutz #3-#20 decided by monolithic `kissat --sat`, #1/#2 reused (3ar).
NUMERICAL, SPEC §4 instance scope, the twenty normalised uniform formulas only; no candidate, no checked
proof, no geometric negative. Fresh CNF-hash, log, provenance, coverage and budget audit PASS.
Usable for planning (S6 (10,3) by these formulas exhausted at solver level), not an exclusion; a checked
replay is idea I-261116-05 (owner's word needed). H-261110-03 and S0 A/B/C unchanged.
Counts, costs, controls and limits: `experiments/E-261116-05-s6-10-3-sat-night/CONCLUSION.md`.

## 3at. E-261116-04 polar transfer of the HLZ (10,3) realizations (2026-11-16)

**NO-CHART-EMBEDDED**: the polar planes of the 20 EG-Models 2006.02.001 realizations (one per vertex-minimal (10,3)
map), every chart (56137, cells with margin >= 1e-7), give no EMBEDDED polyhedron and no `--target S6` PASS.
NUMERICAL, SPEC §4 instance scope: these realizations only; not a non-existence statement. Controls: octahedron ->
cube (9 of 52 EMBEDDED) and the Szilassi round trip (1 of 307, S6 PASS at (7,1)). I-261116-01 parked. H-261110-03 and
S0 A/B/C unchanged. Counts and limits: `experiments/E-261116-04-polar-transfer-10-3/CONCLUSION.md`.

## 3au. E-261117-01 Cayley census of face-transitive cubic (9, 4) maps (2026-11-17)

**NO-ADMISSIBLE-CAYLEY-9-4**: every cubic (9, 4) map with all face pairs adjacent and Aut+ transitive on the faces
(a Cayley map of Z9 or Z3 x Z3) is one of two classes, both with repeated vertex triples, so inadmissible; none
is the map of a nine-face polyhedron. EXACT computation (two enumerators agree; K7, K12 and Roest-Vigh controls;
reproduced by `verify_all`), coverage PROVED-1. Scope: cubic, genus 4, face-transitive; genus 7 and all other
(9, 4) maps not covered; no formula ran. (8, 3): six classes (D4 5, Q8 1), Roest-Vigh's among them. H-261101-07
unchanged. Counts: `experiments/E-261117-01-cayley-census-9-4/CONCLUSION.md`.

## 3av. E-261117-02 Plane-only symmetry in a moved chart, seven-plane C2 rung (2026-11-17)

**GATE PASSED**: with a far rational plane as infinity, Szilassi's fixed-face half-turn family is uniform for the
encoder and the frozen engine of E-261103-05. Szilassi control chain EXACT (plane-only determinants, chart missing
the solid, moved signs and embedding, planted recovery); the correct gauge with symmetry clauses is `build_sym`'s
orbit gauge: `symbreak` is not equivariantly reachable and its plane-only formula is UNSAT-SOLVER (it would exclude
Szilassi). Rung: C2 3 x 2 + 1 finds the Szilassi type in 37 of 13495 draws, the asymmetric baseline in 3 of 13490
(NUMERICAL, box [-8, 8], cap 10 s, E = 21; 40 recoveries EXACT, no new object). Not measured: nine planes,
plane-only formulas at 12 elements ((11, 5) stays priced out), the perturbation step. Item 5's C2 4 x 2 + 1 arm is
open. 0.94 core-h. Counts: `experiments/E-261117-02-moved-chart-plane-symmetry/CONCLUSION.md`.

## 3aw. E-261116-07 Census-free formula P3 v2, ladder L0-L3 (2026-11-17)

**NO MODEL, BUDGET STOP (UNDERPOWERED@5.5 core-h)**: the census-free CP-SAT formula (uniform, cubic, one disk face
per plane) passed every stage-A control (L0 240/240 K13 verdicts, Roest-Vigh, Mizhaev and perturbed Szilassi EXACT,
negatives INFEASIBLE, both known (8, 3) chirotopes reachable in the gauge, cube 5) and decided (7, 21) unpinned in
8 s, realized to the Szilassi type with `--all-pairs` PASS (EXACT, a recovery). Stage B: all 16 cubes of (8, 30), of
(9, 39) and of (8, 36) ended UNKNOWN at their caps (225 / 450 / 560 s, one seed, one worker), cube 5 with the two
known objects included: no UNSAT-SOLVER, no model, gate not passed (NUMERICAL, this host and caps). No claim on
(8, 3) or (9, 4) existence; STATUS 3d untouched. Method parked, not refuted; a rerun must change the search.
5.66 core-h. Counts: `experiments/E-261116-07-census-free-s1-ladder/CONCLUSION.md`.

## 3ax. E-261117-03 P4 patchwork chirotopes, C0-C2 (2026-11-17)

**OPEN AT SEVEN FACES, UNDERPOWERED AT NINE ELEMENTS (0.87 core-h)**: the per-minor matching certificate (potentials
scaled by 4) agrees with brute force on 74,536 4 x 4 matrices (NUMERICAL; completeness PROVED-1). Amended to one box
K = 32 and n <= 9: perturbed Szilassi's chirotope is coherent patchwork (EXACT, instance), and Szilassi's map formula
AND P4 returns in 69 s a chirotope whose patchwork matrix, at t = 1/3 and charted to integers, passes `--target S5`
(EXACT; the known Szilassi type, realized by construction without a bridge). Roest-Vigh, Mizhaev and the 17 K13 solids
UNKNOWN at 90 s; the 16 S6 (10, 2) controls (committed after `candidate-check`, `witnesses/s6_10_2_controls/`) and
K < 32 not run. No non-membership claim. Counts: `experiments/E-261117-03-patchwork-chirotope-probe/CONCLUSION.md`.

## 3ay. E-261110-04 symmetric families at nine planes, owner night (2026-11-18)

**LOW-YIELD (63.8 core-h)**: no nine-face all-pairs solid. Frozen engine of E-261103-05, cap 20 s: C3 3+3+3 in the
[-8, 8] box (standard chart) and C2 4 x 2 + 1 in a moved chart, each at E = 45 and 51, about 3,830 arrangements per
cell, 10-19 % UNKNOWN at the cap; the rest INFEASIBLE (`UNSAT-SOLVER` level, no proofs). Zero hits reject a hit rate
p >= ~9e-4 per decided arrangement for these families, box, cap and E only (NUMERICAL, sampling); nothing about UNKNOWN
units, other boxes, caps, charts, E = 39 or ten planes. Geometric boxes +-q^w (q = 2, 3, w <= 3) at eight planes,
E = 36: 0 solids in 551 / 557 distinct chirotopes (draws repeat), below K13's uniform-box 17 / 240; the geo arm is
parked. Controls passed; no candidate. Counts: `experiments/E-261110-04-genus-free-9-10-faces-sweep/CONCLUSION.md`.

## 3az. E-261118-04 (9, 3) one-face deletion sieve, pilot only (2026-11-18)

**OPEN-LOW@1.1 core-h, 2 of 203 maps**: the (9, 3) map formula with the own conditions of one face S dropped and plane S
kept (owner's choice; a planar but possibly defective S, not the curved face of I-261118-04). Controls passed. Map 29:
S = 5 and S = 8 SAT (EXACT, formula scope; both models unrealized by the bridge, no final polynomial), the other seven
faces UNSAT-SOLVER; map 0: all nine TIMEOUT at 300 s. The full sieve projected to 40-150 core-h and was not run (owner).
Nothing about curved faces, other maps, or realizability. Counts: `experiments/E-261118-04-one-face-deletion-sieve-9-3/CONCLUSION.md`.

## 3ba. E-261118-01 N1b, the face-transitive (8, 3) classes by formula (2026-11-18)

**COMPLETE-UNSAT-SOLVER@0.004 core-h (classes 1-5)**: the plain and normalised S1 formulas at 9 elements of the five
face-transitive (8, 3) classes other than Roest-Vigh's (section 3au), with the mirror maps of the chiral ones: all 16
UNSAT-SOLVER in seconds (instance scope, no proofs; ranking only). Controls passed; Roest-Vigh's class SAT in all four
formulas and realized by the bridge (`--all-pairs` PASS, the known object). No new eight-face object; nothing about
realizability of classes 1-5 or non-face-transitive maps. `experiments/E-261118-01-face-transitive-8-3-formulas/CONCLUSION.md`.

## 3bb. E-261118-02 P3-sym, the equivariant census-free formula (2026-11-19)

**Rung PASS; nine faces UNDERPOWERED@17.0 core-h**: the P3 formula with a group action on the planes (soundness
PROVED-1) returned Roest-Vigh's (D2) and Mizhaev's (S4) eight-face maps unaided in seconds, both realized
(`--all-pairs` PASS, known objects). C3 3+3+3 at nine faces, E = 45, 51, 57: UNKNOWN at 1 h on 5 workers each, one
seed; the plain cube 5 UNKNOWN at 15 min on 8 workers. No nine-face model; nothing about existence. Cs 4 x 2 + 1 and
Cs 3 x 2 + 3 are outside the formula's uniform domain (forced zero sign, PROVED-1). `experiments/E-261118-02-equivariant-census-free-formula/CONCLUSION.md`.

## 3bc. E-261118-03 (11, 5) plane-only C2 slice (2026-11-19)

**Proper half-turn slice UNSAT-SOLVER@1.0 core-h**: the plane-only C2 formula in a moved chart (E-261117-02) of each
of the 20 admissible (11, 5) maps with Aut+ = 2 (one involution, one fixed face each) is UNSAT-SOLVER on kissat seeds
0-3, 80 of 80 units, map medians 17-90 s (the plain 12-element median was censored at 3600 s, 3aq). Controls pass,
including symmetric 12-element configurations pinned under the symmetry and gauge clauses (100 of 100 SAT). No SAT,
no candidate, no proof: planning only. Not run: improper symmetries (no uniform formula exists for them: lead review 2026-11-19, PROVED-1 sketch) and the
3962 asymmetric maps; (11, 5) closes for the laptop. `experiments/E-261118-03-s5-11-5-plane-only-price-probe/CONCLUSION.md`.

## 3bd. E-261119-01 P3-sym power ladder on known answers (2026-11-20)

**Discovery PASS; refutation UNDERPOWERED@10.0 core-h; symmetric (8, 3) slice OPEN**: unpinned P3-sym with free C2 at
(8, 36) (66 quad orbits) returned Mizhaev's and, after map blocking, Roest-Vigh's map in 59 s and 81 s (realized,
`--all-pairs` PASS, known objects), then UNKNOWN at 1.5 h: a third symmetric (8, 3) map is neither found nor excluded.
Free C2 at (8, 30) and C3 3+3+3 at (9, 39), decided negatives (3d), UNKNOWN at 1 h: no refutation power at 66 / 72
orbits, so the nine-face UNKNOWNs of 3bb carry no information. Method scope: one host, one seed, 5 workers.
`experiments/E-261119-01-p3sym-power-ladder/CONCLUSION.md`.

## 3be. E-261119-02 stage A: symmetric nine-face census (2026-11-20)

**Both families complete and pass their gates (EXACT; coverage PROVED-1; maps, not polyhedra)**: C3 3+3+3 at (9, 4) has
118 admissible map classes (18 demand classes, 162 units; 86 with no fixed triangle, 32 with three); C2 4 x 2 + 1 at
(9, 4) has 12444 (497 units); 23 classes carry both actions. Every control exact (C3 (9, 3) = the census's 8; C2 4 x 2 + 1
(9, 3) = the census's 24; free C2 (8, 2) = 2; (7, 1) = Szilassi), every action checks; the free-C2 (8, 3) list has 790
classes and holds both known maps. 807 of 807 units complete in 88 s wall, 0.24 core-h. Stage B (per-map symmetric
formulas) is not run; no existence or non-existence statement for nine faces follows.
`experiments/E-261119-02-symmetric-nine-face-census/README.md`.

## 3bf. E-261119-02 stage B pass 1: per-map symmetric formulas at (9, 4) (2026-11-20)

**Both families: every uniform symmetric (9, 4) formula UNSAT-SOLVER (planning only, no proof)**: all 12562 records of the
3be lists (C3 3+3+3 118 in the standard chart, C2 4 x 2 + 1 12444 plane-only in a moved chart; one rotation group each)
decided UNSAT-SOLVER by kissat within the 30 s cap (max 0.63 s, 2096 solver-s); no SAT, no UNKNOWN, so no pass 2. Controls:
the pinned f9 pair and the runner's controls passed on all 10 shards; the 33 pricing records replicated (same status and
formula hash); the rung of amendment 2 and the formula controls of `controls_b.py` hold (README). 1.83 core-h, 11 min wall.
Scope: these exact formulas only; nothing about non-symmetric realizations of these maps, mirrors, C2 3 x 2 + 3, or other
genera, and no negative claim without a checked replay. `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

## 3bg. E-261119-02 amendment 4: C3 3+3+3 census at (9, 5) (2026-11-20)

**No admissible C3 3+3+3 map at (9, 5) (EXACT; coverage PROVED-1)**: all 498 units (83 demand classes, Burnside-checked,
one fixed triangle forced) complete with no exact cover; the C3 (9, 3) control is exact. Consistent with the Z3
fixed-point argument (one fixed point is impossible, PROVED-1). Scope: dual maps of cubic solids (admissible
triangular maps) only. Not run: the C2 4 x 2 + 1 (9, 5) census (owner night, amendment 4); nothing about mirrors, other
actions or genera. `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

## 3bh. E-261119-02 amendment 4: C2 4 x 2 + 1 census at (9, 5) (2026-11-22)

**978228 admissible C2 4 x 2 + 1 map classes at (9, 5) (EXACT; coverage PROVED-1)**: all 12288 units (demand classes,
Burnside-checked) complete, in 12 of 16 multiplicity strata; the four C2 controls hold and every action checks. Owner
night 2026-11-21 (two launches, resumed by claim files), ~12.4 of the 40 core-h cap with the pilots. Maps only: no
formula run at genus 5 yet. Scope: dual maps of cubic solids (admissible triangular maps) with this action; nothing about
mirrors, other actions or genera. `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

## 3bi. E-261116-09 uniformity, perturbation and symmetry lemmas; family ablation of stage B (2026-11-22)

* **L1-L5 PROVED-1** (single AI author): cubic objects perturb to uniform ones (L1), equivariantly for C3 3+3+3, C2 4 x 2 + 1 and free C2 at eight (L2, witnesses EXACT); symmetric nine-face S1 objects carry one of the two actions unless Cs (L3); eight-face ones a free half-turn unless C1, Cs, C7, C7v (L4); (11, 5): improper symmetries are mirrors only (L5).
* **L6 PROVED-1, local check EXACT**: vertices of degree <= 4 resolve to cubic ones (same faces, genus, adjacencies; one new edge each); degree 5-6 not run, so (8, 2) / (9, 3) cover "degree <= 4", not all non-cubic objects.
* **Ablation (UNSAT-SOLVER)**: no common small family set; dropping SYM keeps all 69 priced stage-B formulas UNSAT; the plain formula is UNSAT-SOLVER on 36 of 36 priced (9, 5) and 23 of 33 (9, 4) records (rest UNKNOWN at 5 s), on none of the (9, 3) rung.
* **Lemma P, collinear-segment parity (certificates EXACT, reading PROVED-1)**: a GF(2)-inconsistent SEGMENT_DISJOINT system excludes 3 of 36 priced (9, 5) maps outright (any symmetry); with SYM, 17 (map, action) pairs of 69 under their action. Scope: these records; controls pass (SAT (8, 3) units consistent).
`experiments/E-261116-09-uniformity-perturbation-lemmas/CONCLUSION.md`.

## 3bj. E-261119-03 Cayley census of face-transitive cubic (9, 7) maps (2026-11-22)

**NO-ADMISSIBLE-CAYLEY-9-7**: every cubic (9, 7) map with all face pairs adjacent and Aut+ transitive on the faces
(a Cayley map of Z9 or Z3 x Z3, valency 14) has a repeated vertex triple, so none is the map of a nine-face
polyhedron. EXACT computation (two enumerators agree on every count; rung reproduces section 3au's brute counts;
K7, K12 controls), coverage PROVED-1. With 3au the face-transitive nine-face slice is empty at genus 4 and 7.
Scope: cubic, face-transitive; genus >= 10 and non-face-transitive maps not covered; no formula ran (owner
exception to T + D >= 3; ~2.0 core-h, 1.7 of them an aborted launch). H-261101-07 unchanged.
`experiments/E-261119-03-cayley-nine-faces-genus-7/CONCLUSION.md`.

## 3bk. E-261117-04 P6 stage A: the equivelar (8, 3) rung and the enrichment control (2026-11-22)

**RUNG PASSED; only the known maps SAT**: the equivelar (8, 3) census (seven 2-regular extra-edge patterns) has 97
classes, 51 admissible (EXACT computation, coverage PROVED-1; every census control passed). The plain sub-map formula
(9 elements, no generator, code orientation, kissat 60 s) is SAT on exactly 2 of the 51 admissible classes, Roest-Vigh's
and Mizhaev's, both realized unaided by the first model (`--all-pairs` PASS, (24, 36, 8, -4): the known objects), and
UNSAT-SOLVER on the other 49; on the 745 non-equivelar free-C2 (8, 3) maps it is SAT on 0 (745 UNSAT-SOLVER). Pinned
controls passed on 10 shards; 0.18 core-h. Scope: these formulas only, planning only, no proof; not that the two solids
are the only (8, 3) ones, nothing about non-equivelar maps without a free half-turn or about mirror-orientation formulas.
H-261101-07 unchanged. `experiments/E-261117-04-equivelar-price-pilot/README.md`.

## 3bl. E-261117-04 P6 stage B: the equivelar (9, 4) census (2026-11-22)

**CENSUS COMPLETE**: the equivelar (9, 4) maps (eight 2-regular extra-edge patterns, 240 root-stride units, all
complete) form 4118 classes, 1071 admissible (960 with trivial Aut+, none reflexible) (EXACT computation, coverage
PROVED-1). Every control passed: the (8, 3) census reproduced through the changed path, both face-transitive (9, 4)
classes present (inadmissible), the 111 symmetric equivelar codes present, and every admissible class with a C3 3+3+3
or C2 4 x 2 + 1 rotation in the E-261119-02 lists. 3.1 core-h. Scope: an enumeration only, nothing about
realizability. No hypothesis moves. `experiments/E-261117-04-equivelar-price-pilot/README.md`.

## 3bm. E-261119-02 concluded: the random 10 % of the C2 4 x 2 + 1 (9, 5) list (2026-11-22)

**97830 of 97830 uniform symmetric formulas UNSAT-SOLVER (no proof; planning only)**: chunks 0-9 of the frozen random
order (seed 2611220601) of the 978228 maps of 3bh, one rotation group each, kissat cap 5 s (max 2.01 s, mean 0.158 s),
no SAT, no UNKNOWN, no TIMEOUT; controls pass on every shard-chunk; 14.32 core-h, ~1.4 h wall (owner launch, one stop
and resume; the 5 in-flight units rerun). Power (formula scope): per-map SAT rate < 3.1e-5 on the sample (rule of
three, 95 %); a single SAT formula escapes the 10 % with probability 0.90; at most 28 SAT formulas among the 978228 at
95 % (hypergeometric). Nothing about chunks 10-99 (postponed by the owner), non-symmetric realizations, mirrors, other
genera. The symmetric route is closed for the laptop at genus 4 (not refuted). Records: the free half-turn inventory
of the 790 free-C2 (8, 3) maps is 862 labelled actions, not the 822 of stage A (the 40 missing were not run:
amendment 7 skipped); the 42 % parity rate of 3bi is pooled by triple-pair count (single strata reach 16 of 33 and
2 of 4, NUMERICAL); the C3 axis-alternation lemma is a paper item only (OUTLINE B8). H-261101-07 stays open, links
removed. `experiments/E-261119-02-symmetric-nine-face-census/CONCLUSION.md`.

## 3bn. E-261117-04 P6 stage C: the plain (9, 4) pass (2026-11-22)

**1071 of 1071 plain sub-map formulas UNSAT-SOLVER (no proof; planning only)**: one per admissible equivelar (9, 4)
class of 3bl, in its code's orientation, 10 elements, kissat seed 0, cap 60 s (mean 11.0 s, max 54.9 s), 0 SAT, 0
TIMEOUT; the ten K2 maps UNSAT-SOLVER again; build controls, the pinned f9 pair and the runner's convex controls pass on
every shard. 3.43 core-h, ~23.5 min wall (lab run; a stratified first chunk of 91 priced the rest). With 3bk: the
plain pipeline recovers both known (8, 3) solids and finds no SAT formula on the equivelar (9, 4) slice. Nothing about
non-equivelar (9, 4) maps, mirror formulas, non-realizability (no checked proof) or other genera. H-261101-07 stays
open; no credence move; the lead re-plans. `experiments/E-261117-04-equivelar-price-pilot/CONCLUSION.md`.

## 3bo. E-261123-01 the full cubic (8, 3) census and plain pass (2026-11-23)

**Census: 344084 classes, 42122 admissible** (all 1806 inputs of `extra_graphs(8, 8)` complete; EXACT computation,
coverage PROVED-1; census controls pass, the (8, 2) census reproduced by the same path). **Plain pass: 42120 of 42122
admissible classes UNSAT-SOLVER, 2 SAT = Roest-Vigh's and Mizhaev's maps, both realized unaided** (code orientation,
9 elements, kissat seed 0, cap 60 s, max 2.81 s; 796 classes carry stage A's statuses, 3bk; 0 TIMEOUT, 0 ERROR; pinned
and convex controls pass on all 30 shard runs). Each of the 68 extra-edge degree sequences outside the
equivelar 22222222 (69 in all) is all UNSAT-SOLVER (formula scope, planning only; observed 0 of N, no transferred rate). Step 0:
two truncated-solid nine-face genus-3 fixtures with eight doubled pairs, EMBEDDED, plain formulas SAT unaided at 10
elements and bridged (I-261123-02). 10.0 core-h, lab-run. Nothing about non-realizability (no checked proof),
non-cubic objects, other genera or (9, 4); by the week tree no non-equivelar (9, 4) laptop run (I-261123-03 tried);
a replay only on owner decision O4. `experiments/E-261123-01-full-8-3-classification/CONCLUSION.md`.

## 3bp. E-261123-02 P3 with guarded face-label breaking, refutation rung (2026-11-23)

**UNDERPOWERED@1.0 core-h, parked: 0 of 16 (8, 30) cube formulas decided at 225 s** (one seed, one worker; all
UNKNOWN at the cap, as without breaking in 3aw); (9, 39) not run by the tree. The breaking (faces by size, the
multiplicity word lex-<= under adjacent equal-size swaps; sound and covering over the 16 cubes, PROVED-1) passed
every stage-A control after one repair: the first key, multiplicity then vertex word (owner's deviation), failed the
unpinned (7, 21) control (UNKNOWN at 1200 s; 14 s with the multiplicity key). EXACT: the multiplicity key keeps
192 and 1440 labellings on the two admissible (8, 2) classes (8 and 48 with the vertex word); 128 = |Aut(M)| on
Roest-Vigh's map but 32 = 2 |Aut(M)| on Mizhaev's, two locally minimal words (erratum 2026-12-02, lead review check K2:
"exactly |Aut(M)| per map" was wrong; soundness and coverage unaffected). Nothing about UNSAT at (8, 30), (9, 39), discovery or (9, 45); the vertex-word key was never run on a rung.
Both nine-face gates closed: owner decision O5. `experiments/E-261123-02-p3-guarded-label-breaking/CONCLUSION.md`.

## 3bq. E-261202-01 (8, 4) on the C4 and free Klein-four slices, and the known arrangements (2026-12-02)

**The C4 and free Klein-four cubic (8, 4) families have 112 and 201 classes** (EXACT computation, coverage PROVED-1:
the review's construction equals an independent family filter of the 42122 admissible (8, 3) classes at genus 3, 38
and 25). **All 313 plain formulas UNSAT-SOLVER** (code orientation, 9 elements, kissat seed 0, cap 60 s, max 0.84 s;
0 SAT, 0 TIMEOUT; pinned and convex controls pass on all 8 shards). **Arm B: Roest-Vigh's, Mizhaev's and E-261113-03's
four SOLID arrangements INFEASIBLE at >= 42 edge runs** (CP-SAT, no certificate), each SOLID at >= 36 (control).
0.08 core-h. (8, 4) parked on these slices (planning only); nothing about free-C2 or asymmetric maps, other
arrangements, non-realizability or genus >= 5. `experiments/E-261202-01-8-4-symmetric-slices/CONCLUSION.md`.

## 3br. E-261209-01 pure connected patches (2026-12-10)

* EXACT controls by fransys-code. P1/P2 pass all-pairs at (64,96,12,−20) in verify_all. Scope of the 175 reported types remains CLAIMED.
* [Conclusion and erratum](experiments/E-261209-01-genus-reduction-patches/CONCLUSION.md). MISS@0.04 core-h on 11,468 pure connected changes of 1–4 bounded cells on four seeds. All 16 all-pairs passes have genus 11. Only this family is parked.
* [Review recount](reviews/strategy-review-2026-12-10-codex-checks/audit.log) (PROVED-1). Of 164 lower counts, 28 pass geometry separately. Eight have genus 10 and 64 pairs. None passes S1.
* [C5](reviews/strategy-review-2026-12-10-codex.md#cross-review-of-the-remaining-draft). Hinted CP-SAT OPTIMAL 96 at K≤8 on each published parent, solver level only. K counts original single pairs losing any old segment.
* [Ordered control recovery](reviews/strategy-review-2026-12-10-codex-checks/independent.log) (PROVED-1) found all 66 pairs at genus 11 on both arrangements. The registered genus ≤10 test is 3bs.

## 3bs. E-261212-01 eight inward orientations (2026-12-12)

* [Conclusion](experiments/E-261212-01-inward-orientations/CONCLUSION.md). P1 and P2 planes, inward masks 0, 15, 240, 255, free cells, all 66 pairs, V≤60 (genus ≤10). All eight formulas UNSAT-SOLVER (CaDiCaL, no proof, planning only), 0.11 core-h. No model, no cap.
* Controls passed on the same encoder. Unhinted V=64 all-pairs and V=60 64-pair solids on both arrangements, planted accept and reject, strict slack of the bound.
* Scope is these eight formulas. The other 400 / 430 surviving masks, other offsets and other arrangements were not run. No negative claim.
* [Review audit](reviews/strategy-review-2026-12-12-checks/audit.log) (PROVED-1). All saved cuts separate the anchors. All units exited normally.
* [Held-out mask check](reviews/strategy-review-2026-12-12.md#a-transferable-cut-from-the-neighbour-requirement) (PROVED-1, conditional on the logs). One strengthened clause per cut covers 1,011 of 1,019 recorded rounds. No speed measurement.

## 3bt. E-261212-02 four non-invariant orientations, paired cost test (2026-12-12)

* [Conclusion](experiments/E-261212-02-paired-orientations/CONCLUSION.md). P1 masks 820 and 22, P2 masks 407 and 24, free cells, all 66 pairs, V≤60. All four UNSAT-SOLVER in both versions (CaDiCaL, no proof, planning only), 0.023 core-h. No model, no cap.
* Cut library (one strengthened clause per archived cut): valid comparison, gate missed, 2 strict wins (3 needed) and cost ratio 1.71 (0.75 allowed). Parked by the registered rule. The cases were too easy to price it on hard masks.
* All eight controls passed, including the forced timeout. Hashes and live cuts rechecked.
* Scope is these four formulas. The other surviving orbits, offsets and arrangements were not run. No negative claim.
* [Review count](reviews/strategy-review-2026-12-12b.md#independent-count-and-scope) (PROVED-1). Removing both pilots leaves 109 P1 and 115 P2 orbits. [Sign transport](reviews/strategy-review-2026-12-12b-checks/row_signs.log) checks the bits on equivalent descriptions of the known controls.

## 3bu. E-261212-03 sweep of the remaining 224 orientation orbits (2026-12-12)

* [Conclusion](experiments/E-261212-03-orbit-sweep/CONCLUSION.md). P1 and P2 planes, one mask per D2 orbit, free cells, all 66 pairs, V≤60. All 224 attempted once: 219 UNSAT-SOLVER (CaDiCaL, no proof, planning only), 5 UNKNOWN at the 30 s cap, 0 NOT RUN, 0.327 core-h. No model.
* Unresolved: P1 masks 245, 247 and P2 masks 241, 245, 247.
* Controls passed, with equal inventories from two implementations and a forced timeout on each shard. All formula hashes rebuilt, all live cuts rechecked.
* Scope is the 219 completed formulas. The inventory is not exhausted; other offsets and arrangements were not run. No negative claim.

## 3bv. S1 solids with 11 and 16 faces by joint annealing of planes and cells (2026-12-22)

* Found in a lead review session, not in a pre-registered experiment ([draft review](reviews/strategy-review-2026-12-22.md), [tools and logs](reviews/2026-12-22-joint-annealing/README.md)).
* 11 faces, genus 8, (V, E, F) = (50, 75, 11), one half-turn. 16 faces, genus 21, (112, 168, 16), three half-turns. All pairs adjacent, some pairs share several edges, so S1 only, not S0, S5 or S6. EXACT (`verify_all.py`, from the links and from the cells; data in [`witnesses/`](witnesses/README.md)).
* A third checker, written by a separate AI agent, accepted both. No human has reviewed them. That they are new rests on literature searches (2026-12-22) only.
* Polished copies with the same face maps are on the site. Narrowest gap 2.8e-3 (11 faces) and 2.1e-5 (16 faces) of the diameter.
* Flips that keep the symmetry reach 4 face maps with 11 faces and, with 16, 112 classes of solids that hold at least 128 face maps (corrected 2026-12-23, 3bz; [log](reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log), NUMERICAL, each solid passed one exact check). No 16-face map of this family can be made thicker than 3.8e-5 (NUMERICAL).
* Misses (NUMERICAL, never exclusions): 9 faces 2.0e10 steps, 10 faces 6.0e10, 15 faces with D3 7.6e9. 19 and 20 faces had one-minute pilots only. Not run: 15 faces from merged 16-face solids.
* For n = 1, 2 (mod 4) some pair must share an even number of edges (PROVED-1, [notes](../../proofs/parity.md)).

## 3bw. Outside news and small entries (2026-12-22, week item 5)

* **S0 is claimed impossible by a third party**: A. Pirozhkov, [arXiv:2612.22739v1](https://arxiv.org/abs/2612.22739v1) (2026-12-14). All 59 formulas refuted in 1,385,631 cases, each accepted by the verified checker cake_lpr; the proof traces were discarded and the author recomputed 3,450 cases. CLAIMED: only the abstract was read here, nothing was reproduced. S0 stays parked, our rows do not change, and the claim says nothing about S1.
* **12 faces**: edge flips on one arrangement give seven types of genus 11, P1, P2 and five that no other ledger row has (exact check, not in `verify_all.py`; [16 solids](reviews/2026-12-22-joint-annealing/families/12-faces-16-solids.txt)).
* **fransys-code** (README read 2026-12-22): the author now says, as we found in E-261209-01, that the P2-type solid lies inside the P1-type one, and credits this project. The author also reports no solution in about 660,000 arrangement types of three other symmetric families with 10 or 12 faces (CLAIMED).

## 3bx. A solid with 24 pairwise adjacent faces, and one rule for 8, 16 and 24 (2026-12-22, E-261222-04)

* **24 faces, genus 55**, (V, E, F) = (264, 396, 24), three half-turns, all 276 pairs adjacent (250 share one edge, 12 four, 6 five, 4 eight, 4 nine). S1 only, not S0, S5 or S6.
  EXACT: `--all-pairs` and the check from the cells, both in `verify_all.py`; the external checker of fransys-code and a checker written by a separate AI agent accept it too ([witness](witnesses/s1_24_genus55.json)). No human has reviewed it.
* **The rule** ([text](experiments/E-261222-04-the-rule/README.md#the-rule)): the planes are the faces of a tetrahedron, each replaced by k nearly equal planes whose crossing lines form a fan of one
  fixed class. It gives 8, 16 and 24 faces; the class for 24 was named before the solid was found. All three obey V = n(n - 2)/2 and genus 1 + n(n - 6)/8 (observed).
* That the rule works for every n = 8m is a CONJECTURE (H-261222-05). It would give infinitely many n.
* Not from this rule: 12 faces (UNSAT-SOLVER on the sampled planes), 20 faces (no hit, NUMERICAL). Neither is an exclusion.
* The solid is extremely thin and not in the viewer yet. 16-face solids made by the rule belong to the known family (3bz).

## 3by. Pairwise adjacent faces for every even n >= 8 (2026-12-23, E-261222-04)

* **One formula gives a closed polyhedron with n pairwise adjacent faces for every even n >= 8** (FD13), V = n(n - 2)/2, genus (n - 2)(n - 4)/8 ([rule](experiments/E-261222-04-the-rule/README.md#the-rule), [proof](../../proofs/even-number-of-faces.md)).
  PROVED-1: written by an AI session, [read in three rounds by a second AI system](experiments/E-261222-04-the-rule/REVIEW.md), by no human. It replaces the CONJECTURE of 3bx. S1 only, not S0, S5 or S6.
* EXACT: all 81 sizes from 2, 4, 6 with 8 to 24 faces (`rule.py battery 24`), 625 sizes in the program of the second system. `verify_all.py` runs the sizes with 8 to 14 faces and two larger ones.
* Registered with polished copies: 10 faces, genus 6, and 12 faces, genus 10 ([witnesses](witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope)). Added to the viewer on 2026-12-23. Genus 10 at twelve faces is the old target "at most ten"; before, 11 was the lowest known.
  Later the same day 14 faces, genus 15 ([witness](witnesses/README.md#s1-with-14-faces-from-the-rule-provenance-and-scope), EXACT), in the viewer. In the evening a thicker solid with 16 faces and a more compact one with 10 replaced the shown ones (same counts and genus, EXACT, [witnesses](witnesses/README.md)). The 24-face solid stays out: its narrowest gap does not grow above 2.3e-6 of the diameter (NUMERICAL).
* Literature: four web searches (2026-12-23) found no infinite family and no other solid with 10 or more than 12 faces. This is no proof of novelty.
  The author of P1 and P2 reports ([site](https://totocaedres.fransys.io/en/totocaedres), read 2026-12-23, CLAIMED) searches from 5 to 16 faces with hits at 7, 8 and 12 only; the two solids with 10 faces (4 and 5 holes) there are listed under "most holes", not as face-neighbourly.
* Odd n stays open from 9 and 13 on. [Exploratory tests](experiments/E-261222-04-the-rule/README.md#odd-numbers-of-faces-exploratory) had no hit; two short arguments there say why the rule stays even (PROVED-1).

## 3bz. E-261222-02 night 1: no solid with 15 faces, one family with 16 (2026-12-23)

* Valid night, 79.9 core-hours: 28 solids at 11 faces (the control), 5 at 16, **none at 15** (2.6e10 steps, best runs miss by one face in two pieces; NUMERICAL, never an exclusion).
* All six random hits at 16 faces lie in one family; one of the new ones has a new face map (EXACT, [file](experiments/E-261222-02-fifteen-faces-by-merging/results/solids/16_cdf9104c2943.json)). The family has 112 classes by the common edges of each pair and
  **at least 128 face maps** (NUMERICAL); "112 face maps" in older texts counted classes.
* The rate "one hit per 2.8 core-hours" at 16 faces is withdrawn; observed one per 11. [CONCLUSION](experiments/E-261222-02-fifteen-faces-by-merging/CONCLUSION.md).

## 3ca. Nine pairwise adjacent faces have no symmetry (2026-12-23, E-261223-01)

* **No S1 solid with nine faces has a symmetry other than the identity, at any genus** (FD14). A mirror is excluded by hand; the rotation by 120 degrees and the half-turn by one unsatisfiable SAT formula each, with the planes, the cells and the genus unknown. The LRAT proofs (17.2 and
  14.9 GB, deleted, hashes kept) were accepted by the verified checker `cake_lpr`. A second AI system wrote its own program with the same answers. [CONCLUSION](experiments/E-261223-01-nine-faces-one-formula/CONCLUSION.md).
* It replaces the map census of symmetric nine-face objects (3be to 3bh, 3bm), which ended at genus 4. Nine faces without symmetry stay open; this method would need more than about 1,500 core-hours for them.
* **`lrat-check` of the drat-trim repository is unsound for the last step** (it accepts an empty clause without a conflict). Only this experiment used it, before any claim. Use `cake_lpr` for LRAT proofs. The checks with `drat-trim` itself are not affected by this error.

## 3cb. Growth over two frames: no solid with 9, 13 or 15 faces, none excluded (2026-12-23, E-261223-02)

* **Eight faces, two frames of four planes, any genus, no symmetry assumed: only the two known solids** (Mizhaev's, and that of Roest and Vigh). Complete search over 211 patterns in 8 core-minutes, UNSAT-SOLVER, one program. The restriction to two frames is a real one: 1.6 % of random sets of 8 planes have them.
* 13 faces: no solid from the solids with 11 faces by doubling two planes (151 of 168 cases decided) or by two new planes like an old one (36 of 36); with fewer signs kept all cases stay open. 9 faces: none over the frames of five known solids (44 cases), none in 6,055 subsets of the planes of
  known solids. Single cases, UNSAT-SOLVER, no exclusion of 9, 13 or 15.
* Nine faces with two frames as a whole class: at least 1,100 core-hours, not proposed. The pattern "every solid has two frames" is weak: random planes have them in 22 % (11 planes) to 75 % (16) of the cases. [CONCLUSION](experiments/E-261223-02-growth-over-two-frames/CONCLUSION.md).

## 3cc. Thirteen faces with a rotation by 120 degrees: pilot (2026-12-23, E-261223-03)

* No solid. Two near-misses are EXACT: closed, embedded, genus 11, 13 faces, 75 of 78 pairs adjacent ([file](experiments/E-261223-03-thirteen-faces-threefold/results/near-misses-13.txt)). They are no evidence for a solid with 13 faces.
* New tool: the one-formula program applied around a near-miss. At 11 faces one near-miss gave 72 solids (both exact checks passed, three known face maps). At 13 faces none was found around the 151 saved states (K = 60: 141 complete without a solution, 10 open after 60 s; UNSAT-SOLVER, single cases); around the two clean near-misses also with K = 80 (2 of 2 complete); none around 5 states with a half-turn (4 complete). [README](experiments/E-261223-03-thirteen-faces-threefold/README.md).

* End of the experiment: annealing and formulas in turn, 25 min on 8 cores. No solid with 13 faces from 493 states. The control at 8 faces was 1.9 times as fast as annealing where 3 was asked, so there is no night. [CONCLUSION](experiments/E-261223-03-thirteen-faces-threefold/CONCLUSION.md).

## 3cd. Near a tetrahedron: nine faces as 3 + 2 + 2 + 2, and a pattern (2026-12-23, E-261223-04)

* No solid with nine pairwise adjacent faces has its planes in thin generic bundles of 3, 2, 2 and 2 near the faces of a tetrahedron, nor one with eight faces in bundles of 3, 2, 2 and 1 (UNSAT-SOLVER, complete searches, planning only). With 2, 2, 2 and 2 there are exactly the two known face maps with eight faces (the 12 solids EXACT).
* Pattern in the known solids (exploratory): seen near a suitable tetrahedron of their own planes with a solid inside, all solids looked at with 7, 8 and 10 faces have in every bundle as many outer as inner sheets or one outer sheet more. For nine faces this leaves four natural cases ([CONCLUSION](experiments/E-261223-04-odd-bundles/CONCLUSION.md)).

## 3ce. Growth from 11 faces (2026-12-23, E-261223-05)

* Four of the ten known face maps with 11 faces have positions with a thin plate (EXACT). Turning one plane of a plate into three nearly equal planes gives no solid with 13 faces (10 cases), turning two planes at once, with the half-turn, none with 15 (5 cases). All complete, UNSAT-SOLVER, each for its seed with the thick cells kept.
  The same steps lead from 8 to 10 faces (EXACT) and from 8 to 12 (signs only). [CONCLUSION](experiments/E-261223-05-growth-from-plates/CONCLUSION.md).

## 3cf. Nine faces between eight and ten (2026-12-23, E-261223-06)

* No solid with nine pairwise adjacent faces has its planes in thin generic bundles 2+2, 1+1, 1+1, 1+0 (outer + inner sheets) near the faces of a tetrahedron with a solid inside: complete for this class, UNSAT-SOLVER. Two corner patterns of 2+2, 2+1, 1+0, 1+0 are empty too, the one tried pattern of 3+2, 1+1, 1+0, 1+0 is open after 2 h.
  The same program found solids with 8 and 10 faces (EXACT). [CONCLUSION](experiments/E-261223-06-nine-between-eight-and-ten/CONCLUSION.md).

## 3cg. All solids with seven and eight faces (2026-12-23, E-261223-08)

* Every simple arrangement of 7 and 8 planes was tested once (11 and 2,628 types). Exactly one carries a solid with seven pairwise adjacent faces, the Szilassi polyhedron, and exactly two carry one with eight, the two known maps of genus 3; no other genus occurs. The solids are EXACT; that there are no others is UNSAT-SOLVER, with an argument for completeness that is PROVED-1 at most.
  [CONCLUSION](experiments/E-261223-08-all-solids-with-eight-faces/CONCLUSION.md).
* Observation (exploratory): all known solids with 10 to 16 faces that were looked at contain eight planes that lie as in one of these two solids ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)).
* Two more programs, the search of E-261223-10 and an independent one by the Codex reviewer, went through both lists later on the same day and kept exactly the same arrangements.

## 3ch. Nine faces as a union of five tetrahedra (2026-12-23, E-261223-09)

* Known solids are unions of few convex pieces: three for seven faces, four tetrahedra for eight ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md)). Of the 975 ways to cut five tetrahedra out of nine planes 561 give no solid with nine pairwise adjacent faces (UNSAT-SOLVER), 414 were open after 45 s, none gave a solution.
  [CONCLUSION](experiments/E-261223-09-nine-faces-from-few-pieces/CONCLUSION.md).

## 3ci. All arrangements of nine planes: no solid with nine faces (2026-12-24, E-261223-10, E-261223-11)

* **None of the 9,276,595 simple arrangements of nine planes carries a solid with nine pairwise adjacent faces, at any genus** (UNSAT-SOLVER, two programs with independent searches, 58.0 and 45.3 core-hours, all 37,200 and 4,640 controls right). Complete for S1 with nine faces if the argument is right (PROVED-1 at most). Conclusions: [first program](experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md), [second](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md).
* It covers and closes the partial searches at nine faces (3cb, 3cd, 3cf, 3ch) and makes the night of E-261223-07 needless ([killed](experiments/E-261223-07-nine-faces-equal-corners/CONCLUSION.md)).
* The part that both programs share, the list and the cells, was checked by a program that shares nothing with them: every type is in the list exactly once, all cells are right ([check](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md)).
* Not a theorem: no certificate, and no human has read the [argument](../../proofs/nine-faces.md); a second AI system refereed it ([REVIEW](experiments/E-261223-11-nine-planes-second-program/REVIEW.md)).

## 3cj. The known solids are smaller solids glued over four planes, and a search made from it (2026-12-25, checks of the strategy review)

* All 12 known types with 11 faces are a solid with 8 and one with 7 faces over four common planes; 2,255 of the 3,350 types with 12 faces (2,647 up to mirror images, corrected 2026-12-26) are two solids with 8 ([counts](reviews/2026-12-25-blocks/README.md), NUMERICAL; [a second program](reviews/strategy-review-2026-12-25-cross.md) with exact signs agrees for the registered solid with 11 faces, P1, P2 and the even rule with 12). The part with 8 faces inside 11 is the solid of Röst and Vígh.
* It is a pattern and no law: "even + 3" rests on 11 alone, and the solid with 14 faces is not built so.
* **No solid with 15 faces.** The first searches say nothing: every walk began at the same planes, and one filter lost nearly all known solids. Both are repaired; the blind control now finds 11 faces about once in two core-minutes ([final checks](reviews/2026-12-25-final-checks/README.md), NUMERICAL).
* E-261225-01, day part (2026-12-25, NUMERICAL): the blind control passed (24 walks with a solid with 11 faces, 8 needed). The solid of the even rule with 12 faces and a beam of three planes gave no solid with 15 faces at its 8 first places (153 walks each) nor at its other 112 (25 each). No exclusion; numbers and power in [amendment 1](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces).
* E-261225-01, night 1 (2026-12-26, NUMERICAL): valid control, no solid with 15 faces at the 3,952 first places of all 494 types, about 24 walks each. No exclusion; power and scope in the [conclusion](experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md).
* E-261225-01, night 2 (2026-12-26, NUMERICAL): stopped by the owner after 188 of 720 units, no solid, valid control. The form is parked at 105 core-hours. The search keeps only balanced planes, which is no property of all solids (3co).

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

## 3cm. Solids with 11 faces from random planes (2026-12-26, E-261226-02)

* The exact search can say how many pairs are missing instead of yes or no. Walks led by this number found 17 solids with 11 faces from random planes with a half-turn in 5 core-hours; every solid passes both exact checks (EXACT), the rate is NUMERICAL ([conclusion](experiments/E-261226-02-missing-pairs-as-temperature/CONCLUSION.md)).
* That is one solid in 18 core-minutes; the annealing of 2026-12-22, which also began at random planes, needed about 111. All 17 lie on 7 of the 12 known types of planes, a hint that the list is complete for solids with a half-turn.
* From glued starts (E-261226-03) it finds 11 faces five times faster, 17 solids in one core-hour. With 15 planes 171 descents from a solid with 12 faces and a beam stopped at 4 or more missing pair orbits; no solid, no exclusion, and underpowered: the node limit hid better steps (3co) ([conclusion](experiments/E-261226-03-descent-from-glued-solids/CONCLUSION.md)).

## 3cn. A recipe from 7 to 11 faces: the hub (2026-12-26)

* Found by a fresh AI session that saw only solids with 7 and 11 faces: one plane of every pair and the fixed plane pass almost through one point. A short recipe follows, five planes with a few free numbers ([page](reviews/2026-12-26-fresh-look-15/README.md)).
* Repeated with our own programs: 158 of 3,600 random plane sets carry a solid with 11 faces, all pass both exact checks (EXACT), rate NUMERICAL. Known types only. The ranges of the numbers come from known solids.
* No solid with 15 faces from one more step of this kind (reported by the session, not repeated). Next: the limit as a finite list ([I-261226-03](ideas/I-261226-03-hub.md)).
* First step the same evening ([page](reviews/2026-12-26-hub/README.md), NUMERICAL): the 12 known types are 3 x 2 x 2, three exact limits and two independent switches. Single mutations through types with a solid lead from them to 8 further sign patterns only, and these have no planes (EXACT, 3co).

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

## 3cr. The code on the axis: 253 new maps with 16 faces, none with 15 (night to 2026-12-28, ROADMAP items 21 and 22)

* **Every even number of faces from 8 on, in Lean** (3cl, FD13): `even_rule`, standard axioms only, accepted by three kernels.
* **16 faces** (EXACT, [13](experiments/E-261227-04-fifteen-from-eleven/results/solids/16-faces.json) and [240 solids](experiments/E-261227-04-fifteen-from-eleven/results/solids/16-faces-walk.json), in `verify_all.py`): 253 face maps with 21 holes, none among the 128 of the known family. The first 13 were grown from solids with 12 faces with only a half-turn required, also without any hint, the others reached from them by walks; no step leads from the known family anywhere (NUMERICAL, H-261222-02).
* **15 faces** (NUMERICAL, [E-261227-04](experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md)): none in 60 core-hours from all known solids with 11 and 12 faces, half-turn, while the same procedure finds 16 faces in 4. Ten new near misses with 17 holes and 103 of 105 pairs (EXACT); in all of them, as in that of 2026-12-27, the face on the axis lacks one pair. No statement about solids without a half-turn or without such a smaller solid inside.
* **The code on the axis** (NUMERICAL, [I-261228-01](ideas/I-261228-01-pattern-on-the-axis.md)): where the edges on the axis of the half-turn end and whether they are convex. One code for all solids known with 7 and one for all with 11 faces; given the code, solids come hundreds of times as fast (11 and 12 faces) or about fifteen times (16).
* **15 faces with a fivefold axis** (NUMERICAL): no solid on 19,425 types of planes, nearly all there are (`scan.cpp`, C5; the last pass over all types found 83 new ones). With FD15 and E-261227-01 this leaves for 15 faces a half-turn, a threefold axis alone, or no symmetry.
* **Last pair of handles** (UNSAT-SOLVER, [evening page](reviews/2026-12-27-evening/README.md)): 889 full maps with 15 faces that had stayed open are refused with a larger limit.

## 4. What may and may not be claimed

May: the CERTIFIED and EXACT rows above, with their caveats; "genus-3 exact constructions on 12 faces for
four types, one on a map combinatorially completable to a target map".

May not: "the 12-face polyhedron does not exist" (a third party claims it, 3bw); "we are close to genus 6" (18 missing adjacencies are not a
local defect); "correct Gauss degree implies realizability" (refuted by Q1); "covering is proved" (sampled);
"no type is realizable"; "no symmetric immersion" for mirrors or point reflections until I-261101-16 is reviewed (the certificates cover rotations); anything about the hemisphere wall from the nights-4/5 drift (E-261101-07); any statement from a timeout; any UNSAT beyond its exact formula; that census completeness has an independent human review (the coverage argument is PROVED-1); an unconditional, CERTIFIED or human-reviewed (9, 3) non-existence theorem (single encoder, coverage and soundness PROVED-1, proofs not archived; section 3d), or an unconditional/human-reviewed (8, 2) non-existence theorem (section 3d).

May not (scope, owner's question 2026-11-08): that the (8, 2) or (9, 3) negative covers non-cubic objects. S5 is cubic; at
(8, 2) and (9, 3) the edge count has slack (E <= 30 for 28 pairs, E <= 39 for 36), so counting does not exclude objects with
every pair adjacent and some vertices of degree >= 4 (e.g. (9, 3) with V = 23, E = 36, three 4-valent vertices); no
formula covers them. At (12, 6) there is no slack (E = 66 pairs), so S0 is unaffected. The (8, 2) / (9, 3) note must say "cubic",
or "vertices of degree <= 4" by the perturbation lemma at k = 4 (section 3bi, PROVED-1); degree 5-6 stay uncovered.

## 5. Results worth sharing (ranked, with prerequisites)

1. **No symmetric polyhedral immersion** (FD6; stronger than Moki & Julio's embedding statement, for rotations by
   certificate and for improper isometries by the lemma I-261101-16). Needs: second encoder, written soundness
   proofs, the lemma reviewed, archived certificates, overlap check with Moki & Julio, human review.
2. **Type-0 genus-3 dossier** (section 2 row 1): exact witness + explicit 3-handle completion. Needs: independent
   second verifier, canonical map form, novelty search in genus-3 map catalogues.
3. **Diagnostic note**: known numerical near-misses are topologically far from solutions (FD11) + the exact
   normal-only filter (FD7). Ready to write.
4. **Gauss explanation of the genus-3 -> 4 plateau** (DR3) - needs an exact theorem with hypotheses.
5. Tools and data (verifiers, 59-type data, 247-realization archive) - a release, not a paper.

## 6. Progress or barrier?

Progress is real on understanding and impossibility (FD1-FD11, one certified theorem and one DRAT-checked one awaiting its write-up, a correct diagnosis of
why heuristics plateau). On construction the project has hit a robust barrier at genus 3; more heuristic
search has low expected value. What moves the question now is (a) exact decisions with certificates
(DR8-DR9), (b) turning UNSATs into lemmas (DR10-DR11), (c) a cheap constructive side line on S1 (DR12). Progress
is measured by new exact constraints, certificates or witnesses - not by core-hours or runs.
Primary sources read 2026-11-01 (`literature/primary-reads-2026-11-01.md`): Bokowski-H. 2025 found no embedding of
the 59 duals numerically and their OM-level "empty set" result is the vertex version; Roest-Vigh 2026 call the 12-face
case open. Both known 8-face face-neighbourly polyhedra have exactly 4 convex vertices (I-261101-20).

Literature check for S5 (ROADMAP item 2, web search only, 2026-11-08; no compute): arXiv, journal and web searches for (8, 2), (9, 3), (10, 4) found no published or claimed polyhedron and no non-existence result; the only face-neighbourly objects in print remain the tetrahedron, Szilassi and the two (8, 3) objects (Mizhaev, Roest-Vigh). CLAIMED, scope: absence in the sources searched (`literature/review-2026-11-03.md`, `literature/README.md`); MathOverflow not reached by the search tool; the four originals (Altshuler-Brehm 1986 and 1992, ABS 1994, Bokowski-Schewe 2002) were attempted on 2026-11-08 (`literature/primary-reads-2026-11-08.md`): no full text obtainable, none decides or constrains (8, 2), (9, 3), (10, 4); the 1986 genus-2 theorem is a vertex statement for maps without multiple edges.

Literature, 2026-12-02 (lead review 2026-12-02, PDF read; `literature/README.md` `mizhaev2026b`): Mizhaev, arXiv:2611.28066, Theorem 1 classifies closed orientable embedded cubic face-neighbourly surfaces with F in {8, 9} and g <= 3 (simple planar faces, several edges per pair allowed, up to reversal): only V2 and Roest-Vigh's type; Table 1 counts 2, 42 122, 203 for (8, 2), (8, 3), (9, 3) equal ours (sections 3c, 3d, 3bo). CLAIMED, DRAT-checked certificates in his archive, not run here. It supersedes the 2026-11-08 "no non-existence result" for (8, 2) and (9, 3) and pre-empts the side-track note. Genus 4 is outside it; an extended web search found no eight-face face-neighbourly polyhedron of genus 4 (CLAIMED absence in the sources searched).

For the focus target the picture differs (2026-11-03): the combinatorics is small (section 3c) and the exact route is
affordable map by map, so progress is measured by maps decided (UNSAT-VERIFIED, realized, or certified non-realizable), not
by search hours; the heuristic engines are explore runs behind pilots (`ROADMAP.md`, S5 queue).

## 7. Compute ledger

From now on every run records its core-hours in its manifest (`PROTOCOL.md` §5), so this table is exact.

| Period | Core-hours (approx.) | Information gained |
|---|---|---|
| Nights 1-2 (sym, symimm, pdefect, immersion) | not recorded (immersion alone 8 x 2.2 h) | FD5 (certified), FD6 (DRAT-checked); closure-first refuted |
| Night 3 (glad) | not recorded | genus 3 for types 39, 53; class diagnosis of failed levels |
| Nights 4-5 (arch, gate, n5) | ~200 (n5 147.5 measured; arch ~50) | 203 more genus-2/3 realizations; plateau confirmed; 12,202 low-power UNSATs; pinned margin |
| Night 7 (E-261102-03, E-261102-04) | 53.7 measured (35.9 + 17.8; 8.9 of them spent on units that a stop cut short and the restart recomputed) | both scored engines fail R4 (full genus-3 map from random planes, 2 h per seed); genus-ladder wins R5; chirotope-first reaches k = 10 |
| Strategy review 2026-11-03 (flip-walk sampler, single core) | ~0.4 (runs of <= 4 min) | candidate-map counts and symmetric sub-lists of section 3c |
