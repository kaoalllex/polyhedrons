---
id: E-261223-03
title: 13 pairwise adjacent faces with a rotation by 120 degrees, joint annealing
date: 2026-12-23
status: running
origin: [H-261223-02, E-261222-02]
tests: [H-261223-02]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 1 2, J 2, explore | budget: 40 min on 8 cores in a session (pilot), then one owner night of 8 h on 8 cores.

## Goal

Find a closed polyhedron with 13 pairwise adjacent faces (SPEC S1, any genus), or measure how rare it must be for this search. 13 is the smallest odd number above 11, no solid is known there, and little was tried: 23 core-minutes of annealing in this class and two short formula runs.
Pre-registered in [PLAN](PLAN.md). Runner and engine are those of [E-261222-02](../E-261222-02-fifteen-faces-by-merging/README.md).

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-03 start 8      # then status, stop

Morning: read `status`; run `candidate-check` on every file in `results/solids/`; then `experiment-conclude`.
