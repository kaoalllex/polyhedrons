---
id: I-261223-06
title: Two frames - a solid with eight or more faces as 4 + 4 + r
date: 2026-12-23
status: tried
origin: [E-261223-01, E-261222-04]
---

**Frame.** Take four face planes with outward vectors w1..w4 and the plane at infinity w5 = (0, 0, 0, 1), any four of the five independent. They have one relation c1 w1 + ... + c5 w5 = 0. Write any other
face plane as e = x1 c1 w1 + ... + x5 c5 w5; the five numbers x are fixed up to one common summand, so their order means something. The sign of det(e, wi, wj, wk) is given by the order of the two numbers
that are left out, so the order says how e lies relative to the ten points of the five planes. The four planes are a frame if all other face planes have the same order or exactly the reversed one.

**Harmless flip.** Where a plane, or the plane at infinity, carries nothing of the solid, it may be moved across the common point of three other planes. The solid stays the same; only the arrangement around it changes.

**Observation** (exact signs, [log](../experiments/E-261223-02-growth-over-two-frames/results/known-solids.log)). Of 1,082 recorded sets of planes of solids with 8 to 32 pairwise adjacent faces 1,065 have two frames without a common plane, so n = 4 + 4 + r;
the other 17 (12 with 11 faces, 5 with 12) get them after 2 to 6 harmless flips.

**Control: this says something for eight faces only.** Random planes have two such frames too, more often the more planes there are: 1.6 % of the sets of 8 planes, 5 % for 9, 10 % for 10, 22 % for 11, 32 % for 12, 75 % for 16. With eight faces all 868 recorded sets have them,
but they belong to only two solids; other polyhedra with eight faces have them in 16 of 1,325 cases. With 11 faces it is 21 of 33 against 22 %, with 16 and more no surprise at all.

Corrected 2026-12-23, 08:00: the first version (62 solids, "every one has two frames", no control) called this a common structure of all solids.

**Use.** (1) With eight faces, the class "two frames" is completely searched: only the two known solids ([E-261223-02](../experiments/E-261223-02-growth-over-two-frames/CONCLUSION.md)). (2) The same search with nine faces would take more than 1,000 core-hours: not proposed.
(3) Growth from 11 to 13 faces over the same frames: too large for the present formulas.
