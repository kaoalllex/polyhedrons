# E-261202-01: conclusion

* **Runs** (2026-12-02, lab session on the laptop, commits `c69df08d` pre-registration, `2d71fd64` stage A): stage A
  16 s wall on 8 workers (~40 core-s); the formula pass 8 shards of `run.sh`, ~26 s wall each, 205 core-s by
  `results/slices/budget.json` (every shard's `manifest.txt`: exit 0); arm B 2 x 6 units, 33 s wall (~27 core-s).
  Total ~0.08 core-h of the 0.25 budget; one job, well under 10 min wall. Deviation: the session's 10-minute watchdog
  wrote `results/slices/stop.requested` at 600 s, after every shard had finished; the file was deleted, no unit was
  affected.
* **Controls**: stage A PASS (amendment 1); Roest-Vigh's pinned pair (positive SAT, negative UNSAT-SOLVER) and the
  runner's convex controls (CONTROLS-PASS) in all 8 shards; arm B control E = 36: all six arrangements SOLID, all
  pairs, (24, 36, 8, -4), each exactly verified in the worker.
* **Outcome**: **313 of 313 genus-4 plain formulas UNSAT-SOLVER** (C4 112, V4 201; 0 SAT, 0 TIMEOUT, 0 ERROR; solver
  mean 0.17 s, max 0.84 s). **Arm B at E >= 42: all six arrangements INFEASIBLE** (CP-SAT completed, 1.0-1.6 s each).
* **Prediction vs outcome**: P1 stage A passes: held. P2 no SAT: held. P3 all decided in 60 s: held. P4 all six
  SOLID at E = 36: held. P5 all six INFEASIBLE at E = 42: held. P6 the pass <= 0.05 core-h: failed narrowly (0.057;
  the per-shard controls dominate).
* **Exact verification**: no candidate, so no `candidate-check`. Formula SHA-256 per unit in the shard
  `results.jsonl`; the arm-B control solids were checked by `ladder_exact.verify` in the worker.
* **What may be claimed**: EXACT computation: the C4 = <(0123)(4567)> and free Klein-four cubic (8, 4) map families
  have 112 and 201 classes; coverage PROVED-1 (the review's construction, equal to an independent family filter of
  the 42122 admissible (8, 3) classes at genus 3). UNSAT-SOLVER (planning only): the plain 9-element formula of each
  of the 313 classes in its code's orientation; INFEASIBLE (CP-SAT, no certificate): the cell model with all pairs,
  <= 3 runs per pair and >= 42 edge runs on the six arrangements.
* **What may NOT be claimed**: that no (8, 4) polyhedron exists, or none with a C4 or Klein-four symmetry (no checked
  proof); anything about free-C2 or asymmetric (8, 4) maps, other symmetry types, non-cubic objects, other
  arrangements, genus >= 5 or nine faces.
* **Hypotheses**: H-261202-01 stays open, weakened on these two slices only (formula scope); no credence move here
  (the lead). I-261202-02 tried (all INFEASIBLE).
* **Verdict**: (8, 4) parked at formula scope on the C4 and free Klein-four slices and the six known arrangements,
  @0.08 core-h (planning, not a negative result). By the week tree the project pauses after consolidation.
* **Next step**: none by the tree; the free-C2 (8, 4) slice, a full (8, 4) census, genus 5 or nine faces need a new
  lead review (ROADMAP deferred list).
* **Rows updated**: `STATUS.md` 3bq, `ROADMAP.md` State done, `experiment-log.md` (2026-12-02), H-261202-01,
  I-261202-02.
