---
id: I-261222-01
title: Merge two swapped faces of a symmetric solid to lose one face
date: 2026-12-22
status: open
origin: [owner, W:lab_s1_16_genus21, W:lab_s1_11_genus8]
---

Take a solid with 4k pairwise adjacent faces and three half-turns. Keep one half-turn. Replace a face and its image by
one plane across the axis and start the joint walk over planes and cells there. A hit has 4k - 1 pairwise adjacent faces.

Why it might help: the step from 12 to 11 faces gave 2 hits in 2.6e9 steps, random starts 3 in 4.1e10
([log](../reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log), NUMERICAL, few hits).
The start keeps most adjacencies of a valid solid.

Cheapest test: 16 to 15 faces from the 2688 start states of the known 16-face family,
[E-261222-02](../experiments/E-261222-02-fifteen-faces-by-merging/).
