# E-261123-01: the full cubic (8, 3) census and plain pass

Pre-registration (2026-11-23), at most 80 lines; amendments at the end.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4); week item 1 (lead review 2026-11-23), rung, J 0.
* **Question**: is the plain sub-map formula of any admissible cubic (8, 3) map other than Roest-Vigh's and Mizhaev's
  SAT, and is it realized? Step 0 first registers two realized nine-face controls at 10 elements (I-261123-02).
* **Hypotheses moved**: none (`tests: []`; H-261101-07 is re-worded by week item 4). Ideas: I-261123-02 (step 0),
  I-261123-03 (the per-stratum table). **H1**: only the two known maps SAT. **H0**: another admissible map SAT.
* **Why**: stage A of E-261117-04 covered 796 maps (51 equivelar, 745 free-C2); a realized non-equivelar (8, 3) map
  would be the only rung-below reason for a non-equivelar (9, 4) stratum (I-261123-03); none -> no such laptop run.
* **Step 0** (`full83.py step0`, seconds): Roest-Vigh's planes (`code/control_rost_vigh.py`) cut by (7, 14, 21, -57),
  face-8 link (2, 6, 3); Mizhaev's (E-261107-01 `results/0/mizhaev_E36.output.candidate.json`) cut by (1, 2, 3, -1113),
  link (3, 2, 0); label 8 inserted at the cut corner (exactly one vertex separated, checked exactly) -> `fixtures/`.
  Pass per fixture: bare `verify_candidate.py` PASS, (V, E, F, chi) = (26, 39, 9, -4), not all pairs adjacent, pairs
  23 single / 8 double / 5 absent, 0 pinned violations, unpinned `tranche.submap_formula(9, links)` SAT with a
  clause-checked model. The bridge (hinge, two_stage, fp; 120 s each) is recorded apart: `--all-pairs` rc (1 by
  design) and the bare check of the bridged file. A failure -> the lead; a plain-CNF UNSAT -> encoder audit (lead); a
  bridge miss -> recovery diagnosis before any nine-face SAT is read as unrealizable.
* **Census** (`full83.py census 8 3`, `merge 8 3`): all 1806 inputs of `census.extra_graphs(8, 8)` (coverage of
  `census.run`, E-261103-01, PROVED-1) in 60 slices (input index mod 60), 600 s each, 10 workers, aggregate core-s
  budget with one cap reserved per running unit, 50 min wall, `stop.requested`; a completion bit per input from
  `progress.txt`; `--retry`: one 1800 s unit per incomplete input, then the lead. Merge streams the units: each class
  to its input (cumulative counts), its extra-edge invariant (degrees, multiplicities, component sizes) equal to that
  input's, duplicates identical; strata by extra-edge degree sequence and |Aut+|.
* **Census controls (stop on failure)**: every input complete; no unit error; the 97 equivelar classes equal
  E-261117-04 `results/census_8_3` record for record; both known maps admissible; the six face-transitive classes of
  3au present; the 790 free-C2 codes present and admissible; every admissible class with a free half-turn among them;
  the (8, 2) census by the same path equals E-261103-01 `results/maps_8_2.json` record for record (run first).
