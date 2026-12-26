# Nine pairwise adjacent faces: a complete computer search finds none

**Result.** Two programs looked for a solid with nine faces in which every two faces share an edge, with any number of holes. Neither found one. They went through a list of 9,276,595 types of arrangements of nine planes. By the argument below every such solid would show up in one of these types.
So if the argument, the list and one of the two programs are right, there is no such solid.

**Status.** This is the result of a complete search, not yet a theorem.

* The argument is PROVED-1 ([what this means](README.md#how-sure-is-this)): written by an AI system and refereed by a second one ([review](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/REVIEW.md)). No person has read it.
* The searches leave no certificate that a separate checker could read. In our [ledger](../research/12-faced-polyhedron/STATUS.md) (section 3ci) the outcome is called UNSAT-SOLVER.
* The two searches were written separately. They share the list, the code that reads the cells from it, the control problems, the check sums, and a test for infinity that ran on the control problems only. A third program has checked the list and the cells (Fact 3). One idea is shared too: the Euler sum of Lemma 7 comes from the author of program 2, and program 1 uses it as well.

The question is the one with **at least one** edge for every two faces. The strict problem with 12 faces and **exactly one** edge is [a different one](README.md#the-strict-12-face-problem).

**The idea.** Nine planes cut space into cells, and a solid is a choice of cells. For each type of arrangement in the list, the programs ask which cells can belong to the solid. Every choice breaks one of the rules of section 3.

## 1. The solid and its planes

A solid S is meant as [here](README.md#the-solids): bounded by one closed surface that does not pass through itself, every face a polygon without holes, different faces in different planes, exactly three faces at every vertex. Now let it have nine faces, every two with a common edge.

**Holes.** V vertices, E edges, g holes: 3V = 2E and V - E + 9 = 2 - 2g, so E = 21 + 6g. There are 36 pairs of faces, so E >= 36 and **g >= 3**. The Euler number of the surface is 2 - 2g, and that of the solid is half of it, chi(S) = 1 - g: two copies of S glued along the surface form a closed three-dimensional manifold, and its Euler
number, 2 chi(S) - chi(surface), is 0.

**General position.** The three planes at a vertex have only this point in common. Otherwise they would share a line, the three edges at the vertex would lie on it, and two of them would overlap. So the vertices move only a little when the planes move a little, and
the surface keeps its faces and edges and does not touch itself ([Lemma L1](../research/12-faced-polyhedron/experiments/E-261116-09-uniformity-perturbation-lemmas/LEMMAS.md)). Write plane p as h_p · (x, y, z, 1) = 0 with a vector h_p in R^4, and let h_9 = (0, 0, 0, 1) stand for infinity. A determinant of
four of the ten vectors h_0, ..., h_9 is not zero for all positions, so after a small move none of them is zero. We assume this from now on.

**The cone.** Replace the point (x, y, z) by the ray through (x, y, z, 1). The planes become hyperplanes through the origin of R^4, and S becomes a closed cone K. Without the origin, K lies in the open half-space h_9 > 0, because S is bounded. "Point" now means a ray.
The nine hyperplanes cut R^4 into open convex cones, the **cells**; a cell is given by its nine signs. With a cell c, its opposite -c is a cell too. The surface lies in the hyperplanes, so every cell is either inside K (**solid**) or outside (**empty**).

**Sides.** Near an inner point of the face p the solid lies on one side of the plane p. It is the same side along the whole face, because the inside of a polygon is connected. Choose the sign of h_p so that this side is positive. P(c) is the set of planes that are positive on the cell c.

## 2. All types of arrangements

Let x(a, b, c, d) be the sign of the determinant of h_a, h_b, h_c, h_d. The 126 signs for a < b < c < d decide everything we need:

**Lemma 1 (cells).** A pattern q of nine signs is *not* a cell exactly if there are five planes whose linear dependency has the same signs as q, or as -q, at these five planes.

*Proof.* By Gordan's theorem q is not a cell exactly if a sum of non-negative multiples of the vectors q_i h_i, not all zero, is 0. Take such a sum with as few terms as possible. It has at least five terms, because any four of the vectors are independent. It has no more: six or more vectors in R^4 have a second, independent dependency, and with a
multiple of it one coefficient can be made 0 while the others stay non-negative. So there are five terms, and their coefficients are a multiple of the only dependency of these five vectors. QED

The coefficients of this dependency are determinants of four of the five vectors with alternating signs, so x gives their signs.

**Lemma 2 (walls, segments, corners).** Let Z be one, two or three planes and u signs for all other planes. There is a point on all planes of Z with the signs u outside Z exactly if all 2, 4 or 8 patterns that complete u are cells.

*Proof.* At such a point the planes of Z are independent, so all combinations of their signs occur next to it. For the other direction, the cone of all points with the signs u is open and convex, and so is its image under the map y -> (h_z y), z in Z. The image meets every orthant. If it missed 0, some
linear function would be >= 0 on it, but this function is negative on one of the orthants. QED

So the pieces of the arrangement can be read from the list of cells: the **walls** (parts of one plane), **segments** (parts of the line of two planes) and **corners** (points of three planes). The cells **around** a piece are the 2, 4 or 8 cells of Lemma 2. On the line of two planes, a circle of rays, there are 14 corners: 7 and their opposites.

**The list.** The signs satisfy the Grassmann-Pluecker relations: x(a,b,c,d) x(a,b,e,f), -x(a,b,c,e) x(a,b,d,f) and x(a,b,c,f) x(a,b,d,e) are not all equal, because the products of the determinants have the sum 0. Call every solution of all these relations a *sign map*.
New names for the planes, turning planes over (h_p -> -h_p) and a change of all signs lead from one sign map to others of the same *type*. The cells change in the same way (names and signs of the planes) or not at all. Our list has 9,276,595 sign maps. (For specialists: the reorientation classes of uniform oriented matroids of rank 4 on nine elements.)

**Fact 3 (checked by computation).** Every sign map of nine planes has the type of exactly one entry of the list, and the cells used by the searches are those of Lemma 1.

The program [shared_check.cpp](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/shared_check.cpp) shows this. It uses no code of the searches, except to test it. It checks that all entries satisfy the relations, compares normal forms, and counts.

*Normal form.* Take two planes a, b in this order. On their line the other planes have a cyclic order that can be read from the signs: pick a plane r and turn the others over so that x(a,b,r,i) = + for all of them. Then "i before j if x(a,b,i,j) = +" is a linear order, because by the relations with r there are no three planes with i before j, j before k and k before i. The cyclic order is r and then this order.
Another start gives the same cyclic order (move the planes before it to the end and turn them over). Turning a or b over or changing all signs reverses it, turning the other planes over changes nothing. So for nine planes there are 72 · 14 = 1,008 ways to name the planes (a, b, then the others from any of 7 starts in both directions), and equivalent maps have the same ways. For each way write down the 126 signs and remove the effect of turning planes over and of changing all signs:
there are 2^10 such changes, but only 2^9 different ones, because turning over all planes changes nothing and every other change does something (see *Counting*). So there are nine places, the same for all maps, at which the signs can be made + in exactly one way, and this fixes the whole string. The least of the 1,008 strings is the normal form. Two maps have the same type exactly if they have the same normal form.

*Symmetries.* A symmetry is a renaming that gives back the same map, up to turning planes over and a change of all signs. It carries a way with the least string to a way with the least string, and any two such ways differ by exactly one symmetry. So the number s of symmetries is the number of ways with the least string.

*Counting.* Let R(n) be the number of sign maps for n named planes, where maps that differ only by turning planes over and by a change of all signs count once.

* A type with s symmetries gives n!/s of these maps. So R(9) is the sum of 9!/s over all types.
* Fix one sign map for n >= 5 planes and let e be the number of its extensions by one more plane. Which of them count as one? The changes must give back the old signs. Two quadruples of old planes that differ in one plane show that all old planes are turned over or none of them; then the change of all signs is not used. What is left changes all signs of the new plane together.
  So the e extensions give e/2 maps, and R(n + 1) is the sum of n!/s · e/2 over the types of n planes.

For five planes all five signs can be made +, so there is one type and R(5) = 1. From there the program finds all extensions (both values for each new sign that the relations do not force, and all relations are tested) and the types of 6, 7 and 8 planes: 1, 11 and 2,628. This gives R(9) = 3,364,657,490,880. No two entries of our list have the same normal form, and the sum of 9!/s over the list is the same number. So the list is complete.
The number of types agrees with [Theorem 4.2 of this paper](https://arxiv.org/abs/2303.14212), which counts the dual objects. [Another paper](https://arxiv.org/abs/1204.0645) has 9,276,601 in its Table 1; our count does not confirm that number.

Some entries do not come from real planes. This does no harm: the searches only have more to do.

## 3. What every solid satisfies

**Lemma 4 (upwards).** If c is solid and c' is a cell with P(c) contained in P(c'), then c' is solid.

*Proof.* Choose points of c and c' such that the shorter arc between their rays meets no intersection of two planes. It crosses every plane at most once, and only from the negative to the positive side. Suppose it leaves K. This happens at an inner point of one face p, and near this point K is the positive side of p. So the arc
crosses p from the positive to the negative side, a contradiction. QED

So K contains the whole closed cone D(c) of all points where the planes of P(c) are >= 0: moved a little towards c, a point of D(c) comes into cells c' as in the lemma, and K is closed.

**Lemma 5 (no opposite points).** h_9 is positive on K, so K does not contain two opposite points. Therefore:

* (a) The opposite of a solid cell is empty, and a solid cell has at least four positive planes.
* (b) If the cells c and w are solid, there is no corner v with v in D(c) and -v in D(w).
* (c) Call a corner a *front* corner if h_9 > 0 there. All corners of solid cells are front corners. Of two opposite corners exactly one is a front corner, and there is no solid cell around the other one. On the line of two planes the front corners are 7 consecutive ones.

*Proof.* (a) With three positive planes or fewer, D(c) contains a line through the origin. (b) D(c) and D(w) are parts of K. (c) The corners of a solid cell belong to K. By general position h_9 is not 0 at a corner, and on a circle of rays it is positive on one half. QED

**Lemma 6.** No cell lies on the positive side of all nine planes.

*Proof.* Such a cell c would be solid by Lemma 4. Take a point x of S inside c and a point y of S inside any solid cell c'. All planes of P(c') are positive on the segment from x to y, so the segment lies in D(c'), a part of K. Every point of S is a limit of such points y, so S contains the segment from x to each of its points.
Then S can be shrunk to x, its Euler number is 1, and g = 0. But g >= 3. QED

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

By section 2 the planes of the solid have the type of an entry of the list, and it remains to say which side of every plane is the positive one. The opposite signs for all nine planes and for h_9 describe the opposite cone, that is the same solid. So for every entry there are 256 choices. Every entry has 186 cells (`shared_check.cpp` tests this too), so Lemma 6 excludes 93 choices, one for each pair of opposite cells, and 163 are left.

For each choice the programs look for all sets of solid cells that satisfy the lemmas. They take an undecided cell, try it as solid and as empty, and draw conclusions from the rules of the table. A branch is left only when a rule is broken, and every rule holds for every solid. So no solid is lost.

| Rule | From | Program 1 | Program 2 |
|---|---|---|---|
| Above a solid cell everything is solid, below an empty cell everything is empty | Lemma 4 | yes | yes |
| The opposite of a solid cell is empty, and so is a cell with at most three positive planes | Lemma 5 a | yes | yes |
| If c is solid, every cell w with -v in D(w), for a corner v in D(c), is empty, even if w does not touch -v | Lemma 5 b | no | yes |
| Corners of solid cells are front corners. So is a corner that lies in all choices of 7 consecutive front corners still possible on one of its lines. A front corner counts for all three of its lines, and all cells around its opposite are empty | Lemma 5 c | yes | no |
| The weights of the solid cells and all undecided negative weights must not add up to more than -2, and what follows for single cells | Lemma 7 | yes | yes |
| If a wall cannot belong to the face, its two cells are equal | Lemma 8 | yes | no |
| One connected part of the walls that still can belong to the face contains all walls that must, and it reaches all other planes | Lemmas 8, 9 | yes | yes |
| Every pair of planes keeps a possible edge | Lemma 9 | yes | yes |
| If only one is left, it is an edge | Lemma 9 | yes | no |
| The forbidden corner | Lemma 10 | no | yes |
| When all cells are decided, the walls outside the face are joined too | Lemma 8 | no | yes |

**What the programs record.** When all cells are decided and no rule is broken, program 1 prints the set, with the results of some further tests. Program 2 counts it (`before_infinity` in the records), asks whether there is a possible place for infinity, and stops at the first set that has one. Both numbers are 0 for the whole list. So no search was cut short by a hit, and nothing depends on the further tests.

| | Program 1 | Program 2 |
|---|---|---|
| Search | [search.hpp](../research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes/search.hpp), by an AI system | [second.cpp](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/second.cpp), by a second AI system (Codex, gpt-6.3-astra), written before it saw program 1 ([plan](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/PLAN.md)); the reader for the list and the controls were added later |
| Entries of the list | 9,276,595 | 9,276,595 |
| **Complete sets of cells** | **0** | **0** |
| Time on a laptop | 58.0 core-hours | 45.3 core-hours |
| Records | [E-261223-10](../research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md) | [E-261223-11](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md) |

## 5. Checks

* **Known solids are found.** On all types of 7 and 8 planes both programs find a solid exactly where one is known: on one type of 7 planes (Szilassi) and on two types of 8 planes. The search of program 1, made for ten planes, also finds a solid with 10 faces on its own planes. With nine planes it finds a near miss in which 35 of the 36 pairs share an edge.
* **Relaxed problems.** There are forty control problems with nine planes in which some pairs need no common edge. Together they have 180 sets of cells that pass all tests. Program 1 solved all forty before each of its 930 pieces of work, program 2 five of them before each of its 928 pieces, always with the right numbers. (Two pieces of program 1 are extra: the 16,621 entries that contain the arrangement of a
  solid with eight faces were searched first, and later again with the whole list. The first piece of program 2 was a pilot of 185 seconds, which is not in the 45.3 core-hours.)
* **Harder relaxed problems.** Fifty errors were planted in the two programs, one at a time; the controls above notice 44 of them. Three more sets of relaxed problems notice the other six: the forty problems at the bound for the genus that the nine-face search uses (21 solutions), at two bounds that some solutions meet exactly (255), and with other names and sides of the planes (360). Both programs solve all of them correctly ([page](../research/12-faced-polyhedron/reviews/2026-12-25-planted-errors/README.md), last run on 2026-12-26).
* **Every entry was read.** `run_all.py check` compares the list with its recorded SHA-256 and tests that the 928 pieces cover it without a gap, with the right number of entries and the right check sum for each piece. This shows what was read, not that it was searched correctly.
* **The shared part.** Fact 3 is the answer of `shared_check.cpp` ([log](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/results/shared_check.log)). As it should, the program fails if one entry is left out, replaced by a renamed copy of another entry or gets one wrong sign, and if one cell is taken away.
* **The referee.** On 2026-12-24 a second AI system, the author of program 2, refereed this text and the check program. It found no way to lose a solid; it had nine objections, and all of them are worked in ([review](../research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/REVIEW.md)). On 2026-12-23 it had looked for a way in which the search of program 1 could lose a solid and found none, only a fault in the driver, which was repaired ([report](../research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes/reviewer/search-review.md)).

## 6. What this does not say

* No person has checked the argument or the programs, and there is no certificate. A check that does not trust our searches needs a certificate for every type, or a search program that is itself verified.
* Solids with more than three faces at a vertex are not covered. There the planes cannot be moved freely.
* Nothing follows for 13, 15, 17, ... faces.
* That such a solid would have no symmetry was known before, with computer proofs that a verified checker has accepted: [Nine faces have no symmetry](nine-faces-have-no-symmetry.md).

## Check it yourself

The programs need Python 3 with `numpy` and the compiler `clang++` with 64-bit `long`. The commands were run in a clean clone on macOS and on Linux (Debian 13).

Make the list, about two minutes with 8 threads, and compare the records of program 1 with it. The list has 148 MB: 16 bytes for each entry, a little-endian number whose lowest 126 bits are the signs in alphabetical order (the first one is the highest bit, 1 means +).

```bash
cd research/12-faced-polyhedron/experiments/E-261223-10-all-arrangements-of-nine-planes
mkdir -p ../../overnight/work/E-261223-10
python3 -c "import run_all; run_all.lists(0)"
python3 run_all.py check
FIRST="$PWD"
LIST="$PWD/../../overnight/work/E-261223-10/planes9.bin"
```

The records of program 2, and Fact 3, about two minutes with 8 threads:

```bash
cd ../E-261223-11-nine-planes-second-program
python3 run_all.py check
clang++ -O3 -march=native -std=c++17 -I "$FIRST" -o shared_check shared_check.cpp shared_cells.cpp
./shared_check "$LIST" 8
```

Both searches on the first 1,000 entries, after all forty control problems, about one minute and half a minute:

```bash
clang++ -O3 -march=native -std=c++17 -I "$FIRST" -o second second.cpp
./second "$LIST" "$FIRST/controls.txt" 0 1000 0 40
clang++ -O3 -march=native -std=c++17 -o solids9 "$FIRST/solids9.cpp"
./solids9 "$LIST" "$FIRST/controls.txt" 0 1000
```

A full repetition takes about 100 core-hours. The runners skip every piece that is recorded in the folders `results`. So take a new clone of the repository (the launcher refuses one with extra files, such as the programs compiled above), move the folder `results` of both experiments out of it, and start from its root, on macOS only: `bash research/12-faced-polyhedron/overnight/launch.sh 1223-10 start 8`. The processes run in the background, `status` instead of `start 8` shows them. When they have finished, do the same with `1223-11`.
