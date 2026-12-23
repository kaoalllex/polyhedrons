---
id: I-261222-02
title: One turn per pencil, a rule for n = 4K faces
date: 2026-12-22
status: tried
origin: [owner, W:lab_s1_16_genus21, L:fransys2026]
---

Half of the planes pass almost through one line, half through another. Between the two lines the solid is a grid pattern times
an interval, near each line it is a *corner*: a few moving lines in the plane, cut by fixed walls. In the 8-face solid one turn of
four lines in the central layer makes all pairs of a pencil adjacent
([notes](../reviews/2026-12-22-joint-annealing/two-pencils/NOTES.md), CONJECTURE for more lines, two gaps open there).

Why it might help: the two corners are independent once the grid pattern is fixed, so a solid with 2m faces becomes a
problem with m lines. If one design works for every even m, it gives infinitely many n.

Cheapest test: solve one corner alone with the frame pattern for m = 4, 6 and 8, [E-261222-04](../experiments/E-261222-04-the-rule/).

2026-12-22: tried in E-261222-04. The frame pattern stops at four lines (no hit with six, UNSAT-SOLVER per arrangement type). The rule for every even n came from another limit, four bundles of planes (I-261222-05).
