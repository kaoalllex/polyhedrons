---
id: E-261223-09
title: Nine faces as a union of a few convex pieces
date: 2026-12-23
status: done
concluded: 2026-12-23
verdict: no solid; 561 of 975 systems of five tetrahedra empty (UNSAT-SOLVER), 414 open after 45 s; replaced by E-261223-10
origin: [I-261223-14, E-261223-08]
tests: [H-261123-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | budget: stage 1 at most 50 min on 8 cores by day; stage 2 one owner night.

## Goal

Both solids with eight faces are unions of four tetrahedra, the Szilassi polyhedron is a union of three convex pieces, one solid with ten faces of six tetrahedra ([idea](../../ideas/I-261223-14-few-convex-pieces.md)). Is there a solid with nine pairwise adjacent faces that is a union of five tetrahedra, or of a few convex pieces? Pre-registered in [PLAN](PLAN.md).

## Result

No solid. 561 of the 975 systems of five tetrahedra are empty, 414 stayed open. [E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/README.md) replaces the second stage. [CONCLUSION](CONCLUSION.md).

## Files

* [systems.py](systems.py) lists all systems of pieces up to names, [pieces.py](pieces.py) makes one formula for each unit of [units.json](units.json) ([make_units.py](make_units.py)). Runner and records are `link.py` of [E-261223-06](../E-261223-06-nine-between-eight-and-ten/).
* [sides.patch](sides.patch): the patch of E-261223-07 and the option TERMS, a cell is solid if it lies in one of the pieces.
* [realize.py](realize.py): integer planes from a full list of signs, both exact checks.
* [annealing/](annealing/run_pan.py): the random search over planes and pieces, for stage 3.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-09 start 8      # then status, stop
