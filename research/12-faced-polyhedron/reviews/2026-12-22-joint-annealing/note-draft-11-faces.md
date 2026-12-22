# Draft note: a polyhedron with eleven pairwise adjacent faces

Draft for the owner, 2026-12-22. Not published. No human has checked it. The tables are generated from `witnesses/s1_11_genus8.json`.

## Statement

There is a closed polyhedral surface without self-intersections in three-dimensional space with 11 faces, each a simple polygon, such that
every two faces share at least one edge. It has 50 vertices, all of degree 3, 75 edges and genus 8. The half-turn
(x, y, z) -> (-x, -y, z) maps it to itself. Of the 55 pairs of faces, 38 share one edge, 14 share two and 3 share three.

If three faces meet at every vertex, some pair must share several edges: one edge per pair would give 55 edges and 110/3 vertices.

## Context

Polyhedra with this property were known to us for 4 faces (tetrahedron), 7 (Szilassi 1977), 8 (Mizhaev, arXiv:2609.17700; Roest and Vigh,
arXiv:2609.32998) and 12 (two solids of genus 11, repository `fransys-code/math-computations`, folder `face-neighborly-polyhedra`). For 8 and 9
faces Mizhaev (arXiv:2611.28066) states that genus at most 3 allows only the two solids with 8 faces. For 12 faces with exactly one common edge
per pair, a preprint claims that no polyhedron exists (Pirozhkov, arXiv:2612.22739).

Searches of arXiv, the web and that repository on 2026-12-22 found no example with 11 faces. One text could not be opened: "Polyhedra with Every
Face Connected to All Others Through Edges" (ResearchGate 393052907, uploaded by F. Pavlov in June 2025). A search excerpt of it names only the
tetrahedron and the Szilassi polyhedron. All this is not a proof of novelty, and the search must be repeated before publication.

## Data

Face i lies in the plane ax + by + cz + d = 0. The half-turn swaps the two faces of a row and fixes face 10.

| Faces | (a, b, c, d) of the first | (a, b, c, d) of the second |
|---|---|---|
| 0, 1 | -5, 2, 3, 1 | 5, -2, 3, 1 |
| 2, 3 | -2, -5, -3, 4 | 2, 5, -3, 4 |
| 4, 5 | 4, 1, 4, 3 | -4, -1, 4, 3 |
| 6, 7 | 1, 2, 2, -3 | -1, -2, 2, -3 |
| 8, 9 | -2, 2, -3, -2 | 2, -2, -3, -2 |
| 10 | 0, 0, -5, -1 | |

Vertex k is the common point of the three listed planes. Vertex k' is its image (-x, -y, z), on the planes with 0 and 1, 2 and 3, ..., 8 and 9 swapped.

| Vertex | Planes | x | y | z |
|---|---|---|---|---|
| 1 | 0, 4, 6 | 15/43 | 139/43 | -82/43 |
| 2 | 1, 4, 5 | 5/52 | -5/13 | -3/4 |
| 3 | 5, 8, 9 | 1/15 | 1/15 | -2/3 |
| 4 | 0, 5, 8 | 1/5 | 3/5 | -2/5 |
| 5 | 0, 1, 8 | 1/3 | 5/6 | -1/3 |
| 6 | 1, 2, 10 | 36/145 | 119/145 | -1/5 |
| 7 | 1, 5, 10 | 4/13 | 63/65 | -1/5 |
| 8 | 0, 6, 10 | 19/30 | 83/60 | -1/5 |
| 9 | 1, 8, 10 | 1/3 | 31/30 | -1/5 |
| 10 | 2, 5, 10 | 16/45 | 7/9 | -1/5 |
| 11 | 5, 6, 10 | 1/7 | 57/35 | -1/5 |
| 12 | 5, 8, 10 | 3/10 | 1 | -1/5 |
| 13 | 1, 5, 8 | 1/3 | 17/15 | -2/15 |
| 14 | 1, 6, 8 | 1/3 | 4/3 | 0 |
| 15 | 2, 5, 9 | 63/32 | -5/8 | 17/16 |
| 16 | 2, 6, 9 | 27/13 | -10/13 | 16/13 |
| 17 | 3, 5, 6 | 139/61 | -57/61 | 79/61 |
| 18 | 3, 6, 9 | 103/49 | -6/7 | 64/49 |
| 19 | 0, 2, 3 | 25/29 | -10/29 | 4/3 |
| 20 | 2, 3, 6 | 5/3 | -2/3 | 4/3 |
| 21 | 2, 3, 9 | 15/7 | -6/7 | 4/3 |
| 22 | 0, 2, 7 | 83/91 | -6/13 | 136/91 |
| 23 | 2, 6, 7 | 1 | -1/2 | 3/2 |
| 24 | 2, 7, 9 | 99/43 | -46/43 | 68/43 |
| 25 | 3, 5, 7 | 39/11 | -7/11 | 29/11 |

Faces as cycles of vertices. The cycles of the faces 1, 3, 5, 7 and 9 follow by the half-turn (k and k' swap).

| Face | Cycle |
|---|---|
| 0 | 5 4 2' 1 8 6' 19 22 14' 13' 7' 9' 5' |
| 2 | 19' 6 10 15 16 20 21 24 23 25' 17' 18' 21' 20' 22 19 |
| 4 | 12' 11' 17' 25' 1 2' 2 4' 3' 15' 10' 7' 13' |
| 6 | 1 25' 23 23' 24' 14 22' 20 16 18 17 11 8 |
| 8 | 9 12 13 14 24' 21' 18' 16' 15' 3' 3 4 5 |
| 10 | 11 12 9 7 10 6 8' 11' 12' 9' 7' 10' 6' 8 |

Pairs with two common edges: 0-4, 0-9, 0-10, 1-5, 1-8, 1-10, 2-6, 2-9, 3-7, 3-8, 4-9, 4-10, 5-8, 5-10. Pairs with three: 2-3, 2-7, 3-6. All other pairs share one edge.

## How to check it

1. Put each vertex into its three plane equations.
2. Consecutive vertices of a cycle share a second plane. This plane is the neighbour across that edge. Collect the neighbours: all 55 pairs occur.
3. In each plane, check that the cycle is a simple polygon.
4. Two faces in different planes can meet only on the common line of the planes. On each of the 55 lines list the segments in which the two faces meet
   the line. They may overlap only in the common edges and touch only at common vertices.
5. Count V - E + F = 50 - 75 + 11 = -14 and check that the faces are connected through edges. The genus is 8.

`verification/verify_candidate.py FILE --all-pairs` and `witnesses/verify_s1_cells.py FILE` do this in exact arithmetic with separate code: the first
from the face cycles, the second from the set of cells of the plane arrangement that forms the solid. A third program was written from the definitions
alone by a separate AI agent (`reviewer/exact_check.py`).

## How it was found

A random search changed the planes and the choice of solid cells at the same time, under the half-turn symmetry. The measure to minimize counted
missing pairs, faces in several pieces, holes and bad vertices. Three hits came from about 4e10 steps, all in one family: on the first planes found,
16 solids of 10 types differ only by four independent changes of a few edges. The planes were then moved and rounded to integers.

## Before publication

* A check by a human who did not take part. A new search for earlier examples.
* A decision on the place (repository release with a DOI, arXiv), the authors and the statement on the use of AI: search, code, checks and
  this text were produced by AI sessions under the owner's direction.
* Not claimed: anything about 9, 10 or more than 12 faces, minimal genus, or the 12-face problem in which every pair shares exactly one edge.
