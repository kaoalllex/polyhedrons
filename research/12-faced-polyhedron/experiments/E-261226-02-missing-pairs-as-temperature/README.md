---
id: E-261226-02
title: The number of missing pairs as temperature - do walks from random planes reach solids with 11 faces?
date: 2026-12-26
status: done
direction: [DR20]
origin: [I-261226-02]
tests: [H-261222-01]
produces: []
preregistered: true
concluded: 2026-12-26
verdict: PROMISING as a method, 17 solids with 11 faces from random planes in 5 core-h, gate passed
---

> Scores T D F G R: 2 2 2 1 2, J 2, explore | [`PLAN.md`](PLAN.md), runner [`temp.py`](temp.py), program [`climb.cpp`](climb.cpp)

## Goal

A search that is told whether it gets warmer. First a blind control: solids with 11 faces from random planes, at least one in 20 core-minutes.

## Result

Yes: 17 solids in 300 core-minutes, all on known types of planes ([conclusion](CONCLUSION.md)). Next: a plan for 15 faces from glued starts.
