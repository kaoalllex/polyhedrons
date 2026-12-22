---
id: E-261222-04
title: The rule behind 8, 12 and 16 faces, one corner at a time
date: 2026-12-22
status: running
origin: [I-261222-02, H-261222-04, W:lab_s1_16_genus21, W:fransys_p1]
tests: [H-261222-04, H-261222-02]
produces: [H-261222-05, I-261222-05]
preregistered: true
---

## Goal

Exploit, T/D/F/G/R 2/1/2/2/2, J 2. Find a construction that gives pairwise adjacent faces for infinitely many n, by solving the
corner near one of the two lines alone. Target S1 at any genus. Pre-registered in [PLAN](PLAN.md).

## State after session 1 of 2 (2026-12-22)

* **A closed polyhedron with 24 pairwise adjacent faces**: genus 55, (V, E, F) = (264, 396, 24), three half-turns,
  [witness](../../witnesses/s1_24_genus55.json). EXACT. It was found in a class of planes that the rule below had named in advance.
* **One description of the planes covers 8, 16 and 24 faces.** That it works for every n = 8m is a CONJECTURE (H-261222-05).
* The planned corner design (frame pattern) stops at four lines: C(6, 4) and C(6, 6) had no hit (PLAN, amendments 1 and 2).

## The rule

Take the tetrahedron with the corners V1 = (1, -1, -1), V2 = (-1, 1, -1), V3 = (-1, -1, 1) and (1, 1, 1). Replace the face x + y + z + 1 = 0 by k
planes (1 + u_i) . p + 1 = 0 and the other faces by their images under the three half-turns, n = 4k. Here u_k = 0, and u_i is a vector with the
values s_i (A_i, -1, B_i) at V1, V2, V3; the sizes s_1 > s_2 > ... fall fast. Plane i meets all later planes of its bundle near the line L_i on which
u_i is zero. **Fan**: A_i and B_i fall with i, A_i/B_i and (A_i + 1)/(B_i + 1) grow. So every line cuts off V2 and every two lines meet beyond V1V2.

**Class of a fan**: the sides on which the lines meet the line V1V3, from the farthest crossing to the nearest ("-": beyond V1), then the
orientation of every three lines. The class that works has one "-", which is the farthest, and all triples turned the same way:

| k | n | Classes seen | With a solid | V | Genus | Evidence |
|---|---|---|---|---|---|---|
| 2 | 8 | 2 | both | 24 | 3 | annealing 80 of 80 plane sets, SAT 10 of 10; one solid passes `--all-pairs` |
| 3 | 12 | 4 | none | | | UNSAT-SOLVER on five plane sets per class and on 338 random sets of any two lines |
| 4 | 16 | 16 | `-++`, triple `-` only | 112 | 21 | 12 solids on 22 plane sets; the other 15 classes 0 on 22 each (lowest energy 1.6). [Small planes](formula-16-faces.json), EXACT |
| 5 | 20 | 128 | none found | | | `-+++` stops at 4.2, 108 classes seen briefly (NUMERICAL) |
| 6 | 24 | 1,902 | `-++++`, all ten triples `-` | 264 | 55 | [witness](../../witnesses/s1_24_genus55.json), EXACT; from random cells 3 hits in 14 runs, 50 s on one core |

All three solids obey V = n(n - 2)/2 and genus 1 + n(n - 6)/8 (observed, not proved). Zeros of A_i - B_i and of the triples separate the classes, but a class
is not proved to fix the combinatorial type. The 16-face solids of the rule that were compared are maps 42, 67 and 102 of the known 112.

How it was found: the neighbours of the class `-++` at k = 4 have the lowest energies 1.6 and 2.0. A search over classes at k = 6 found the
same picture around `-++++`, which was then tested directly. The first annealing gave a solid.

**Reading the solids** (`sections.py`, `plate_map.py`, [output for 8, 16 and 24 faces](results/sections.txt)): in the middle of a face of the tetrahedron the solid is k/2 thin
plates, one between sheets 1 and 2, one between 3 and 4, and so on. All plates end at the edge V1V3 and cross the edge V1V2. At V2V3 they end, only the
innermost one may cross. Near V2 the order of the sheets is reversed, and along the edges only a few row patterns occur. This is the start for a proof.

## Tools

`build.sh DIR` builds the engine with fixed planes, `fans.py` surveys and searches classes, `warm.py` moves the lines of a fan and keeps the cells,
`integers.py` finds integer planes with the same signs of all determinants, `nested.py` makes planes from lines, `nest.cpp` is the SAT solver.
`cells.py` makes fans of the working class for any k and writes the signs of their planes, `cells.cpp` anneals the cells for up to 64 planes.
The energies are floating point; only the exact checks count.

## Next (session 2)

1. Describe the cells of the solids with 8, 16 and 24 faces as one pattern in k, then try to prove it for every even k.
2. 32 faces: anneal the class `-++++++` with `cells.cpp` (the old engine stops at 24 planes).
3. Polish the 24-face solid: start from [a thicker one](results/candidate-24-thicker.json) (integers up to 13,792, `--all-pairs` PASS), widen the
   narrowest places with the map unchanged, round, check exactly, then `witnesses.json` and the viewer. The owner sees it locally before it is published.
