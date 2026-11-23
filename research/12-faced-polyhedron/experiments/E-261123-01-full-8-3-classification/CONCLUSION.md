# E-261123-01: conclusion

**FULL-8-3-PLAIN-ONLY-KNOWN-SAT (formula scope)**: the full cubic (8, 3) census has 344084 classes, 42122 admissible
(EXACT computation, coverage PROVED-1); the plain sub-map formula of every admissible class other than Roest-Vigh's and
Mizhaev's, in its code's orientation, is UNSAT-SOLVER (no proof): planning evidence, never a negative result. Both
known maps are SAT and realized unaided. Step 0 registered two realized nine-face controls at 10 elements.

* **Runs** (lab-run on 2026-11-23 after the owner's one-line permissions, 10 cores, each job <= 50 min wall; the laptop
  on battery, the owner watching it; `caffeinate -dimsu`): step 0 (seconds); the (8, 2) census (4 core-s); the (8, 3)
  census, 60 slices, 4810 core-s, 9.6 min wall; formulas through `run.sh` (kissat 4.0.4 seed 0, cap 60 s, no proofs,
  lean), chunk 0 07:01:23Z-07:03:51Z 1450 core-s, chunk 1 07:04:25Z-07:33:43Z 17299 core-s, chunk 2
  07:34:11Z-07:55:15Z 12495 core-s (the shards' `budget.json` ledgers). **10.0 core-h** (census 1.34, formulas 8.68).
  All 30 shard runs `exit_status: 0`; each chunk's ledger / 10 matches its wall, so no sleep gap is visible.
* **Step 0** (`results/step0/summary.json`; fixtures `fixtures/roest_vigh_9.json`, `fixtures/mizhaev_9.json`): both
  bare `verify_candidate.py` PASS, EMBEDDED, (V, E, F, chi) = (26, 39, 9, -4), 23 single / 8 double / 5 absent pairs,
  0 pinned violations; the unpinned plain formula at 10 elements SAT (0.07 s, 0.13 s) with a clause-checked model; the
  hinge bridge embedded both (bare PASS on the bridged files, `--all-pairs` rc 1 by design).
* **Census** (`results/census_8_3/census.json`): 1806 of 1806 inputs complete in their slices (no retry). Controls
  passed: no unit error, duplicates none, every class's extra-edge invariant equal to its input's, the 97 equivelar
  classes equal E-261117-04's record for record, both known maps admissible, the six face-transitive classes present,
  the 790 free-C2 codes present and admissible, every admissible class with a free half-turn among them; the (8, 2)
  census by the same path reproduced E-261103-01 record for record. Admissible |Aut+|: 1 (41281), 2 (793), 3 (5),
  4 (32), 6 (5), 8 (5), 24 (1); 69 extra-edge degree sequences (largest 43322110 with 5174, smallest 82111111 with 6).
  `admissible_8_3.json` (35 MB) is git-ignored and pinned by SHA-256 `ce7c6f7b...` in `census.json`.
* **Formulas** (`results/summary.json`, `results/c*/units.tsv`): 41326 new classes run (796 matched stage A by
  canonical SHA-256 and keep its statuses: 794 UNSAT-SOLVER, 2 SAT); coverage 42122 of 42122. Statuses: 42120
  UNSAT-SOLVER, 2 SAT (the two known maps), 0 TIMEOUT, 0 ERROR, so no 600 s pass and no model queue. Per stratum: every
  one of the 69 degree sequences is all UNSAT-SOLVER except 22222222 (equivelar: 49 UNSAT-SOLVER, 2 SAT). Solver
  time per unit: mean 0.44 s, median 0.39 s, max 2.81 s. In-run positives: both known maps SAT and realized again,
  (24, 36, 8, -4), `--all-pairs` PASS; consistency: 20 of 20 stage-A records UNSAT-SOLVER again.
* **Controls**: build controls passed; Roest-Vigh's pinned pair in all 30 shard runs (30 positive SAT, model checked;
  30 negative UNSAT-SOLVER); the runner's convex controls `CONTROLS-PASS` in all 30.
* **Price** (NUMERICAL): chunk 0 projected the rest at 27550 core-s; actual 29794 (+8 %).
* **Prediction vs outcome**: P1 (step 0 and both bridges, 0.85) held; P2 (every input in its slice, 0.7) held; P3
  (census <= 2 core-h, 0.6) held, 1.34; P4 (40-65 thousand admissible, 0.6) held, 42122 (K1 expected ~400 thousand
  classes; 344084); P5 (formulas <= 12 core-h, 0.6) held, 8.68; P6 (no SAT besides the known two, 0.85) held; P7
  (every unit within 60 s, 0.95) held.
* **What may be claimed**: the full cubic (8, 3) census, 344084 classes, 42122 admissible (EXACT computation, coverage
  PROVED-1 by E-261103-01's `census.run` on all of `extra_graphs(8, 8)`); every admissible cubic (8, 3) map other than
  Roest-Vigh's and Mizhaev's has an UNSAT-SOLVER plain formula in its code's orientation (9 elements, kissat 4.0.4,
  cap 60 s, seed 0): formula scope, planning only; observed 0 of N per stratum, no transferred rate. Two nine-face
  genus-3 fixtures with eight doubled pairs are EMBEDDED (exact verifier) and their plain formulas SAT unaided.
* **What may NOT be claimed**: that any (8, 3) map is non-realizable (no checked proof; a replay is owner decision
  O4); that only two eight-face genus-3 polyhedra exist; anything about non-cubic (8, 3) objects (vertices of degree
  >= 4), the mirror orientation's formulas beyond the stage-A soundness argument, (9, 4) or other genera; any rate
  transferred to nine faces (cross-review check D).
* **Ideas**: I-261123-02 tried (step 0 passed; the fixtures serve later nine-face runs); I-261123-03 tried, its kill
  condition met: only the two known (equivelar) maps SAT, so no non-equivelar (9, 4) stratum on the laptop. No
  hypothesis in `tests`; H-261101-07 is re-worded by week item 4.
* **Verdict**: **UNSAT-SOLVER on 42120 of 42122 admissible classes, only the two known SAT, @10.0 core-h** (complete
  coverage at formula scope). Not LOW-YIELD: a complete pass, every unit decided.
* **Next step**: the week tree's full-coverage branch: no non-equivelar (9, 4) laptop run; week item 3 only if the
  owner asks (O4); week item 4 (ledger fixes, no compute) is unblocked, then week item 2 (E-261123-02).
* **Rows updated**: `STATUS.md` 3bo and header, `ROADMAP.md` (E-261123-01 row, week item 1), `experiment-log.md`,
  `paper/OUTLINE.md` B9, the ideas I-261123-02 and I-261123-03, the README.
