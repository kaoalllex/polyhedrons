---
id: E-261226-03
title: Fifteen faces - a descent led by the number of missing pairs, from a solid with 12 faces and a beam
date: 2026-12-26
status: done
direction: [DR20]
origin: [I-261226-02, E-261226-02, I-261225-01]
tests: [H-261222-01]
produces: []
preregistered: true
concluded: 2026-12-26
verdict: underpowered at 15 faces (the node limit hid better steps, corrected 2026-12-26); control passed with 17 solids with 11 faces
---

> Scores T D F G R: 2 2 2 1 2, J 2, exploit | [`PLAN.md`](PLAN.md), runner [`descend.py`](descend.py), program [`descend.cpp`](descend.cpp)

## Goal

Use glued solids as starts, not as answers. First 11 faces from 8 + 3 as control, then 15 from 12 + 3: how close do the walks come?

## Result

The control passed, 15 faces were not reached: the best two of 171 walks stopped at 4 missing pair orbits ([conclusion](CONCLUSION.md)). No longer run of this kind; the [hub](../../ideas/I-261226-03-hub.md) comes first.
