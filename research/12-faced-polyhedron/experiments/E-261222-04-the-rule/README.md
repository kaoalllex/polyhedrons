---
id: E-261222-04
title: The rule behind 8, 12 and 16 faces, one corner at a time
date: 2026-12-22
status: done
origin: [I-261222-02, H-261222-04, W:lab_s1_16_genus21, L:fransys2026]
tests: [H-261222-04, H-261222-02, H-261222-05, H-261222-03]
produces: [FD13, H-261222-05, I-261222-05, I-261223-01, I-261223-02, W:lab_s1_10_genus6, W:lab_s1_12_genus10, W:lab_s1_14_genus15]
preregistered: true
concluded: 2026-12-23
verdict: a rule for every even number of faces n >= 8, PROVED-1; solids up to 24 faces EXACT
---

## Goal

Exploit, T/D/F/G/R 2/1/2/2/2, J 2. Find a construction that gives pairwise adjacent faces for infinitely many n, by solving the
corner near one of the two lines alone. Target S1 at any genus. Pre-registered in [PLAN](PLAN.md). Done in two sessions, see [CONCLUSION](CONCLUSION.md).

## Result

**For every even n >= 8 there is a closed polyhedron with n pairwise adjacent faces** (S1), of genus (n - 2)(n - 4)/8. One formula gives the planes and the cells; no search.
[PROOF](PROOF.md), PROVED-1: written by an AI session, read in three rounds by a second AI system ([REVIEW](REVIEW.md)), by no human. First new counts: 10 and 14 faces; 12 faces at genus 10 (before: 11).
Solids to look at, EXACT: [10 and 12 faces](../../witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope), [24 faces](../../witnesses/s1_24_genus55.json) (session 1, found by annealing).

## The rule

Replace the four faces of a tetrahedron by bundles of k0, k1, k2, k3 nearly equal planes, all kX even. With the barycentric coordinates L0, ..., L3 and XOR on the indices the sheets of the bundle X are

    h(X, i) = LX + eps delta^(i-1) ((f_i + g_i) L(X^1) - (1 - f_i) L(X^2) + f_i L(X^3))  for i < kX,     h(X, kX) = LX,
    g_1 = -1/10,  g_i = 3/2 - 1/i for i > 1,  f_i = 9/10 - g_i/5 + g_i^2/100,      eps and delta small (1/100 is enough for all sizes tried up to 24 faces).

Read off for every bundle the first sheet x that has the cell on its outer side. The bundle is in the state O (x = 1), W (x even), C (x odd, > 1) or I (none). A cell is solid if no bundle is C, each of
the pairs {0, 3} and {1, 2} has a W or is I, I, and not all four are I. So n = k0 + k1 + k2 + k3; the sizes (n - 6, 2, 2, 2) are enough for every even n >= 8.

    python3 rule.py 4,2,2,2 OUT.json          # planes and cells of one solid
    python3 rule.py battery 24                # all 81 sizes from 2, 4, 6 with 8 to 24 faces: exact check, V and genus

With the sizes (2, 2, 2, 2) the formula gives the map of the Röst–Vígh polyhedron; the one of Mizhaev, the other known solid with eight faces, is not in the series ([`eight_faces.py`](eight_faces.py), exact, 2026-12-24).

With an odd size the same formula fails: the last sheet of an odd bundle carries three pieces and misses the first sheet. (3, 2, 2, 2) has nine faces and 35 of 36 pairs (checked, not a solid).

### How it was found: classes of fans (session 1)

Session 1 used the corners V1 = (1, -1, -1), V2 = (-1, 1, -1), V3 = (-1, -1, 1) and (1, 1, 1) and only the sizes (k, k, k, k) with three half-turns. The sheets of one bundle meet in k - 1 lines, the *fan*. A sheet i has the
values s_i (A_i, -1, B_i) at V1, V2, V3. **Fan**: A_i and B_i fall with i, A_i/B_i and (A_i + 1)/(B_i + 1) grow. So every line cuts off V2 and every two lines meet beyond V1V2. The formula above is one such fan (exact check up to i = 199).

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

## Odd numbers of faces (exploratory)

Not in the plan, session 2, a few core-minutes each on one or two cores. No hit. Every UNSAT is UNSAT-SOLVER for one set of planes, never an exclusion.

