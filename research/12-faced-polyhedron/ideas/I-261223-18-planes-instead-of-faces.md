---
id: I-261223-18
title: Planes instead of faces - closed solids on 9, 13 and 15 planes in which every two planes share an edge
date: 2026-12-23
status: parked
origin: [I-261223-17, I-261222-01]
---

**One line**: let a plane carry two faces. Then 9, 13 and 15 planes work as well, and the question about odd n becomes: how many planes must carry two faces?

**Seen** (EXACT by `verify_s1_cells.py` and by a second program, exploratory; [states](../reviews/2026-12-23-fresh-look/near-misses.txt), found in seconds):

| Planes | Pairs of planes with a common edge | V, E, faces | Genus | Planes with two faces |
|---|---|---|---|---|
| 9 | 36 of 36 | 28, 42, 10 | 3 | 1 |
| 13 | 78 of 78 | 74, 111, 15 and 70, 105, 15 | 12 and 11 | 2 |
| 15 | 105 of 105 | 94, 141, 19 | 15 | 4, with a half-turn |

For 15 planes the night of [E-261222-02](../experiments/E-261222-02-fifteen-faces-by-merging/CONCLUSION.md) saw runs with a single double plane (NUMERICAL, states not kept).
These are near-misses, not S1 solids, and say nothing about whether 9, 13 or 15 faces are possible.

**Why it matters**: it is a finer measure than missing pairs, and it has a meaning. Tilt one of two faces that lie in one plane, and n planes with one double plane become n + 1 different planes. So such a solid lies on the edge between n and n + 1 faces, and the merging of [I-261222-01](I-261222-01-merge-swapped-faces.md) is the way back.
**Next**: the smallest number of double planes for every n from 9 to 15, by annealing (an hour). For nine planes the list of all arrangements can answer it exactly if the search allows two pieces in one plane.
**What would kill it** as a way to S1: the number stays at 1 or more for 13 and 15 in a program that reaches 0 for 10, 11, 12, 14 and 16.

2026-12-28: parked: no use for whole faces so far ([strategy review](../reviews/strategy-review-2026-12-28.md)).
