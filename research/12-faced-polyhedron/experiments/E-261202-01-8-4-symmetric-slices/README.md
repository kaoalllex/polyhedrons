---
id: E-261202-01
title: S1 at (8, 4) on the C4 and free Klein-four map slices by plain formulas, and the known arrangements at E >= 42
date: 2026-12-02
status: done
concluded: 2026-12-02
verdict: PARKED-ON-SLICES@0.08 core-h (313/313 UNSAT-SOLVER, arm B 6/6 INFEASIBLE)
direction: [DR19, DR12]
origin: [E-261123-01, E-261113-03, I-261202-02, L:mizhaev2026b]
tests: [H-261202-01]
produces: []
preregistered: true
---

> Planned: week item 1 of the owner-approved final lead review 2026-12-02 (`reviews/strategy-review-2026-12-02-final.md`
> §2; `ROADMAP.md` week plan). Explore, J 2. Scores T D F G R: 2 2 2 1 2. One session, <= 0.25 core-h, one job <= 10 min
> wall on 8 cores (owner's permission in the session prompt). No proofs; every UNSAT is UNSAT-SOLVER.

## Goal

Does an eight-face all-pairs polyhedron of genus 4, (V, E, F, chi) = (28, 42, 8, -6), exist among the cubic maps with
a C4 = <(0123)(4567)> or a free Klein-four face action (112 + 201 classes, cross-review 2026-12-02 check K4), or as a
cell selection of Roest-Vigh's, Mizhaev's or E-261113-03's four SOLID arrangements with at least 42 edge runs?

## Files

* `slice84.py` (stage A, formula records and queue, retry, summary), `armb.py` (arm B), `run.sh` (one formula shard),
  `test_slice84.py` (unit tests, run before compute).

## Results (2026-12-02)

Stage A passed (genus 3: 38 and 25 classes equal to an independent family filter of the admissible (8, 3) list;
genus 4: 112 + 201 classes code for code equal to the review's lists). All 313 genus-4 plain formulas UNSAT-SOLVER,
0 SAT; arm B: all six arrangements SOLID at E >= 36 (control), INFEASIBLE at E >= 42. Controls pass on every shard.
(8, 4) parked at formula scope on these slices (planning, not a negative result); the project pauses after
consolidation. `CONCLUSION.md`, STATUS 3bq.

## Next

None by the week tree; any other (8, 4) family needs a new lead review.
