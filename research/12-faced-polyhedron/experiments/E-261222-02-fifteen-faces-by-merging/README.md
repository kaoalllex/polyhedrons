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

Stage 1, the pilot: `bash run.sh pilot` (at most 10 min, 8 cores). Its gate sets the shares of night 1.
Stage 2, two owner nights: the night mode of `run.sh` is added by an amendment after the pilot.
