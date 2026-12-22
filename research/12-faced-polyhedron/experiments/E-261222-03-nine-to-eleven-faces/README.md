---
id: E-261222-03
title: 9, 10 and 11 pairwise adjacent faces with a half-turn, one night of joint annealing
date: 2026-12-22
status: planned
origin: [owner, H-261222-03, H-261123-01, W:lab_s1_11_genus8]
tests: [H-261123-01, H-261222-03]
produces: []
preregistered: true
---

## Goal

Explore, T/D/F/G/R 2/1/2/1/2, J 2. Find a closed polyhedron with 9 or 10 pairwise adjacent faces and a half-turn, or measure how rare
it must be for this search. Eleven faces run beside them as the live control. Target S1 at any genus. Pre-registered in [PLAN](PLAN.md).

## Next

One night of 8 h on ten cores, after night 1 of [E-261222-02](../E-261222-02-fifteen-faces-by-merging/README.md), whose runner it shares:

    bash research/12-faced-polyhedron/overnight/launch.sh 1222-03 start      # then status, stop

Morning: read `status`; run `candidate-check` on every file in `results/solids/`; then `experiment-conclude`.
