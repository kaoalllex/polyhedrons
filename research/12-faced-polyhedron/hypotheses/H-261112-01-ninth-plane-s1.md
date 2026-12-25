---
id: H-261112-01
title: A generic ninth-plane extension of a known eight-plane source contains an all-pairs solid
date: 2026-11-12
status: weakened
origin: [I-261112-01]
---

## Statement

CONJECTURE: some generic ninth-plane cell over the fixed Roest-Vigh or Mizhaev eight-plane arrangement contains
an embedded cubic nine-face S1 object, with all 36 pairs adjacent and genus free.

## Rival / evidence

No such object occurs in these two fixed-source families. The approved dialogue supplies session checks only;
no registered decision, coverage certificate or discovery-power measurement is added by filing this hypothesis.

E-261112-01 (2026-11-13, Stage A): all 2,004 certified near-copy cells INFEASIBLE under the frozen hard model, CP-SAT
without proofs (UNSAT-SOLVER, NUMERICAL, instance scope), 0 SAT, 0 open; eight-plane controls pass, nine-plane
discovery power unmeasured. No support for the conjecture and no refutation; status unchanged (open). The rest of
the generic cells (Stage B), walls and other sources are untested.

E-261113-03 (2026-11-14, the gate one rung below): over seven planes of Roest-Vigh, all 25,531 generic eighth-plane cells
decided with the Stage A model at eight faces; 4 SOLID, all with Roest-Vigh's map (both planted cells recovered
unaided), 25,527 UNSAT-SOLVER (instance scope). The cell method has discovery power at eight faces, but the family shows
no second map, so Stage B is parked at this budget. No status change (open).

## What would move it

An exact verified nine-face witness supports existence, subject to `candidate-check`. Stage A covers only the
near-copy subset. Even an exhausted full list with only UNSAT-SOLVER outcomes is no family negative and does not
refute this hypothesis; a negative needs checked proofs plus coverage and encoding soundness. Timeouts change
nothing. Neither outcome addresses non-generic cells or arbitrary eight-plane sources.

2026-12-25: weakened: the complete list of nine planes has no solid with nine faces (E-261223-10 and E-261223-11, UNSAT-SOLVER) ([strategy review](../reviews/strategy-review-2026-12-25.md)).