* **Formulas** (`build`, `price`, `split K`, `run.sh`): every admissible class not matched by canonical SHA-256 to a
  stage-A record (all 796 must match; their statuses stand). Plain formula, 9 elements, code orientation (the stage-A
  argument: either orientation's formula is SAT for a realizable class), kissat 4.0.4 seed 0, cap 60 s, lean UNSATs,
  10 shards. Chunk 0: both known maps (in-run positives: SAT, realized, (24, 36, 8, -4)), 20 stage-A records
  (consistency, frozen draw), then per degree sequence max(5, its share of 2000) new classes (seed 2611230101); the
  rest by stratum and SHA-256, split into K chunks of <= 50 min wall each by the price. Each SAT: the bridge, then
  `--all-pairs`. Target S1, eight faces, genus 3 (never S5 or S0). Counters (SPEC §4): status per unit, solver
  seconds, bridge outcome, `EMBEDDED`, `adjacent_pairs`, V_E_F_chi.
* **Formula controls**: Roest-Vigh's pinned pair (`E-261117-04/control_rv8.json`: positive SAT, negative UNSAT-SOLVER)
  and the runner's convex controls in every shard; build: census controls pass, stage A matched, chunks disjoint and
  covering, every stratum in chunk 0, pinned violations 0 / > 0. Consistency: the 20 stage-A records keep their status
  (a change goes to the lead, no stop).
* **Unit tests** (`test_full83.py`, 8 OK before this commit): fixtures through the bare verifier, cut negatives,
  slices partition the inputs, `progress.txt` bits, the invariant on stage A's census, (8, 2) through the same path
  in a scratch directory (and a doctored record caught), the chunk-0 plan, queue layout.
* **Counter calibration**: no float diagnostic in the verdict; statuses and verifier fields are exact.
* **Pilot**: (8, 2) and slice s00 alone (<= 10 min). Gate: no error, s00 complete, projection 60 x s00 <= 4 core-h
  and <= 50 min wall on 10 workers -> the rest lab-run; else an owner day run, > 4 core-h -> the lead. Chunk 0 is the
  formula pilot: controls pass, no ERROR, every unit ended by its own status; `price` <= 12 core-h with the used time.
* **Predictions**: (P1) step 0 passes and both bridges recover (0.85); (P2) every input completes in its slice (0.7);
  (P3) census <= 2 core-h (0.6); (P4) 40-65 thousand admissible classes (0.6); (P5) formulas <= 12 core-h (0.6);
  (P6) no SAT besides the two known maps (0.85); (P7) every unit decided within 60 s (0.95).
* **Grid**: one cap; the outcome depends on the map only.
* **Budget**: census <= 4 core-h, formulas <= 12 core-h; laptop, 10 cores; lab jobs <= 50 min wall each after a
  one-line owner permission, else an owner day run (`launch.sh`).
* **Power**: decides what kissat decides in 60 s (600 s on retry), one orientation, one model per SAT first. Says
  nothing about non-realizability (no proofs), non-cubic (8, 3) maps (degree >= 4 vertices), other genera, or (9, 4).
* **Proofs**: none. Every UNSAT is UNSAT-SOLVER (planning); no negative claim.
* **Lean**: unit records pruned after a passing merge (manifests, `progress.txt`, `graphs.txt`, `census.json` kept);
  `admissible_8_3.json`, chunk maps and queues committed if <= 20 MB, else git-ignored and pinned by SHA-256
  (`census.json`, `chunks.json`); shard `results.jsonl` likewise, else a compact per-unit table is committed.
* **Scenario move**: S0 credences unchanged (S0 parked); nine-face credence 0.28: no automatic move (lead).
* **Outcomes**: SAT: an OM model, not a polyhedron; realized and `--all-pairs` PASS -> `candidate-check`. Not
  realized: SAT-NOT-REALIZED, open. UNSAT-SOLVER: that formula, that orientation. TIMEOUT: no information. near-miss:
  not applicable.
* **Follow-up tree** (week plan): TIMEOUT -> one 600 s pass (`followup`, `Q=retry`); SAT not realized -> 30 seeded
  models (`Q=models`), then the lead. Coverage incomplete at the caps (an unfinished input, UNKNOWN after 600 s, an
  unbridged SAT) -> the lead with the open IDs, counts over completed strata only. Full coverage, only the two known
  SAT -> "every admissible cubic (8, 3) map other than Roest-Vigh's and Mizhaev's has an UNSAT-SOLVER plain formula"
  (formula scope, planning; 0 of N per stratum, no transferred rate); no non-equivelar (9, 4) laptop run; owner O4. A
  new map realized -> `candidate-check`, escalate (O4 of 2026-11-22; reopens E-261112-02 stage B); if non-equivelar,
  one transfer rule pre-registered as an amendment, then a <= 10 min (9, 4) census probe, priced for the lead.
* **Stop rule**: all classes covered and follow-ups recorded; a failed step 0, census control or formula control
  (after one repair); the census at 4 core-h or the formulas at 12 core-h (`stop.requested`; recorded units kept).
* **STATUS / ROADMAP**: a STATUS section with step 0, census counts (EXACT computation, coverage PROVED-1), the
  per-stratum table and the realized objects; the row to done or blocked; week item 4 rides with the conclusion.

## Amendments

**Amendment 1 (2026-11-23, after step 0 and the census; no formula compute yet): pilot record.**
* Step 0 passed (`results/step0/summary.json`): both fixtures bare PASS, (26, 39, 9, -4), pairs 23 / 8 / 5, 0 pinned
  violations, unpinned SAT (0.07 s, 0.13 s) with a checked model; the hinge bridge recovered both (bare PASS,
  `--all-pairs` rc 1 by design). The (8, 2) census by the same path reproduced E-261103-01 record for record.
* Deviation (owner, 2026-11-23: "run the pilot at maximum"): the census dispatcher (9 workers) started while slice s00
  ran alone, before s00's gate was read. The gate held: s00 complete in 74 s, projection ~1.2 core-h and ~8 min wall.
* Census: 1806 of 1806 inputs complete in their slices (no retry), 4810 core-s, 9.6 min wall on 10 cores; 344084
  classes, 42122 admissible; every census control passed; unit records pruned. Build: every build control passed,
  796 stage-A records matched (794 UNSAT-SOLVER, 2 SAT), 41326 new classes, chunk 0 = 2095 units. The laptop ran on
  battery (the owner watches it).

**Amendment 2 (2026-11-23, after chunk 0, before chunk 1): the lean table.** Chunks 1-2 write ~48 MB of shard
records, above the 20 MB rule, so `full83.py table` (reporting only; no unit, formula or status changes) commits
`results/<queue>/units.tsv` (index, canonical SHA-256, status, solver seconds, formula SHA-256) and `units.json` (the
SHA-256 of every shard `results.jsonl` and `progress.jsonl`); those files are git-ignored for chunks 1-9 and stay in
the checkout as the only full copy (`overnight/move_raw.py` moves only `attempt_*/` output). Unit tests unchanged (8 OK).
