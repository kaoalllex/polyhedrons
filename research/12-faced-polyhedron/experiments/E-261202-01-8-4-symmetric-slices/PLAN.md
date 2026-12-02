# E-261202-01: (8, 4) on the C4 and free Klein-four slices, and the known arrangements at E >= 42

Pre-registration (2026-12-02), at most 80 lines; amendments at the end.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4); week item 1 (lead review 2026-12-02 final), explore, J 2.
* **Question**: is any cubic (8, 4) map with a C4 = <(0123)(4567)> or a free Klein-four face action SAT under the plain
  sub-map formula and realized, or does a known eight-plane arrangement carry an all-pairs solid with >= 42 edges?
* **Hypotheses moved**: H-261202-01 ((8, 4) exists; 0.35). **H1**: a unit SAT and realized, or a SOLID. **H0**: every
  formula UNSAT-SOLVER and every arrangement INFEASIBLE. A verified object proves H-261202-01; H0 weakens it on these
  slices only (formula / model scope, planning).
* **Why**: both known (8, 3) maps carry such a C4 (review K1) and the C4 family holds every SAT (8, 3) class (2 of
  38); Roest-Vigh's map also has a free Klein four (1 of 25 SAT). E-261113-03's SOLID cells were asked for E >= 30 only.
* **Target**: S1, eight faces, genus 4; success only `verify_candidate.py FILE --all-pairs` PASS with V_E_F_chi
  (28, 42, 8, -6) (arm B: eight faces, genus >= 4, i.e. E >= 42), then `candidate-check`. Never S5 or S0.
* **Stage A** (`slice84.py stagea`, stop on any mismatch -> the lead): the review's construction (`c4_slice.py`
  `construct`, SHA-256 recorded) at genus 3 and 4 for both groups; each constructed map coded by the `census.py`
  canonical code (relabelling and reversal), one code per construction class. Genus 3: the code sets equal an
  independent family filter of E-261123-01's 42122 admissible classes (own automorphisms of either sense from equal
  `census.py` root codes; C4 = an element of face cycle type (4, 4); V4 = two distinct commuting free involutions whose
  product is one): 38 and 25; Mizhaev and Roest-Vigh in C4, Roest-Vigh alone in V4; their recorded E-261123-01
  statuses: C4 2 SAT of 38, V4 1 of 25, rest UNSAT-SOLVER (reused, not rerun). Genus 4: 112 and 201 codes, code for
  code equal to the review's `C4_classes_8_4.json` and `V4_classes_8_4.json`; each class in its family by the filter.
* **Formulas** (`maps/slices.json`, `queue_slices.json`, `run.sh`): the union of the genus-4 classes, one record per
  code (`census.record(code, 8, 4)`: admissible, links in the code's orientation; a realization's mirror realizes the
  other one), the E-261123-01 plain formula (`tranche.submap_formula`, 9 elements), kissat 4.0.4 seed 0, cap 60 s,
  lean UNSATs, no proofs, 8 shards through the E-261119-02 runner `run_b.sh`. The review's 8-class price sample is
  inside the pass. Each SAT: the runner's bridge (hinge, two_stage, fp), then `--all-pairs`; V_E_F_chi from its log.
  Counters (SPEC §4): status per unit, solver seconds, bridge outcome, `EMBEDDED`, `adjacent_pairs`, V_E_F_chi.
* **Formula controls**: Roest-Vigh's pinned pair (E-261117-04 `control_rv8.json`: positive SAT, negative UNSAT-SOLVER)
  and the runner's convex controls in every shard; queue identity (maps SHA-256, per-record canonical SHA-256).
* **Arm B** (`armb.py`, I-261202-02): E-261112-01 `stage_a.run_unit` (`best_solid(target_edges=E, edges_at_least=True,
  max_runs=3)`: all 28 pairs, connected disk faces; a SOLID exactly verified in the worker) on Roest-Vigh's and
  Mizhaev's planes and the four SOLID cells of E-261113-03 (d0_c03925, d0_c08712, d4_c04592, d4_c09730), cap 60 s.
  Control first, E = 36: each of the six returns a SOLID with all pairs, (24, 36, 8, -4). Then E = 42.
