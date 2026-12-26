---
id: E-261226-01
title: Thirteen and fifteen pairwise adjacent faces from the solids with 11 faces, whose thin plates get four sheets each
date: 2026-12-26
status: running
direction: [DR20]
origin: [I-261226-01, E-261223-05]
tests: [H-261222-01, H-261223-02]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 1 2, J 2, exploit | follow-up of item 3 of the [week plan](../../ROADMAP.md#week-plan-15-faces-by-gluing-2026-12-25) | [`PLAN.md`](PLAN.md), runner [`four.py`](four.py), program [`grow.cpp`](../../reviews/2026-12-26-why-the-beam-fits/grow.cpp)

## Goal

A closed polyhedron with 15 pairwise adjacent faces (S1, any genus, one half-turn): the even rule grows by giving a bundle two more sheets, and in every known solid with 11 faces two of the four plates can be as thin as in the rule. Do they take four sheets? One of them alone would give 13 faces ([amendment 1](PLAN.md#1-the-same-step-to-13-faces-2026-12-26-before-the-run)).

## Next

A solid: `candidate-check`, then 19 faces. None with a valid control: the owner decides whether the same run gets a night.
