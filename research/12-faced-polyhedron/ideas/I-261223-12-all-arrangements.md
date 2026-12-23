---
id: I-261223-12
title: Go through all arrangements of planes instead of all positions
date: 2026-12-23
status: tried
origin: [I-261223-10]
---

A solid with n faces in general position lives in a simple arrangement of n planes. Their number is known and small for few planes (uniform oriented matroids of rank 4 up to names and orientations): 11, 2,628 and about 9.3 million for n = 7, 8, 9 ([Fukuda, Miyata, Moriyama](https://arxiv.org/abs/1204.0645), Table 1, gives 9,276,601 for nine; [another paper](https://arxiv.org/abs/2303.14212) gives 9,276,595 for the dual case).
So the question "which solids with n pairwise adjacent faces exist, of any genus" is a finite list of small questions: which of the C(n, 3) + n cells are solid.

* A small program finds 1, 1, 11, 2628 again in 0.3 s by adding one plane in all possible ways.
* **Seven faces**: exactly one of the 11 arrangements has a solid, and exactly one: the Szilassi polyhedron (exploratory, 2.6 s for all).
* **Eight faces**: about 2.6 s for one arrangement, 2 core-hours for all: exactly two solids ([E-261223-08](../experiments/E-261223-08-all-solids-with-eight-faces/CONCLUSION.md)).
* **Nine faces**: about 83 million one-plane extensions of the 2,628 arrangements, easy to list, but one arrangement takes about 40 s (three random ones), so 9.3 million need about 100,000 core-hours. It needs a test for one arrangement that takes about 10 ms.

**What would make nine faces possible**: a fast necessary condition that empties most arrangements at once. Candidates: the monotone rule with the plane at infinity; polygons matched along the lines of two planes. A plain table of all polygons that touch all other lines is too long for nine faces: about 3,200 for six lines, 94,000 for seven and 4.6 million for eight lines in one arrangement each (counted). For eight faces it would be an independent check of the list.
**What would kill it**: no test below 100 ms.
