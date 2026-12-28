---
id: E-261226-04
title: Joint annealing without filters - tuned on 12 faces, then 13 and 15
date: 2026-12-26
status: done
direction: [DR20]
origin: [I-261226-04, I-261226-03, E-261222-02]
tests: [H-261222-01, H-261223-02]
produces: [FD16, W:lab_s1_12_genus10_no_core]
preregistered: true
concluded: 2026-12-27
verdict: PROMISING for 12 faces (64 solids, genus 8, 10 and 11), no use for 11, 13 and 15 faces
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | [`PLAN.md`](PLAN.md), runner [`anneal.py`](anneal.py), engine [`an19.cpp`](../../reviews/2026-12-22-joint-annealing/an19.cpp)

## Goal

Search for 13 and 15 faces without any rule taken from known solids: planes and cells move together from random planes with a half-turn. First 12 faces, to find the best setting and its rate.

## Results so far (2026-12-26, two parts, 13.1 core-hours)

64 solids with 12 faces from random planes: 22 of genus 8 (one face map), 34 of genus 10 (26 maps), 8 of genus 11 (4 maps). No solid with 11, 13 or 15 faces in 2.0, 1.0 and 1.0 core-hours; no exclusion. Details in [`PLAN.md`](PLAN.md), amendment 1. Open: a night for 12 faces with 7 holes (week plan item 8).
