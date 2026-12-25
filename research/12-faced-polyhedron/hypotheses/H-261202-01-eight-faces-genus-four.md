---
id: H-261202-01
title: Eight mutually adjacent faces at genus 4, (8, 4), exist as an embedded cubic polyhedron
date: 2026-12-02
status: weakened
origin: [owner, L:mizhaev2026b, L:mizhaev2026, L:roestvigh2026]
---

## Statement

CONJECTURE (credence 0.35, `ROADMAP.md` credence table, lead review 2026-12-02 final): an embedded cubic polyhedron
with eight planar faces, every two adjacent (SPEC S1, multiple adjacencies allowed), of genus 4 exists:
(V, E, F, chi) = (28, 42, 8, -6). It lies outside Mizhaev's Theorem 1 (F in {8, 9}, g <= 3; CLAIMED).

## Rival

No such object exists, or none exists in the families the laptop can decide.

## Evidence so far

* For: two (8, 3) types exist (Mizhaev's V2, Roest-Vigh's); (8, 4) has 14 edges beyond the 28 pairs against 8 at
  (8, 3). Both known maps carry a C4 action of face type (4, 4) (cross-review 2026-12-02 check K1), and that family
  holds every SAT (8, 3) class (2 of 38, STATUS 3bo).
* Against: 0 of 42 071
  non-equivelar admissible (8, 3) classes have a SAT plain formula (STATUS 3bo, UNSAT-SOLVER, planning only).
* Against, 2026-12-02 (E-261202-01, STATUS 3bq): all 313 C4 (112) and free Klein-four (201) genus-4 classes have an
  UNSAT-SOLVER plain formula, and the six known arrangements are INFEASIBLE at >= 42 edge runs (CP-SAT). Parked on
  these slices at formula scope; free-C2, asymmetric and other families untouched.

No UNSAT-SOLVER entry is a negative result (SPEC §4).

## What would move it

`verify_candidate.py FILE --all-pairs` PASS with (28, 42, 8, -6), then `candidate-check`, proves it. All C4 and free
Klein-four classes UNSAT-SOLVER (E-261202-01) weakens it for those slices only.

2026-12-25: weakened: the complete list of eight planes has solids of genus 3 only (E-261223-08, UNSAT-SOLVER) ([strategy review](../reviews/strategy-review-2026-12-25.md)).
