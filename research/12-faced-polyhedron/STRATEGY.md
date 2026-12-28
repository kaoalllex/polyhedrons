# Strategy

Set by the owner on 2026-11-03; changed only by the owner, with a dated entry in the log at the end. `ROADMAP.md`
orders the work under this strategy; `STATUS.md` owns the numbers; `SPEC.md` owns the definitions.

## 1. Targets

* **Focus (owner, 2026-11-12): one constructive target at a time, each at least as significant as the 2026
  eight-face objects (owner's filter).**
  * **Current (owner, 2026-12-22, text of 2026-12-28): the spectrum problem, S1 at any number of faces n, genus free.** For
    which n does a closed polyhedron with n pairwise adjacent faces exist? Known: 4, 7, 11 and every even n >= 8
    (`/proofs`, PROVED-1). None for 5 and 6 (PROVED-1) and for 9 (complete search with two programs, UNSAT-SOLVER, no
    theorem). Open: every odd n >= 13. Success is a first solid at a new n (candidate-check,
    `verify_candidate.py FILE --all-pairs` PASS, `verify_s1_cells.py` OK, registered in `verify_all.py`), a rule for
    infinitely many odd n, or a proof that excludes an odd n or a residue class.
    Order: odd n wait for a reason on paper (why X cannot touch the second pair on both sides); no growth for 15 or 13
    faces before that. Basis: [review](reviews/strategy-review-2026-12-28.md). Random misses are never exclusions.
  * **Second target (owner, 2026-12-28): the least number of holes of a solid with 12 pairwise adjacent faces.** 8 is
    known, 7 is open. Success: a solid with 7 holes (checks as above), or a proof that there is none.
  * **The note on the even rule is written now** (owner, 2026-12-28); the owner decides later where it goes.
  * **S1 at twelve faces and genus at most ten: ended (owner, 2026-12-22).** One pass over all 236 inward orientation
    orbits of P1 and P2: 231 UNSAT-SOLVER, five UNKNOWN (STATUS-archive 3bs–3bu), planning only. Reserve A, offset changes and
    the tested (8,4) slices stay parked.

  * **Nine faces (S1, genus free): closed at solver level since 2026-12-24.** No solid in the complete list of
    arrangements (STATUS 3ci, UNSAT-SOLVER); with a symmetry excluded (FD14). The routes of November stay parked (owner,
    2026-11-23, O5; STATUS-archive 3bo, 3bp).
  * **S5 at (11, 5): closed for the laptop** (E-261118-03): all 20 Aut+ = 2 maps UNSAT-SOLVER under their half-turn
    (planning only); the improper slice has no uniform formula (lead review 2026-11-19, PROVED-1 sketch); the asymmetric
    sweep is priced out (>= 41 nights, E-261116-01). Success would be only `verify_candidate.py FILE --target S5` PASS.
  * **S5 at (10, 4): all 1117 admissible maps UNSAT-SOLVER** (E-261109-06, E-261110-06; no candidate). The owner may
    rely on it in planning; it is no negative result. A checked replay only for a named claim (I-261116-02, parked).
  * **S6: parked after (10, 3)**: all twenty normalised formulas UNSAT-SOLVER (E-261116-02, -05), polar transfer
    without an embedded chart (E-261116-04); (10, 2) objects exist. A checked replay is priced for the paper item
    D3 (I-261116-05, E-261116-08, owner 2026-11-16b); no further (10, 3) or (11, 4) solving.
  * **S0 price probe withdrawn** (E-261116-03; the (11, 5) gate failed). Per-map sweeps at 12 or more elements are
    not planned on the laptop.
  * S1 and S6 objects are never reported as S0 or S5. Symmetric realizations are allowed (FD5 covers the
    59 single-adjacency (12, 6) maps only).
* **Side track: the (8, 2) / (9, 3) negative result**, with (10, 4) at solver level as the possible third rung.
  Consolidated at low compute (multiplicity >= 3 control, second census, second encoder on six maps: all passed,
  2026-11-09). **The note on it is deferred** (owner, 2026-11-09): no session
  time on it unless a genuinely worthwhile result is found; if written, it says plainly that no independent (human)
  review took place (owner, 2026-11-08). **Pre-empted (2026-12-02):** Mizhaev's Theorem 1 (arXiv:2611.28066;
  DRAT-checked certificates in his archive, CLAIMED) classifies the cubic (8, 2), (8, 3) and (9, 3) cases; our counts
  (2, 42 122, 203) and the two survivors agree. A write-up of the side track would be an independent replication,
  cited as such.
  **A paper plan is kept** (owner, 2026-11-16): `paper/OUTLINE.md` lists the candidate contents, their evidence
  levels and what is missing; conclusions keep it current; apart from the note on the even rule, writing it stays deferred.
