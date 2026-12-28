---
id: E-261226-01
title: Thirteen and fifteen pairwise adjacent faces from the solids with 11 faces, whose thin plates get four sheets each
date: 2026-12-26
status: done
direction: [DR20]
origin: [I-261226-01, E-261223-05]
tests: [H-261222-01, H-261223-02]
produces: []
preregistered: true
concluded: 2026-12-26
verdict: LOW-YIELD@8.2 core-h, no solid with 13 or 15 faces, both controls valid
---

> Scores T D F G R: 2 2 2 1 2, J 2, exploit | follow-up of item 3 of the [week plan](../../ROADMAP-archive.md#week-plan-15-faces-by-gluing-2026-12-25) | [`PLAN.md`](PLAN.md), runner [`four.py`](four.py), program [`grow.cpp`](../../reviews/2026-12-26-why-the-beam-fits/grow.cpp)

## Goal

A closed polyhedron with 15 pairwise adjacent faces (S1, any genus, one half-turn): the even rule grows by giving a bundle two more sheets, and in every known solid with 11 faces two of the four plates can be as thin as in the rule. Do they take four sheets? One of them alone would give 13 faces ([amendment 1](PLAN.md#1-the-same-step-to-13-faces-2026-12-26-before-the-run)).

## Result

No: no solid with 13 faces in 2.16 million types of planes and none with 15 in 328,000, with both controls valid ([conclusion](CONCLUSION.md)). No exclusion. The way to 13 is closed for planning; whether 15 gets a night with more units is the owner's decision.
