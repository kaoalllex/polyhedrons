# Nine pairwise adjacent faces: a complete computer search finds none

**Result.** A list of 9,276,595 arrangements contains every way in which nine planes in general position can lie. Two programs went through the whole list. No arrangement carries a solid with nine faces in which every two faces share an edge, whatever the number of holes.
If the argument, the list of arrangements and one of the two programs are right, there is no such solid.

**Status.** This is the result of a complete search, not yet a theorem.

* The argument is PROVED-1 ([what this means](README.md#how-sure-is-this)): written by an AI system, read by no person.
* The searches leave no certificate that a separate checker could read. In our [ledger](../research/12-faced-polyhedron/STATUS.md) (section 3ci) the result has the label UNSAT-SOLVER.
* The two searches have different authors. They share only the list of arrangements and the code that reads the cells from it, and a third program has checked both (Fact 3).

The question is the one with **at least one** edge for every two faces. The strict problem with 12 faces and **exactly one** edge is [a different one](README.md#the-strict-12-face-problem).

**The idea.** Nine planes cut space into cells, and a solid is a choice of cells. For each way in which nine planes can lie, the programs ask which cells can belong to the solid. Every choice breaks one of the rules of section 3.

## 1. The solid and its planes

A solid S is meant as [here](README.md#the-solids): bounded by one closed surface that does not pass through itself, every face a polygon without holes, different faces in different planes, exactly three faces at every vertex. Now let it have nine faces, every two with a common edge.

**Holes.** V vertices, E edges, g holes: 3V = 2E and V - E + 9 = 2 - 2g, so E = 21 + 6g. There are 36 pairs of faces, so E >= 36 and **g >= 3**.

**General position.** The three planes at a vertex have only this point in common. Otherwise they would share a line, the three edges at the vertex would lie on it, and two of them would overlap. So the vertices move only a little when the planes move a little, and
the surface keeps its faces and edges and does not touch itself ([Lemma L1](../research/12-faced-polyhedron/experiments/E-261116-09-uniformity-perturbation-lemmas/LEMMAS.md)). Write plane p as h_p · (x, y, z, 1) = 0 with a vector h_p in R^4, and let h_9 = (0, 0, 0, 1) stand for infinity. A determinant of
four of the ten vectors h_0, ..., h_9 is not zero for all positions, so after a small move none of them is zero. We assume this from now on.

**The cone.** Replace the point (x, y, z) by the ray through (x, y, z, 1). The planes become hyperplanes through the origin of R^4, and S becomes a closed cone K. Without the origin, K lies in the open half-space h_9 > 0, because S is bounded. "Point" now means a ray.
The nine hyperplanes cut R^4 into open convex cones, the **cells**; a cell is given by its nine signs. With a cell c, its opposite -c is a cell too. The surface lies in the hyperplanes, so every cell is either inside K (**solid**) or outside (**empty**).

**Sides.** Near an inner point of the face p the solid lies on one side of the plane p. It is the same side along the whole face, because the inside of a polygon is connected. Choose the sign of h_p so that this side is positive. P(c) is the set of planes that are positive on the cell c.

## 2. All arrangements

Let x(a, b, c, d) be the sign of the determinant of h_a, h_b, h_c, h_d. The 126 signs for a < b < c < d decide everything we need:

**Lemma 1 (cells).** A pattern q of nine signs is *not* a cell exactly if there are five planes whose linear dependency has the same signs as q, or as -q, at these five planes.

*Proof.* By Gordan's theorem q is not a cell exactly if a sum of non-negative multiples of the vectors q_i h_i, not all zero, is 0. Take such a sum with as few terms as possible. Any four of the vectors are independent, so it has five terms, and its coefficients are, up to a common factor, those of the only dependency of these five vectors. QED

The coefficients of this dependency are determinants of four of the five vectors with alternating signs, so x gives their signs.

**Lemma 2 (walls, segments, corners).** Let Z be one, two or three planes and u signs for all other planes. There is a point on all planes of Z with the signs u outside Z exactly if all 2, 4 or 8 patterns that complete u are cells.

*Proof.* At such a point the planes of Z are independent, so all combinations of their signs occur next to it. For the other direction, the cone of all points with the signs u is open and convex, and so is its image under the map y -> (h_z y), z in Z. The image meets every orthant. If it missed 0, some
linear function would be >= 0 on it, but this function is negative on one of the orthants. QED

So the pieces of the arrangement can be read from the list of cells: the **walls** (parts of one plane), **segments** (parts of the line of two planes) and **corners** (points of three planes). The cells **around** a piece are the 2, 4 or 8 cells of Lemma 2. On the line of two planes, a circle of rays, there are 14 corners: 7 and their opposites.

**The list.** The signs satisfy the Grassmann-Pluecker relations: x(a,b,c,d) x(a,b,e,f), -x(a,b,c,e) x(a,b,d,f) and x(a,b,c,f) x(a,b,d,e) are not all equal, because the products of the determinants have the sum 0. Call every solution of all these relations a *sign map*.
New names for the planes, turning planes over (h_p -> -h_p) and a change of all signs lead from one sign map to others of the same *type*. The cells change in the same way (names and signs of the planes) or not at all. Our list has 9,276,595 sign maps. (For specialists: the reorientation classes of uniform oriented matroids of rank 4 on nine elements.)

**Fact 3 (checked by computation).** Every sign map of nine planes has the type of exactly one entry of the list, and the cells used by the searches are those of Lemma 1.

The program [shared_check.cpp](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/shared_check.cpp) shows this. It calls the code of the searches only to test it. All entries satisfy the relations, and no two have the same type, because their normal forms are different. To see that no type is missing, it counts.
Let R(n) be the number of sign maps for n named planes, where turning over and the change of all signs do not count as different.

* A type with s symmetries (renamings that give back the same map, up to turning over and all signs) belongs to n!/s of them. So R(9) is the sum of 9!/s over all types.
* For n >= 5 only two ways of turning old planes over keep a sign map up to a change of all signs: none of them or all. Each of the two changes the signs of a new plane all together or not at all. So a sign map on n planes that can be extended in e ways gives e/2 of the maps counted by R(n + 1), and R(n + 1) is the sum of n!/s · e/2 over the types of n planes.

Starting from the only type of five planes, the program finds all extensions and the types of 6, 7 and 8 planes: 1, 11 and 2,628. This gives R(9) = 3,364,657,490,880. The sum of 9!/s over our list is the same number, so the list is complete. The number of types agrees with [Theorem 4.2 of this paper](https://arxiv.org/abs/2303.14212), which counts the dual objects. [Another paper](https://arxiv.org/abs/1204.0645) has 9,276,601 in its Table 1; our count does not confirm that number.

Some entries do not come from real planes. This does no harm: the searches only have more to do.

## 3. What every solid satisfies

**Lemma 4 (upwards).** If c is solid and c' is a cell with P(c) contained in P(c'), then c' is solid.

*Proof.* Choose points of c and c' such that the shorter arc between their rays meets no intersection of two planes. It crosses every plane at most once, and only from the negative to the positive side. Suppose it leaves K. This happens at an inner point of one face p, and near this point K is the positive side of p. So the arc
crosses p from the positive to the negative side, a contradiction. QED

So K contains the whole closed cone D(c) of all points where the planes of P(c) are >= 0: near each of its points there are cells c' as in the lemma.

**Lemma 5 (no opposite points).** K does not contain two opposite points. Therefore:
(a) the opposite of a solid cell is empty; (b) a solid cell has at least four positive planes; (c) if v is a point of D(c) and c is solid, all cells around -v are empty; (d) on the line of two planes, all corners that belong to K are among 7 consecutive ones.

*Proof.* h_9 > 0 on K. (b) With three planes or fewer, D(c) contains a line through the origin. (c) Otherwise v and -v would both lie in K. (d) h_9 is not 0 at a corner, and it is positive on one half of the circle. QED

**Lemma 6.** No cell lies on the positive side of all nine planes.

*Proof.* Such a cell c would be solid by Lemma 4. Take a point x in c and a point y in any solid cell c'. All planes of P(c') are positive on the segment from x to y, so the segment lies in D(c'), which is part of K. So S is star-shaped and has no holes, but g >= 3. QED

**Lemma 7 (Euler sum).** Around every wall, segment and corner there is one *lowest* cell, on the negative side of all planes through the piece. Give a cell the weight

    w(c) = 1 - (walls) + (segments) - (corners),   counting only the pieces around which c is the lowest cell.

Then the sum of w(c) over all solid cells is 1 - g, so it is at most -2.

*Proof.* A piece lies inside S (not on the surface) exactly if all cells around it are solid. By Lemma 4 this is so exactly if its lowest cell is solid. So the sum over the solid cells is the sum of -(-1)^dim over all pieces inside S, the cells included. The pieces of S are open convex polytopes that form a cell
complex, so this is -(chi(S) - chi(surface)) = -((1 - g) - (2 - 2g)) = 1 - g. QED

**Lemma 8 (faces).** A wall of plane p belongs to the face exactly if the cell above it is solid and the cell below it is empty; otherwise the two cells have the same state. Any two walls of the face are joined by a chain of walls of the face in which neighbours share a segment. The same holds for the walls of p that do not belong to the face.

*Proof.* The cell above empty and the cell below solid is impossible by Lemma 4. In the sphere of all rays of plane p the face is one closed disc. Its inside and its complement are connected, and they stay connected without the finitely many corners. A path that avoids the corners goes from wall to wall through segments. QED

**Lemma 9 (pairs).** On the line of every two planes there is a segment around which the cell ++ is solid, the cell -- is empty, and the cells +- and -+ have the same state.

*Proof.* Take an inner point of a common edge that lies on no third plane. An edge has two faces, and they lie in different planes, so one or three of the four cells are solid. Lemma 4 leaves only the two cases of the statement: only ++ is solid, or only -- is empty. QED

**Lemma 10 (corners).** At a corner it does not happen that the three cells with two plus signs are solid and the three cells with one plus sign are empty.

*Proof.* Otherwise the face in each of the three planes has exactly two opposite quarters at this point. But a polygon has at each of its points everything, one half or one sector. QED

## 4. The two searches

By section 2 the planes of a solid have the type of an entry of the list, and it remains to say which side of every plane is the positive one. The opposite side for all nine planes describes the opposite cone, that is the same solid. So for every entry there are 256 choices, without those that Lemma 6 excludes. For each choice the programs look for all sets of solid
cells that satisfy the lemmas. They take an undecided cell, try it as solid and as empty, draw all conclusions, and leave the branch when a rule is broken. So no set is lost.

| Rule | From | Program 1 | Program 2 |
|---|---|---|---|
| Above a solid cell everything is solid, below an empty cell everything is empty | Lemma 4 | yes | yes |
| Opposite of a solid cell; cells with at most three positive planes | Lemma 5 a, b | yes | yes |
| Cells around -v, for a corner v of a solid cell (program 1) or of its cone D(c) (program 2) | Lemma 5 c | yes | yes |
| 7 consecutive corners on every line | Lemma 5 d | yes | no |
| The sum of the weights of the solid cells and of all undecided negative weights must not be above -2, and what follows for single cells | Lemma 7 | yes | yes |
| If a wall cannot belong to the face, its two cells are equal | Lemma 8 | yes | no |
| The walls that must belong to the face are joined by walls that still can; one connected part reaches all other planes | Lemmas 8, 9 | yes | yes |
| Every pair of planes keeps a possible edge; the last possible one is fixed | Lemma 9 | yes | first half |
| The forbidden corner | Lemma 10 | no | yes |
| When all cells are decided, the walls outside the face are joined too | Lemma 8 | no | yes |

Every set in which all cells are decided and no rule is broken is recorded. After that come further tests, for example whether there is a possible place for infinity.

| | Program 1 | Program 2 |
|---|---|---|
| Source | [search.hpp](../research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes/search.hpp) | [second.cpp](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/second.cpp) |
| Author | an AI system | a second AI system (Codex, gpt-6.3-astra), before it saw program 1 |
| Arrangements | 9,276,595 | 9,276,595 |
| Time on a laptop | 58.0 core-hours | 45.3 core-hours |
| **Sets recorded** | **0** | **0** |
| Records | [E-261223-10](../research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md) | [E-261223-11](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md) |

So the further tests were never reached, and nothing depends on them. (The test for infinity is the only other code that the two programs share.)

## 5. Checks

* **Known solids are found.** On all types of 7 and 8 planes both programs find a solid exactly where one is known: on one type of 7 planes (Szilassi) and on two types of 8 planes. The search of program 1, made for ten planes, also finds a solid with 10 faces on its own planes. With nine planes it finds a near miss in which 35 of the 36 pairs share an edge.
* **Relaxed problems.** Forty problems with nine planes, in which some pairs need no common edge, have 180 solutions. They were solved again and again during the runs: 37,200 times by program 1 and 4,640 times by program 2, always with the right number.
* **Nothing was skipped.** Each program read every entry of the list (`run_all.py check`: the number of entries and a check sum for every piece of 10,000).
* **The shared part.** Fact 3 is the answer of `shared_check.cpp`. The same program fails, as it should, if one entry is left out, replaced by a renamed copy of another entry or gets one wrong sign, and if one cell is taken away.
* **The rules.** A second AI system looked for a way in which the search of program 1 could lose a solid and found none; it found a fault in the driver (a list that ends too early went unnoticed), which was repaired; `run_all.py check` covers this fault for all pieces ([review](../research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes/reviewer/search-review.md)). It has not read this text.

## 6. What this does not say

* No person has checked the argument or the programs, and there is no certificate. A check that does not trust our searches would need one for each of the 9,276,595 types.
* Solids with more than three faces at a vertex are not covered. There the planes cannot be moved freely.
* Nothing follows for 13, 15, 17, ... faces.
* That such a solid would have no symmetry was known before, with computer proofs that a verified checker has accepted: [Nine faces have no symmetry](nine-faces-have-no-symmetry.md).

## Check it yourself

The programs need Python 3 and the compiler `clang++` (`numpy` only for `run_all.py check`). The list has 148 MB and is made on the spot.

```bash
cd research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes
mkdir -p ../../overnight/work/E-261223-10
python3 -c "import run_all; run_all.lists(0)"                   # the list, about two minutes with 8 threads
LIST=$PWD/../../overnight/work/E-261223-10/planes9.bin

cd ../E-261223-11-nine-planes-second-program
clang++ -O3 -march=native -std=c++17 -I ../E-261223-10-all-arrangements-of-nine-planes -o shared_check shared_check.cpp shared_cells.cpp
./shared_check $LIST 8                                          # Fact 3, about two minutes with 8 threads
```

The whole search runs for hours: `bash research/12-faced-polyhedron/overnight/launch.sh 1223-10 start 8` for program 1, `1223-11` for program 2, then `python3 run_all.py check` in the folder of the experiment.
