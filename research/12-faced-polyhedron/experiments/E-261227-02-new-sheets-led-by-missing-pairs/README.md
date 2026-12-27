---
id: E-261227-02
title: New sheets on the solids with 11 faces, led by the number of missing pairs - towards 13 and 15 faces
date: 2026-12-27
status: done
direction: [DR20]
origin: [H-261222-01, E-261226-01]
tests: [H-261222-01, H-261223-02]
produces: []
preregistered: true
concluded: 2026-12-27
verdict: LOW-YIELD@10.6 core-h, no solid with 13 or 15 faces, both controls valid (220 solids with 10 and 12 faces); growth of the solids with 11 faces by thin sheets is closed for planning
---

> Scores T D F G R: 2 2 2 1 2, J 2, exploit | [`PLAN.md`](PLAN.md), program [`grow.cpp`](grow.cpp), runner [`grow.py`](grow.py)

## Goal

The even rule grows by two sheets in one plate. Can a solid with 11 faces take two more sheets at one of its planes (13 faces), or four at two planes (15 faces)? E-261226-01 asked this blindly for the thin plates only; here a walk is led by the number of missing pairs, and every plane is tried.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1227-02 start 4      # then status, stop

## Next

The run, then [`CONCLUSION.md`](CONCLUSION.md).
