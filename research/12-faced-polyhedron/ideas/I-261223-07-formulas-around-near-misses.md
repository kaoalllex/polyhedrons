---
id: I-261223-07
title: Formulas around near-misses - annealing finds the region, a solver finds the solid
date: 2026-12-23
status: tried
origin: [E-261223-03, E-261223-01, E-261222-02]
---

Joint annealing moves one plane or one cell at a time and stops one step before a solid thousands of times. The one-formula program of E-261223-01 decides all cells at once, but it is lost when all signs of the plane arrangement are free.

**Idea.** Take the planes of a near-miss, keep the signs of all determinants of four planes except the K orbits closest to zero, leave all cells free and ask the solver. That searches up to 2^K neighbouring arrangements at once. A solution is turned into planes by a fit that starts from the planes of the near-miss.

**Control** (E-261223-03, stage 2, one core). 11 faces, half-turn, K = 60 of 250 orbits, 20 s each: 1 of 16 near-misses has solutions, 108 of them, and 72 become solids that pass both exact checks. They have the three face maps that annealing found in the same pilot. The formulas took 4 core-minutes and the planes 4 more;
annealing needs 8 to 17 core-minutes per solid from merged starts and about 111 from random starts (3 solids in 333, recounted from the logs; an earlier version said 70). These near-misses came from merged starts, so they lie near known solids; a control from random starts is still missing.

**Small neighbourhoods are better** (2026-12-23, exploratory, [log](../experiments/E-261223-03-thirteen-faces-threefold/results/stage3-sizing.log)). The solution of the near-miss above lies already within the 22 closest orbits. On the same 140 states with 8 faces and no symmetry
K = 8, 16, 24, 32 solve 1, 1, 5, 12 at 0.1 to 2.3 core-seconds each. So one should try every near-miss with a small K instead of a few with K = 60.

**Next.** A runner that alternates both steps for 13 faces (rotation by 120 degrees and half-turn), 15 faces and 9 faces without symmetry; the control with 11 faces from random starts beside it. Free also the best choice of K, and near-misses of higher energy as starts.
**What would kill it**: no gain over annealing at 11 faces from random starts.

2026-12-23, control run of 25 min ([conclusion](../experiments/E-261223-03-thirteen-faces-threefold/CONCLUSION.md)): at 8 faces the formulas are 1.9 times as fast as annealing (3 was asked), at 11 faces one solid each, at 10 and 13 none. Useful as a tool, no reason for a night.
