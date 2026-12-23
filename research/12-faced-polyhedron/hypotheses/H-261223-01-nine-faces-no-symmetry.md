---
id: H-261223-01
title: No closed polyhedron with nine pairwise adjacent faces has a symmetry
date: 2026-12-23
status: proved
origin: [I-261223-03, H-261123-01, E-261119-02]
---

## Statement

No solid of the kind S1 (`SPEC.md` §2: closed, embedded, planar simple faces, three faces at every vertex, every two faces adjacent) with nine faces has a
symmetry other than the identity, at any genus.

## Rival

Such a solid exists, with a rotation by 120 degrees or a half-turn (L3 of [E-261116-09](../experiments/E-261116-09-uniformity-perturbation-lemmas/LEMMAS.md)), at a genus that the map census did not reach (5 or more).

## Evidence so far

The symmetric census ended at genus 4 (E-261119-02): every formula UNSAT-SOLVER. Genus 5 only for 10 % of the half-turn maps. Nothing about genus 6 or more.

## What would move it

Both formulas of [E-261223-01](../experiments/E-261223-01-nine-faces-one-formula/README.md) unsatisfiable with checked proofs, plus the argument that they lose no solid. A verified solid refutes it.

## Outcome

2026-12-23: proved ([CONCLUSION](../experiments/E-261223-01-nine-faces-one-formula/CONCLUSION.md), STATUS FD14 and 3ca). Both formulas are CERTIFIED unsatisfiable; the argument that they lose no solid is PROVED-1 (AI author, AI referee, no human).
