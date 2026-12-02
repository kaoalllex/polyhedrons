# E-261123-02: P3 with guarded face-label symmetry breaking, refutation rungs (8, 30) and (9, 39)

Pre-registration (`PROTOCOL.md` §2). Week item 2 of the lead review 2026-11-23 (final §2, owner-approved).

* **ROADMAP row / scores**: T 1 D 2 F 2 G 2 R 2 (T + D = 3). Parked rule of E-261116-07 ("a new run must change the
  search"): the search is changed by static face-label symmetry breaking (I-261123-01); the base formula is unchanged.
* **Question**: does guarded label breaking let the census-free formula P3 refute the known negatives (8, 30) and
  (9, 39) on every one of 16 cubes within 225 / 450 s, where E-261116-07 left all 32 UNKNOWN (STATUS 3aw)?
* **Hypotheses moved**: `tests: []` (the rungs are decided negatives, STATUS 3d, 3i); it tries I-261123-01.
* **H1**: with the breaking all 32 cube formulas are INFEASIBLE in their caps. **H0**: at least one stays UNKNOWN.
* **Why**: P3 fixes plane orientations but no labels, so each solution has F! labelled copies. Session count (EXACT,
  `results/controls/combinatorial.json` recomputes it): with the multiplicity word M alone every map keeps exactly
  |Aut(M)| surviving labellings, 192 and 1440 on the two admissible (8, 2) classes (factor 28-210 of 8!), 96-10080 for
  the (9, 39) multiplicity types; appending the vertex word V leaves 8 and 48 on the (8, 2) classes.
* **Deviation from the review text (owner, 2026-11-23, this session)**: the key is the M word followed by the V word
  (the review compared the M word only); same guard, proof, rungs, caps and kill rule.
* **Method**: `p3lb.py` imports E-261116-07 `p3.py` unchanged (last change 55f26432; its stage-A controls and
  `test_p3.py` stand and are reused, its SHA-256 is in every manifest) and adds, on top of `Formula`:
  m_jk in [0, (F-2)/2] with 2 m_jk = sum of the end bits on line L_jk; v_t = end bit of P_t (every ALLOWED pattern has
  0 or 3 ends, unit test); size_a = sum_b m_ab non-increasing in a; for each a, a guard g_a <-> size_a = size_{a+1}
  and g_a -> key <=lex key with labels a, a+1 swapped, where key = (m_ab, a < b, row-major; v_abc, sorted triples,
  lexicographic). Lex chain: exact "prefix equal" literals, positions with the same variable dropped. Gauge, mirror
  fix chi(0,3,6,INF) = + and the 16 cubes as in E-261116-07. Target S1 at (8, 30) and (9, 39) (all pairs, uniform,
  cubic, one disk face per plane); one worker, seed 0; counters SPEC §4: CP-SAT status, UNSAT-SOLVER, `EMBEDDED`.
* **Soundness and coverage (PROVED-1, AI session)**: let P be a real object in P3's domain and assume the base formula
  (no gauge, no cube) admits P under every labelling (its blocks are uniform in the labels up to sorted-tuple parity,
  handled by `pos`, and the octant order of a sorted triple, covered by ALLOWED's invariance under the 48 cube
  symmetries, unit test). In P's assignment m equals the map's multiplicity matrix (each edge on L_jk has two ends)
  and v its vertex set, and both are unchanged by reorientation and reflection. Among the size-sorted labellings
  (finite, nonempty) take pi with the minimum key; for every a with equal sizes the swapped labelling is size-sorted,
  so key(pi) <= key(pi o (a a+1)): every guard holds. Then reorient into the gauge and reflect for the mirror fix
  (labels unchanged); the four cube signs pick one cube. So the union of the 16 breaking formulas admits a copy of P,
  and all 16 INFEASIBLE exclude P at formula scope. The unguarded rule is unsound (check B, regression below).
* **Unit tests** (`test_p3lb.py`, 6, pass before this commit): lex chain vs Python list order (300 random pairs, guard
  on and off); check B on stage-A record 51 (`3a9473fb...`): 96 size-sorted labellings, M only 4 survive guarded and 0
  unguarded, M + V 4; encoding = predicate on its 96 + 50 random labellings; canonical labelling survives, relabel
  round trip; ALLOWED invariant under the 48 cube symmetries; end bits 0 or 3.
* **Stage A** (`run.sh stage_a`, session, eight processes; all must pass):
  * combinatorial: check B reproduced; CP encoding = independent predicate on every survivor, 200 random and 200
    size-sorted labellings of record 51, both known (8, 36) maps and both admissible (8, 2) classes; every map keeps a
    survivor;
  * pinned positives: Roest-Vigh and Mizhaev in their canonical labelling, gauged, chi and cube pinned, breaking on:
    OPTIMAL, m and v equal the relabelled map's, `EMBEDDED` (24, 36, 8, -4); the two E-261123-01 truncated solids
    (nine faces, E = 39, all_pairs off, both uniform) likewise, (26, 39, 9, -4);
  * pinned negatives (breaking binds on real chirotopes): each (8, 36) solid in a size-sorted labelling failing a
    guarded comparison, each truncated solid in a labelling that is not size-sorted: INFEASIBLE, and OPTIMAL and
    `EMBEDDED` with the same pins and the breaking off (so the breaking is the cause);
  * L1: (7, 21) unpinned with gauge and breaking, cap 1200 s: OPTIMAL, GP-valid, `decode`d to K7 (all M = 1, so the
    breaking only adds its m, v links there; E-261116-07 took 8 s).
* **Pilot**: `PILOT=1 RUNG=8_30` and `RUNG=9_39 run.sh 0` (cubes 0 and 8 of each rung at 60 s, two processes).
  **Gate**: build <= 5 s (measured 0.3 / 0.9 s; breaking adds 1519 / 2300 constraints), the cap or a decision binds.
* **Predictions**: (P1) stage A passes (~85 %). (P2) all 16 (8, 30) cubes INFEASIBLE in 225 s (~30 %). (P3) given P2,
  all 16 (9, 39) cubes INFEASIBLE in 450 s (~35 %). (P4) at least one (8, 30) cube INFEASIBLE (~55 %): the cause record
  separates "no effect" from "partial power". Decision: P2 and P3 together are the gate.
* **Grid**: one cap per rung, as the row; times reported per cube; no cap, seed or worker grid.
* **Budget**: stage A <= 0.2 core-h, pilot <= 0.07; rungs <= 3.0 core-h (row): B1 (8, 30) 16 x 225 s = 1.0, B2 (9, 39)
  16 x 450 s = 2.0, builds inside the cap, 8 shards (two units each; about 8 and 15 min wall). Laptop on AC under
  caffeinate; each rung is a lab job <= 50 min, run by the session after the owner's one-line permission (8 cores).
* **Power statement**: decides only whether this configuration refutes these two negatives in these caps. It cannot
  detect refutation at longer caps or other seeds, discovery power (refutation and discovery differ, cross-review C),
  or transfer to (9, 45). A decided cube's time is NUMERICAL (one host, one seed).
* **Proofs**: none; every INFEASIBLE is UNSAT-SOLVER (decided negatives, no new negative claim). **Counter
  calibration**: no float diagnostic in the verdict. **Scenario move**: none (A/B/C unchanged).
* **Outcomes and their meaning**:
  * INFEASIBLE: UNSAT-SOLVER for that cube's formula (P3 scope, finite-vertex coverage lemma open, plus breaking).
  * UNKNOWN: budget stop, no information. Any UNKNOWN in B1 parks this configuration and B2 is not run (it cannot
    change the decision; saves 2.0 core-h); any UNKNOWN in B2 parks it.
  * OPTIMAL at a negative rung: stop that rung; gp_ok, `decode`, key check by the predicate, the decoded map's plain
    sub-map formula (E-261123-01 path) and the bridge; a bug -> one repair (amendment) and a rerun of the rung; a
    realized object contradicts STATUS 3d / 3i -> `candidate-check`, escalate.
  * Stage A failure: encoding bug; repair once; a second failure parks the experiment with the cause.
* **Follow-up tree**: B1 all INFEASIBLE -> B2. B2 all INFEASIBLE -> gate passed; the (8, 36) unaided recovery
  (canonical dart codes, a whole-map-class blocker with its own controls) is priced in an amendment and runs only
  on the owner's budget line; a (9, 45) price after it. Any UNKNOWN -> parked; cause recorded with the decided
  count and times per rung; to the lead.
* **Stop rule**: a failed control twice; the per-unit caps; 3.0 core-h on the rungs; B2 only after a clean B1.
* **What changes in `STATUS.md` / `ROADMAP.md`**: a new STATUS section with the per-rung counts and the gate; the
  ROADMAP row done or parked with the cause; I-261123-01 tried; the tree's next step in the week plan.

## Amendments

### 2026-11-23, amendment 1: stage A failed on L1 with the M + V key; one repair, the key is the M word (owner)

* Stage A, first run (`results/controls_mv_key_failed/`, 1266 s wall on eight processes, at most 0.35 core-h): every
  check passed except L1. Check B reproduced (96, 4, 0); encoding = predicate on 2020 labellings; survivors
  (M + V key) record 51 4, Roest-Vigh 32, Mizhaev 32, (8, 2) classes 8 and 48; all 12 pinned units as expected (four
  canonical OPTIMAL with m, v matching and `EMBEDDED`, four failing labellings INFEASIBLE, their four pairs without
  breaking OPTIMAL). L1 (7, 21) unpinned: UNKNOWN at its 1200 s cap.
* Cause (session diagnostics, one seed, not ledger evidence): not an encoding bug. Szilassi's planes pinned in their
  canonical labelling with the M + V key are OPTIMAL in 0.1 s with m and v matching; a failing labelling is INFEASIBLE,
  OPTIMAL without breaking. Unpinned (7, 21): the M-only key OPTIMAL in 14 s, the M + V key UNKNOWN at 60 s. The K7
  map keeps 5040 of 5040 labellings under M and 84 under M + V: the vertex word removes the solver's easy models.
  The PLAN's line "all M = 1, so the breaking only adds its m, v links there" was wrong for the M + V key.
* Repair (the one the PLAN allows; owner's choice, 2026-11-23): `VERTEX_WORD = False`, so the key is the review's M
  word (same guard, proof, rungs, caps, kill rule). Stage A reruns in full into `results/controls/`; the M + V counts
  stay in `combinatorial.json` as `survivors_m_v`. A second stage-A failure parks the experiment.
* Power with the M key (EXACT, the counts above): every map keeps exactly |Aut(M)| labellings, 192 and 1440 on the
  admissible (8, 2) classes. Revised prediction P2 (all 16 (8, 30) cubes INFEASIBLE): ~20 %; P3 and P4 unchanged.

### 2026-11-23: stage A passed with the M key, pilot recorded; no change

* Stage A (`results/controls/`, 73 s wall on eight processes): all PASS. Check B (96, 4, 0); encoding = predicate on
  3692 labellings; survivors (M key) record 51 4, Roest-Vigh 128, Mizhaev 32, (8, 2) classes 192 and 1440; all 12
  pinned units as expected; L1 (7, 21) OPTIMAL in 14.0 s, GP-valid, `decode`d to K7.
* Pilot (`results/pilot/<rung>/0/`, cubes 0 and 8 of each rung at 60 s, 0.07 core-h): all four UNKNOWN at the cap, build
  0.3-1.1 s. Gate passed (the cap binds); B1 runs as registered.

### Erratum (2026-12-02, lead review 2026-12-02 cross-review check K2; no run, no rule change)

* "Every map keeps exactly |Aut(M)| labellings" (Why, amendment on the M key) is wrong in general: the M key keeps
  the |Aut(M)| labellings of each locally minimal word, so a map with several such words keeps a multiple. Roest-Vigh's
  map: one word, 128 = |Aut(M)|; Mizhaev's: two words, 32 = 2 x 16. The recorded counts (192, 1440, 128, 32) stand as
  counted; soundness and coverage of the breaking are unaffected.
