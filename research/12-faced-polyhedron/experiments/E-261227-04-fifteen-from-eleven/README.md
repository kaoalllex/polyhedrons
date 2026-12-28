---
id: E-261227-04
title: 15 faces grown from 11 and from 12, with a search only where the planes changed
date: 2026-12-27
status: done
concluded: 2026-12-28
verdict: "LOW-YIELD@60 core-h for 15 faces with a half-turn; 253 new face maps with 16 faces (284 after the strategy review); the axis code FOUNDATION"
direction: [DR20]
origin: [I-261227-15, I-261227-02, I-261227-12, E-261227-02]
tests: [H-261222-01, H-261222-02]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 2, exploit | [`PLAN.md`](PLAN.md), runner [`night.py`](night.py), program [`grow.cpp`](../../reviews/2026-12-27-day/grow.cpp)

## Goal

Every known solid with a half-turn holds a smaller one. The near-solids with 15 faces hold solids with 7, 8 and 12 faces, but never one with 11. So this night grows 15 faces from the 12 types of planes that carry a solid with 11 faces, and beside it from 300 types with 12 faces, 18 of them never used before.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1227-04 start 8
    bash research/12-faced-polyhedron/overnight/launch.sh 1227-04 status
    bash research/12-faced-polyhedron/overnight/launch.sh 1227-04 stop

## Next

The run, then a conclusion.
