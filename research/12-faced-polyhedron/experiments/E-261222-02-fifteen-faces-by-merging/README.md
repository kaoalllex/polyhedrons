---
id: E-261222-02
title: 15 pairwise adjacent faces by merging, and new 16-face families
date: 2026-12-22
status: running
origin: [I-261222-01, H-261222-01, H-261222-02, W:lab_s1_16_genus21]
tests: [H-261222-01, H-261222-02]
produces: []
preregistered: true
---

## Goal

Exploit, T/D/F/G/R 2/2/2/2/2, J 2. Find a closed polyhedron with 15 pairwise adjacent faces, starting from 16-face solids
in which two swapped faces are merged, and find 16-face solids outside the known family. Target S1 at any genus.
Pre-registered in [PLAN](PLAN.md). Engine and tools: [joint annealing](../../reviews/2026-12-22-joint-annealing/README.md).

## Next

Pilot done ([amendment 1](PLAN.md#amendments)): no near-miss at 15 faces, controls as expected. Night 1 is ready, 8 h on ten cores:

    bash research/12-faced-polyhedron/overnight/launch.sh 1222-02 start      # then status, stop

Morning: read `status`; run `candidate-check` on every file in `results/solids/`; walk 40 s from every 16-face solid with a new map
([command](../../reviews/2026-12-22-joint-annealing/README.md)); then amendment 2 with `night2.json`, merged starts from the new families.
Both nights use the same three words. Units already recorded are never repeated.