* **Compute: the owner's laptop only** (owner, 2026-11-10): at most 8 cores by day, 6 or 8 at night, 7 while another
  session computes (owner, 2026-12-22 and 2026-12-24); 8-10 shards per splittable run, nights under `caffeinate`; no
  rented compute, no GitHub Actions.
* **Defining problem: S0 (Szilassi-12, (12, 6)), parked 2026-11-03, not abandoned.** Every S0 result stays as it is
  (FD rows, certificates, witnesses, the engine-score table, the 59-type data, all experiment folders). Work on S0
  resumes when the owner says so or when a focus result transfers (a method that passes R4, a structural fact
  about face-neighbourly maps). The S0 snapshot at parking time is `STATUS.md` as of 2026-11-03.

## 2. Stance: risky, jump-first

* **Compute is scarce** (one laptop, at most 8 cores); ideas are cheap. Prefer methods that
  can succeed in one night over methods that need a campaign.
* **Jump, do not climb.** Evidence suggests a ravine between genus 3 and 4 for handle ladders at nearly fixed planes
  (H-261101-10; the Gauss gate on 21 of 21 type-0 arms; night 7: no engine passes R4). Methods that reach the target
  genus directly get priority: symmetric ansatzes with few parameters (legal for S5), arrangement first (E-261101-16),
  embedded first, planar later (I-261103-01), chirotope-first on small instances.
* **Score the sampler first.** An arrangement family is scored on a rung with known answers (8 planes) before it is
  used on a target, and its report includes the wedge covariate.
* **Prefer enumeration to sampling** when a certified list of cells and its decisions fit the budget. The list
  carries distinct exact rational representatives and an independently justified count.
* **State the power of a sample.** A sampling result names its unit, a hit rate p measured on a rung with a known
  answer in the same family, and the detection probability 1 - (1 - p)^N; without them it is not "low yield".
* **Two controls for a solver result, reported separately**: planted recovery and discovery power. A missing or
  failed correctness control blocks conclusions about the target; an unresolved time-capped solve is
  "solver-limited"; passing recovery alone does not establish discovery power.
* **Score a finite family one rung below.** Before a target run the enumerator runs where an object is known and
  must find it unaided.
* **A pilot can stop a night.** If every pilot unit ends by the cap, the night needs a changed set-up or the
  owner's word.
