---
id: E-261202-01
title: S1 at (8, 4) on the C4 and free Klein-four map slices by plain formulas, and the known arrangements at E >= 42
date: 2026-12-02
status: running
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

## Next

Stage A (`python3 slice84.py stagea`), then the formula pass (8 shards of `run.sh`) and arm B (`armb.py --edges 36`,
then `--edges 42`); conclusion with `experiment-conclude`.
