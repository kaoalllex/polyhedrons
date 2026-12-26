---
id: E-261226-04
title: Joint annealing without filters - tuned on 12 faces, then 13 and 15
date: 2026-12-26
status: running
direction: [DR20]
origin: [I-261226-04, I-261226-03, E-261222-02]
tests: [H-261222-01, H-261223-02]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | [`PLAN.md`](PLAN.md), runner [`anneal.py`](anneal.py), engine [`an19.cpp`](../../reviews/2026-12-22-joint-annealing/an19.cpp)

## Goal

Search for 13 and 15 faces without any rule taken from known solids: planes and cells move together from random planes with a half-turn. First 12 faces, to find the best setting and its rate.