* **Unit tests** (`test_slice84.py`, 7 OK before this commit): both known maps' automorphisms and families (review
  K1), automorphisms act on the links, code invariance under a random relabelling and reversal, family negatives,
  the review lists' sizes, queue layout, the six arm-B arrangements.
* **Pilot**: none apart from the review's price sample (8 of 112 C4 classes, mean 0.21 s, max 0.30 s, all
  UNSAT-SOLVER); the whole pass is one job of about two minutes. Gate: stage A PASS; every shard's controls pass.
* **Counter calibration**: no float diagnostic in the verdict; statuses and verifier fields are exact.
* **Predictions**: (P1) stage A passes (0.85); (P2) no SAT among the 313 formulas (0.85); (P3) every unit decided
  within 60 s (0.95); (P4) arm B control: all six SOLID at E = 36 (0.8); (P5) arm B E = 42: all six INFEASIBLE
  (0.9); (P6) the pass <= 0.05 core-h (0.8).
* **Grid**: one cap; the outcome depends on the map or arrangement only.
* **Budget**: one session; <= 0.25 core-h in all (expected ~0.03); one job <= 10 min wall on 8 cores; laptop.
* **Power**: decides what kissat decides in 60 s (600 s on retry), one orientation, one model per SAT first. Arm B:
  what CP-SAT decides in 60 s on six fixed arrangements. Says nothing about non-realizability (no proofs), the free-C2
  or asymmetric (8, 4) maps, other symmetry types, non-cubic maps, other arrangements, genus >= 5 maps, nine faces.
* **Proofs**: none. Every UNSAT is UNSAT-SOLVER and every INFEASIBLE is CP-SAT without a certificate (planning).
* **Lean**: the shard `results.jsonl` / `progress.jsonl` and SAT models committed (a few MB); UNSAT CNFs not kept.
* **Scenario move**: none automatic; (8, 4) 0.35 and nine faces 0.28 go to the lead. S0 credences unchanged.
* **Outcomes**: SAT: an OM model, not a polyhedron; realized and the success check -> `candidate-check`, report to
  the owner. Not realized: SAT-NOT-REALIZED, the class ID to the lead. UNSAT-SOLVER: that formula, that orientation.
  TIMEOUT: no information. SOLID in arm B: an exact solid; the success check, `candidate-check`. INFEASIBLE: that model,
  that arrangement. near-miss: not applicable.
* **Follow-up tree** (week plan): TIMEOUT -> one 600 s pass (`slice84.py retry`, `Q=retry`), then an open ID for the
  lead. A failed control -> one repair, then the lead. A SAT not realized -> the lead with its class ID (no seeded
  models without the lead). All UNSAT-SOLVER and INFEASIBLE -> (8, 4) parked at formula scope on these slices
  (planning, not a negative result) and the project pauses after consolidation. No free-C2 slice, full (8, 4) census,
  genus 5 or nine faces without a new lead review.
* **Stop rule**: every unit decided and follow-ups recorded; a stage-A mismatch or failed control; a verified (8, 4)
  object; 0.25 core-h or 10 min wall (`results/<Q>/stop.requested`; recorded units kept).
* **STATUS / ROADMAP**: a STATUS section with stage A's counts (EXACT computation, coverage PROVED-1 by the review's
  argument), the per-family statuses and arm B; the row to done; H-261202-01's evidence line.

## Amendments

**Amendment 1 (2026-12-02, after stage A, before any formula): stage A record.**
* Code fix before any result: `slice84.py` imports `c4_slice.py` by name from the review directory (the process
  pool could not pickle the construction's workers from a file-loaded module). No change to any rule; 7 tests OK.
* Stage A PASS (`results/stageA/stagea.json`, 16 s wall on 8 workers): genus 3 C4 38 = 38 and V4 25 = 25 against the
  independent filter, known maps as planned, recorded statuses 2 SAT + 36 and 1 SAT + 24 UNSAT-SOLVER; genus 4: 112
  and 201 codes, one per construction class, code for code equal to the review's lists, each in its family only
  (union 313, overlap 0). Records `maps/slices.json` and `queue_slices.json` written (313 units).
