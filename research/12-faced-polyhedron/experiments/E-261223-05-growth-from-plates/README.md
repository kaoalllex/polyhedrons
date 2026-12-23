---
id: E-261223-05
title: Growth from 11 to 13 faces, starting at solids with thin plates
date: 2026-12-23
status: running
origin: [I-261223-08, I-261223-04, E-261223-04]
tests: [H-261223-02]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | budget: at most 45 min on 8 cores in a session.

## Goal

Get a solid with 13 pairwise adjacent faces from one with 11: one plane becomes three nearly equal planes, everything thick stays. This failed for the registered solid with 11 faces, which has no thin plate. Here the start is a position with plates ([idea](../../ideas/I-261223-08-eleven-faces-with-plates.md)). Pre-registered in [PLAN](PLAN.md).

## Files

* [seeds](seeds): four solids with 11 faces, one for each face map that has a position with a plate (integer planes, both exact checks passed), and an eight-face solid for the control. `plates` names the pairs of planes.
* [grow.py](grow.py) runs the units of [units.json](units.json), [sheets.py](sheets.py) makes integer planes from a solution, [positions.patch](positions.patch) changes `anygroup.cpp` of [E-261223-01](../E-261223-01-nine-faces-one-formula/explore/README.md): a point on two or three of the new sheets may only lie where the old arrangement has room.
  The formula with 13 faces falls from 1,085,083 to 125,227 clauses.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-05 start 8      # then status, stop