* **Risky ideas are welcome and killed fast.** Every new engine gets a one-session pilot on the benchmark ladder
  (R1 Szilassi, then a rung with a known answer at the target's size) with a stated kill criterion; a pass earns a
  night, a fail parks the idea with its failure mode written down.
* **Exploration share: one run in two**, not one in four (PROTOCOL 8a), while the focus target has no result.
* **Follow-up rule.** A follow-up of a finished experiment enters the queue only if its outcome changes a decision
  in the scenario table or the focus plan; "the engine was cut by a cap" alone is not enough.
* **The exact side continues at low cost** where it is cheap and reusable for both targets (certificates,
  rank-3 relaxations, the final-polynomial pipeline), never at the cost of a focus night.

## 3. Process

* Hard rules are unchanged (`CLAUDE.md`, `PROTOCOL.md`): pre-registration, exact verification, scoped claims,
  labels, no fabricated results.
* **Weekly lead review** (owner, 2026-11-07): the lead (strongest model) reviews the week's work about once a
  week and writes the week plan; lab sessions execute it with light documentation (`PROTOCOL.md` §8b). The review
  is skipped while no new work exists, and is called early after any result that moves a scenario by 0.1 or more:
  `.claude/skills/strategy-review` in a separate session with the strongest model at high effort; it writes
  `reviews/strategy-review-YYYY-MM-DD.md` and a proposed `ROADMAP.md` order, and changes nothing else without the
  owner's approval. Since 2026-11-22 (owner) the review is a three-step cycle: draft with the owner's corrections, Codex
  cross-review, final version approved by the owner (`PROTOCOL.md` §8b).

## Log

* 2026-11-03: created. Focus S5 (9, 3), stretch (10, 4); S0 parked; risky, jump-first stance; exploration one in
  two; follow-up rule; regular strategy reviews. First review under this strategy:
  `reviews/REVIEW_PROMPT_2026-11-03.md`.
* 2026-11-07: owner's process change: weekly lead review with a week plan; lab sessions light and cheap; review
  cadence by elapsed work, not calendar (`PROTOCOL.md` §8b).
* 2026-11-08 (owner's request, lead review M2): §1 no longer names the free C3 ansatz as the natural first ansatz;
  all 8 uniform free-C3 formulas are UNSAT. Targets and stance unchanged.
* 2026-11-08 (owner's decision on lead review 2026-11-08d): focus moves to S5 at (10, 4), gated by a speed-up
  benchmark; the (8, 2) / (9, 3) negative result becomes a side track towards a note marked as not independently
  reviewed; GitHub Actions approved for a trial. Stance and S0 parking unchanged.
* 2026-11-09 (owner's decisions on lead review 2026-11-09): the gate is decided (kissat, P(4) = 475 core-h, route =
  stratified first-witness sweep, stratum C first); the note is deferred unless a worthwhile result is found; the lab
  checks GitHub's Actions terms before any job. Targets, stance and S0 parking unchanged.
* 2026-11-10 (owner's decisions on the handoff of the 2026-11-10 strategy session,
  `reviews/strategy-review-2026-11-10.md`): compute is laptop-only, no rented compute, no Actions; the (10, 4) route
  is demoted to the rule of E-261110-06; three constructive targets (S6 at (10, 3); S1 with the genus free at 9, 10
  and 12 faces) adopted for one week of tests; the wedge ansatz is an explore item gated by E-261110-03. The side
  track and S0 parking are unchanged.
* 2026-11-12 (owner's decisions #2, #7, #14 and approval #29 in the dialogue of 2026-11-10,
  `reviews/dialogue-2026-11-10-strategy.md`; filed at the owner's request): significance filter; first target nine
  mutually adjacent faces by ninth-plane cells; (10, 3) second; three standing rules added; S0 parking and the
  side track unchanged.
* 2026-11-13 (owner's decisions on lead review `reviews/strategy-review-2026-11-13.md`): S6 at (10, 3) becomes the
  first target, symmetric realizations first; nine faces second, Stage B gated by a census one rung below; two
  standing rules added (rung-below scoring, pilot gate). No proofs in the symmetric runs. S0 parking, the side
  track and the stance are unchanged.
* 2026-11-14 (owner's decisions on lead review `reviews/strategy-review-2026-11-14.md`): the route to S6 at (10, 3)
  is the normalised asymmetric formulas; S5 at (10, 4) returns as the second target (strata A + B, one night);
  nine faces third, Stage B parked. Stance, S0 parking and the side track are unchanged.
* 2026-11-16 (owner's decisions on lead review `reviews/strategy-review-2026-11-16.md`): S5 at (11, 5) first
  (census and cost probe); S6 at (10, 3) one cube pilot, then parked if undecided; (10, 4) recorded as all
  admissible maps UNSAT-SOLVER, the proof replay parked for a future note; a one-run S0 price probe allowed under
  the (11, 5) price condition. Stance and the side track unchanged; credences not applied.
* 2026-11-16 (owner's request): a living paper plan, `paper/OUTLINE.md`, updated by `experiment-conclude`; the
  paper itself stays deferred.
* 2026-11-16b (owner's decisions on lead review `reviews/strategy-review-2026-11-16b.md`): nine faces (S1, genus free)
  first by map-free methods (census-free formula, scored plane families; E-261110-03/04 reopened); (11, 5) symmetric
  slice only; S6 parked after (10, 3); the S0 price probe withdrawn; consolidation approved: S6 (10, 3) replay pricing
  for the paper item D3 and one lemma session (uniformity, perturbation); the note stays deferred. Stance and the
  side track unchanged; credences not applied.
* 2026-11-17 (owner's approval of the dialogue synthesis `reviews/dialogue-2026-11-16-strategy.md`): nine faces
  stay first; front checks N1 (Cayley census) and N2 (moved chart); P3 v2 the main investment; P4 probe; one C3
  night; (11, 5) only through N2 (E-261116-06 withdrawn: free-action domain empty); the D2 family gate closed.
  Targets, stance, S0 parking and the side track unchanged; credences not applied.
* 2026-11-18 (owner's approval of lead review `reviews/strategy-review-2026-11-18.md`): nine faces stay first, by
  complete formulas on symmetric quotients (P3-sym, D2 / S4 rung first), P6 the fallback, no nine-plane sampling night
  without a rung-below rate; (11, 5) one plane-only price probe; nine-face credence 0.55 -> 0.45. The owner's ideas
  (ETH preprints, Degen's identity) dropped. Stance, S0 parking and the side track unchanged.
* 2026-11-18 (owner, later the same day): the (9, 3) one-face deletion sieve (E-261118-04, I-261118-04) becomes week
  item 1; knot theory dropped except its capping role. Targets and stance unchanged.
* 2026-11-19 (owner's approval of lead review `reviews/strategy-review-2026-11-19.md`): nine faces stay first, on the
  two uniform symmetric families C3 3+3+3 and C2 4 x 2 + 1: the P3-sym power ladder on known answers (E-261119-01) first,
  a symmetric nine-face census with per-map formulas (E-261119-02) the main investment, P6 the fallback; Cs dropped
  (outside every uniform formula); (11, 5) closed for the laptop; I-261118-04 parked. Credences unchanged. Stance, S0
  parking and the side track unchanged.
* 2026-11-19 (owner's approval of `reviews/strategy-review-2026-11-19-reconcile.md`, the Codex second opinion): no
  automatic C3 night from E-261119-01 (a new one needs a changed nine-plane discovery test); map blocking by paired
  runs; census gates per family, P6 only if neither family advances. Order, credences and stance unchanged.
* 2026-11-22 (owner): the weekly review becomes a three-step cycle (Claude draft with the owner's corrections, Codex
  cross-review, Claude final version approved by the owner); lab jobs of at most 50 min wall are launched by the lab after a
  one-line permission (`PROTOCOL.md` §8b). Targets, stance and credences unchanged.
* 2026-11-22 (owner's approval of `reviews/strategy-review-2026-11-22-final.md`, cycle step 3 with two blind portfolio
  reviews): nine faces stay first; the symmetric route ends at genus 4; P6 is the main line; nine-face credence
  0.45 -> 0.35; the C2 (9, 5) remainder stays postponed, parity stays with the paper. Stance, S0 parking and the side
  track unchanged.
* 2026-11-23 (owner's approval of `reviews/strategy-review-2026-11-23-final.md`, cycle step 3): nine faces stay first
  behind two gates (the full (8, 3) rung; P3 with guarded label breaking on the known negatives); P6 ends at the
  equivelar slice; nine-face credence 0.35 -> 0.28. Stance, S0 parking and the side track unchanged.
* 2026-11-23 (owner, decision O5, after E-261123-02): both nine-face gates closed (only the two known (8, 3) maps SAT;
  no (8, 30) cube decided by P3 with guarded label breaking), so nine faces is parked and the project consolidates;
  the C2 (9, 5) remainder stays deferred. The next lead review sets the consolidation plan and the next target.
* 2026-12-02 (owner's approval of `reviews/strategy-review-2026-12-02-final.md`; Codex drafted, Claude cross-reviewed):
  consolidation (Theorem 1 recorded, the side-track note pre-empted, two counting errata); next target S1 at (8, 4) by
  the C4 and free Klein-four slices and the known arrangements, one session, then a pause if negative; credences
  (8, 4) 0.35 (new), (8, 2) and (9, 3) 0.01 / 0.99. Stance and S0 parking unchanged.

* 2026-12-09 (owner approved `reviews/strategy-review-2026-12-09-final.md`): one bounded genus-reduction experiment on the P1/P2 arrangements. The published unequal face sizes retire the equivelarity premise. Retire the relaxed twelve-face 0.40 forecast on registration. Leave (12,10) unquantified.

* 2026-12-12 (owner approved the [cross-review](reviews/strategy-review-2026-12-10-codex.md),
  [final decision](reviews/strategy-review-2026-12-10-final.md)): retain S1 at F=12, g≤10. Park pure patches.
  Fund one ordered orientation pilot after control recovery, with separate job permission. Retire the
  registered relaxed twelve-face forecast. Keep the current probability unquantified and S0 parked.
* 2026-12-12 (second [owner decision](reviews/strategy-review-2026-12-12-final.md), after E-261212-01).
  Park the invariant cases for planning. Open reserve B for one paired comparison of four selected
  non-invariant cases with and without reusable cuts. Retain all targets, checks and scenario weights.
* 2026-12-12 (third [owner decision](reviews/strategy-review-2026-12-12b-final.md), after E-261212-02).
  Park the four paired cases and the cut library. Approve one capped baseline pass over the remaining
  orientation orbits, with a separate laptop job permission. No target, verification or forecast changes.
* 2026-12-22 ([owner's decisions](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22) on the draft lead review). The target becomes the
  spectrum problem, after solids with 11 and 16 pairwise adjacent faces were found. The sweep at twelve faces ends. Both
  solids go public in the repository and the viewer. Three nights: two on 15, 16, 19 and 20 faces, one on 9 to 11. The note
  is postponed. The Codex cross-review was not run. The credences proposed in the draft are not adopted yet.
* 2026-12-25 (owner's approval of [the final review](reviews/strategy-review-2026-12-25-final.md), cycle step 3; draft,
  cross-review and final version by Claude): target unchanged, known n brought up to date, 15 before 13 by gluing with a
  repaired search, two nights, then a pilot in Lean. Success now asks for odd n, and the core limits are written down.
  Stance and S0 parking unchanged.

* 2026-12-28 ([owner's decisions](reviews/strategy-review-2026-12-28.md#owners-decisions-2026-12-28) on the lead review): target
  unchanged, odd n wait for a reason on paper, 15 and 13 faces parked for growth. Second target: the least number of holes with
  12 faces, one session and one night. The note on the even rule is written now. A check of three named claims replaces the
  cross-review. The ledger is split into a short current part and archives. New credences. S0 parking unchanged.