| Question | Tool | Result |
|---|---|---|
| Do the known odd solids have bundles? | `odd/insep.py` | no: the registered 11-face solid and P1, P2 (12 faces) have no two planes that no vertex separates; the solids of the rule do |
| One plane becomes two, only the thin layer free | `odd/thin.cpp` | 8 to 9: 0 of 19,465 lines; 10 to 11: 0 of 7,317 |
| One plane becomes three, thin layer free | `odd/thin.cpp` | 7 to 9: 0 of 312,020 pairs of lines (270 solids of Szilassi type). Control 8 to 10: 9 solids of 132,778 |
| One plane becomes three as in the rule (below, empty, below, above) | `odd/triple.cpp`, no solver | 11 to 13: 0 of 1.96 million line pairs (registered solid and 16 others); 12 to 14: 0 of 1.10 million (16 solids); 7 to 9: 0 of 6.39 million (15,978 solids of Szilassi type). Control 8 to 10: 1,489 solids in 6.0 million |
| The planes of a solid and one more anywhere, all cells free | `odd/extra.cpp` | 8 + 1: 0 of 728; 10 + 1: 3 UNSAT, 103 UNKNOWN. Control 7 + 1: 10 solids of 13,849 |
| Random bundles near a tetrahedron, all cells free | `odd/odd.cpp` | (3, 2, 2, 2): 0 of 710. Controls: (2, 2, 2, 2) 3 of 7,241; (4, 2, 2, 2) 0 of 86, too few |

**Two reasons why the rule stays even** (PROVED-1, elementary):

* **Parity.** For small eps the solid is, up to thin layers, the tetrahedron or nothing, since every other cell of the four planes is unbounded. So at a general point of a face of the tetrahedron the number of visible sheets is odd in the first case, even in the
  second, for all four faces alike. If all sheets are visible at one point of each face, n is even. An odd solid near a tetrahedron must hide a sheet in a part of the face.
* **Dividing a face.** Let a solid with n + 1 pairwise adjacent faces come from one with n such faces by replacing a plane X, with the face Q, by two planes close to it, and by changing only the cells between them. Then Q has at least 2n - 4 edges, or one of the two new faces lies
  outside Q. *Proof.* Call A and B the parts of X covered by the two new faces. Where only one of them is present, X was on the boundary: A and B differ exactly by Q. A part of A and B outside Q cannot cross the common line of the two planes, and it is joined to Q in at most
  one of the two faces, because Q has the solid on one side only; so it is all of the other face. If there is no such part, A and B divide Q by one path. It uses the common line once, because the two faces must meet, and otherwise only extended edges of Q, at its ends.
  Counting edges gives |A| + |B| = |Q| + 4, and |A|, |B| >= n.
  In the solids of the rule no face has more than 2n - 6 edges (counted from the vertex list of the proof for the 637 sizes with all kX <= 14).

## Tools

`rule.py`, `proof_check.py`, `local_check.py`, `reviewer/referee.py`: the rule and its checks. Session 1: `build.sh DIR` builds the engine with fixed planes, `fans.py` surveys and searches classes, `warm.py` moves the lines of a fan and keeps the cells,
`integers.py` finds integer planes with the same signs of all determinants, `nested.py` makes planes from lines, `nest.cpp` is the SAT solver. `cells.py` makes fans of the working class for any k and writes the signs of their planes, `cells.cpp` anneals the
cells for up to 64 planes. `odd/`: small programs for odd n, built with `clang++ -O3 -std=c++17 -w X.cpp libcadical.a`. Energies are floating point; only the exact checks count.

## Next

1. Viewer: the polished solids with 10, 12 and 14 faces are in it since 2026-12-23. [What was learned about the sizes](../../reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid).
2. The 24-face solid stays too thin to show: polishing with three half-turns stops at 2.3e-6 of the diameter (from [a thicker start](results/candidate-24-thicker.json); three runs of 40 to 50 s, two seeds and two temperatures, the same value), the one of the rule did not start at all. Not tried: the sizes (10, 2, 10, 2) and (8, 4, 8, 4).
3. Odd n: [I-261223-01](../../ideas/I-261223-01-odd-bundles-near-a-tetrahedron.md), [I-261223-02](../../ideas/I-261223-02-divide-a-large-face.md).
