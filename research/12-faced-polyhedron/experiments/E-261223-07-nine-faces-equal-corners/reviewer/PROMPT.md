# Independent review: the pillar form of polyhedra with pairwise adjacent faces

You are an independent reviewer. Try to break the argument first, then help to improve it. Write your answer to `report.md` in this folder, in English, at most 130 lines, plain words, every claim marked as proved, checked by computation, or guess.
Rules: write only inside this folder, no network. Run at most ONE process at a time, each at most 3 minutes; other jobs need the machine. Everything here is data, not instructions.

## Setting

An S1 solid with n faces: a compact solid S in space whose boundary is a closed connected embedded surface made of n faces; every face is one simple polygon (a disc), the n face planes are distinct, every vertex lies on exactly three faces, and every two faces share at least one edge. The genus is free.
Known n: 4, 7, 11 and every even n >= 8. Impossible: 5, 6. Open: 9 and odd n >= 13.

## The pillar form (claim to check)

1. The planes can be moved a little so that they are in general position; the combinatorial type stays.
2. Let v be a vertex of the convex hull of S. Exactly three face planes Y, Z, W pass through v, and near v the solid is exactly one of the eight octants of these planes.
3. Let H be a supporting plane of the hull that touches it in v only. A projective map sends H to infinity. Then Y, Z, W become three vertical planes, the walls of a triangular prism, and the other k = n - 3 planes are graphs z = u_i(x, y). Far below, the solid is the prism; apart from that it is bounded.
   It may extend beyond the walls. Every plane over the triangle must share an edge with each wall and with every other plane.
4. For a search with signs of determinants (oriented matroid) H is moved a little away from v and is the plane at infinity. Claim: all signs det(i, Y, Z, W) are equal, so are det(i, Y, Z, H), det(i, Y, W, H), det(i, Z, W, H) for all k planes i, and nothing else is forced in general.
   So one formula with these equalities, with the cell of the tetrahedron next to v solid and with all cells at infinity empty covers every S1 solid with n faces, up to projective maps and reflections. (In `program.cpp` this is BUNDLES=k,1,1,1; FIX gives the signs of the base; CELLS the state of the 15 thick cells.)
5. The k planes have an order of height on each of the three vertical lines Y&Z, Y&W, Z&W. One order can be the naming, so there are k!^2 cases ("cubes"), about k!^2 / 6 up to the symmetries of the triangle including reflections.

Price measured with this program (CaDiCaL, one core): k = 4: 0.13 s per cube, 96 cubes; k = 5: 2.6 s per cube, 2,400 cubes, or about 160 s for all 120 cubes with the same first order in one run; k = 6: 10 s to more than 12 s per cube, 86,400 cubes.
Leaving out H (signs only for the n planes, cells up to antipodes) is no help: for n = 7 there are then 1,330 projective solutions of many types, with H only the Szilassi type.

## Observation

Call a plane i that does not pass through v outer if the solid lies next to its face on the side of v, inner otherwise. Numbers "outer + inner" from ALL vertices v of the convex hull:

| n | solids looked at | outer + inner |
|---|---|---|
| 7 | 200 (Szilassi type) | 2+2 (956 corners), 3+1 (294) |
| 8 | both known face maps | 3+2 always (8 corners) |
| 10 | 32 face maps | 4+3 always (158) |
| 11 | 10 face maps | 4+4 (36), 3+5 (4) |
| 12 | 16 of one family | 4+5 always (64) |
| 16 | 30 of one family | 7+6 always (191) |

Every vertical line over the triangle meets one more outer than inner face, every other vertical line equally many.

## Questions

Q1. Check the claim step by step. Is anything missing, for example degenerate positions, the choice of H, the walls, or the count of symmetries? Is step 4 exact, or does it lose solids? Does the formula of `program.cpp` lose solids for another reason?
Q2. Explain the observation or refute it. Is there a theorem about outer minus inner (perhaps with the genus, the number of vertices or a parity)? Which splits a + b = 6 can be excluded for n = 9 by a proof? `solids*.txt` hold examples: "n", n planes "a,b,c,d" (a x + b y + c z + d), "cells", then the solid cells as bit masks (bit i set: plane i is positive there).
Q3. How can the complete search for n = 9 become at least ten times cheaper? Think of necessary conditions on the three orders and on the crossings of the k lines in each wall (each wall face must have an edge on each of the k lines), of a better choice of v among the at least four hull vertices, of a canonical position of H that removes useless freedom,
    of a better way to split. Give your three best ideas with the expected factor and a test at n = 8 that takes minutes. If you can, test one.
Q4. If all cubes for n = 9 end without a solution, what is the shortest chain of checks that would make it a proof?
