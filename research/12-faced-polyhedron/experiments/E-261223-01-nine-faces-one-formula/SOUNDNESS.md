# Nine pairwise adjacent faces have no symmetry: what the formulas say and why they lose no solid

Label: PROVED-1 (an AI author; no human has read it). Words as in [LEMMAS](../E-261116-09-uniformity-perturbation-lemmas/LEMMAS.md) (L0 to L3 there): a **solid** is a compact set
S whose boundary P is a cubic S1 object, that is a closed embedded polyhedral surface, every face a planar simple polygon, different faces in different planes, exactly three faces at every
vertex, every two faces adjacent. A **symmetry** is an isometry with phi(S) = S.

> **Theorem.** No solid with nine faces has a symmetry other than the identity, at any genus.

The proof has three parts: which symmetries are possible (1, 2), a formula that every solid with such a symmetry satisfies (3 to 5), and the computation: both formulas are unsatisfiable
([CONCLUSION](CONCLUSION.md)). An affine map with phi(S) = S has finite order, because it permutes the vertices; after an affine change of coordinates it is an isometry, and all conditions are
affine. So the theorem also excludes affine symmetries. It says nothing about symmetries of the face map alone.

## 1. No mirror (every number of faces F >= 5)

> **Lemma M.** A solid with F >= 5 faces has no mirror symmetry.

Let s be the reflection in the plane M and s(S) = S.

(a) *A face X with sX = X lies in a plane perpendicular to M.* Its plane is s-invariant, so it is M or perpendicular to M. If it is M, S lies on one side of X near an inner point of X, and s exchanges the sides.

(b) *A face X with sX != X lies in one of the two closed half-spaces of M.* A point of M in the relative interior of X is fixed by s, so it is also in the relative interior of sX; different
faces do not meet there. So the relative interior of X, a connected set, does not meet M.

(c) *At most one pair {X, sX} is exchanged.* Let {X, sX} and {Y, sY} be two pairs, names chosen such that X and Y lie in the upper half-space. X and sY share an edge e. It lies in both closed half-spaces, so in
M, and s fixes it pointwise. So e lies in X, sX, Y and sY, but an edge has two faces.

(d) *There is exactly one pair.* If all planes are perpendicular to M, no three of them have independent normals, so P has no vertex.

(e) So there are F - 2 faces Z_1, ..., Z_(F-2) perpendicular to M and one pair X (above), sX (below). Every vertex has independent normals, so it lies in X or sX. Z_i and Z_j share an edge. It is perpendicular to M,
and its line meets the plane of X in one point and the plane of sX in the mirror image. So the edge e_ij goes from a vertex v to s(v) and crosses M at an inner point; it is the only edge of Z_i and Z_j.

(f) *Z_i cap M is a segment.* Let a, b be points of Z_i on the line m = plane(Z_i) cap M and c between them. A path in Z_i from a to b can be reflected into the upper half-plane; with its mirror image it is a closed curve in
Z_i. If c is not in Z_i, the winding number around c is 1 or -1. But the complement of the closed disc Z_i in its plane is connected and unbounded, so the winding number would be 0.

(g) Near the crossing point with e_ij the polygon Z_i lies on one side of e_ij, so this point is an end of the segment Z_i cap M. Different edges cross at different points. So Z_i has at most two such edges, and
F - 3 <= 2.

(h) *F = 5.* Then both ends of Z_i cap M are crossing points for i = 1, 2, 3. X and sX share an edge; it lies in M by (b). An end w of it has three faces, X, sX and some Z_i. At w the polygon Z_i has a corner that is symmetric
to m, so Z_i cap M ends at w too. This is a third end, a contradiction.

## 2. The two symmetries that remain, and general position

The symmetry group is finite. By L3 and Lemma M a solid with nine faces and a symmetry other than the identity has one of these:

* **C3**: a rotation R of order 3, the nine faces form three free orbits;
* **C2**: a half-turn R with four exchanged pairs and one face with RX = X. Its plane is perpendicular to the axis: R maps the outward normal n of X to the outward normal of X, so Rn = n.

(L3 in short: inversion makes X and its image parallel. For a rotation of prime order p at most one face is fixed, because its normal lies on the axis and two such planes are parallel. So 9 = p a + f with f <= 1: p = 3, f = 0 or p = 2, f = 1.)

*General position.* The axis is the z axis. The vectors h = (n, d) of the planes n x + d = 0 with h_(RX) = R h_X form a linear space: one free vector for every free orbit, (0, 0, c, d) for the fixed face. A small change of
the planes inside this space gives a solid with the same face map and the same symmetry (L1, L2). So we may assume that a determinant of four of the vectors h_0, ..., h_8, h_9 = (0, 0, 0, 1) vanishes only if it vanishes on
the whole space. For C3 there is no such determinant; for C2 these are the four of {p, Rp, X, 9} (p cap Rp is horizontal). [forced.py](forced.py) has one integer example for each case in which all other determinants are not 0.
Then no four planes have a common point, no three contain a line, and three planes are parallel to a line only for {p, Rp, X}.

## 3. The variables

Planes 0..8 with vectors h_i; h_(Ri) = R h_i, the orientation of each orbit is free. A **cell** is a component of the complement of the planes, given by the set q of planes above which it lies; a **region** (p, q) of plane p likewise.
Given a solid as in section 2, the variables get these values (`onesat.cpp`, names in the file `.names`):

* chi(a, b, c, d): det(h_a, h_b, h_c, h_d) > 0. R has determinant 1 and fixes h_9, so determinants of an orbit of 4-sets are equal up to the sign of the order: one variable, or the constant 0 for the forced zeros.
* same(x, y): x and y are equal. h_e has at the point of a, b, c the sign chi(a, b, c, e) chi(a, b, c, 9), because (point, 1) is a multiple of the vector product of h_a, h_b, h_c.
* cell(q): the cell q exists and lies in S. One variable for an orbit, since R(S) = S.
* at(a, b, c, q): q is the set of planes above which the point a cap b cap c lies. octant(a, b, c, o): state of the cell in octant o at this point.
* infinity(p, a, q): the same as at for the point at infinity of the line p cap a in one of its directions; the opposite direction has the complement.
* exists(p, q): (p, q) is a region of plane p; active: its two cells have different states, so it belongs to the face in p; face = exists and active, hole = exists and not active; unbounded(p, q): the region exists and is unbounded.

## 4. Every clause holds

1. *Grassmann-Pluecker.* [xyab][xycd] - [xyac][xybd] + [xyad][xybc] = 0, so the non-zero terms do not all have one sign.
2. *Points of three planes.* The clauses for at and octant repeat the definitions. The local picture: let v be the point of a, b, c. If v is not in P, all octants have one state. If v is in P, P is a disc near v and
   its trace on a small sphere is a simple closed curve; so the solid octants are connected through common walls, the empty ones too, and no half-line has four faces. The face in plane a is a closed disc bounded by a simple closed curve, so near v it is
   nothing, everything or one sector: two opposite quadrants alone are impossible. The program lists all 256 pictures and takes clauses that exclude only the pictures which break one of these rules.
3. *Infinity.* Let u be a direction of p cap a. A cell whose signs agree with u at all planes that are not parallel to u contains with a point x the ray x + tu. S is compact, so the cell is not in S. If no such cell exists the variable is 0.
4. *Adjacency.* An edge of the faces a, b lies on the line a cap b and is bounded; it ends at a vertex, a point of a, b and a third plane c. Next to it, on one side of c, one or three of the four cells around the line are solid
   (no angle of 180 degrees, no four faces).
5. *Regions.* No line lies in three planes, so passing an edge between two regions of p changes exactly one sign. The lines in p are not all parallel, so every region has a corner, which gives the clauses for exists.
   An unbounded region has a pointed cone of directions; an end ray of this cone is a direction u of some line p cap a, and the signs of the region agree with u at all planes that are not parallel to u. This gives the clauses for unbounded.
6. *Lazy clauses.* Let K be a set of sign vectors of regions of p and N(K) the sign vectors that differ from one in K by one sign and are not in K. Let X be the only face in p, a closed disc.
   * x in K, y not in K: *face(x) and face(y) imply face(z) for some z in N(K)*. The interior of X is connected. A path in it from x to y that avoids the points of three planes changes one sign at a time;
     the first region outside K is in N(K) and belongs to X.
   * x in K: *hole(x) implies hole(z) for some z in N(K), or unbounded(z) for some z in K*. The complement of X in the plane is connected and unbounded. A path in it from x to infinity leaves K, or ends in an unbounded region in K.

   So these clauses hold for every solid, whatever model of the solver led to them.

## 5. Symmetry breaking

The names of the orbits, the names inside an orbit (a cyclic shift commutes with R) and the orientation of an orbit are free. In the C2 case the picture may be turned upside down by (x, y, z) -> (x, -y, -z), which commutes with R.

*C3.* Let h_3k = (a, b, c, d). chi(3k, 3k+1, 3k+2, 9) has the sign of c (c != 0 by general position): orient every orbit with c > 0. The three planes meet on the axis at the height t_k = -d/c; number the orbits by increasing height. Then plane 3l
is negative at the point of orbit k < l. Last, x, y, z = signs of the three planes of orbit l in the direction of the line 0 cap 1: a cyclic shift puts the pluses first. It does not change the other two conditions.

*C2.* Planes 2k, 2k+1 = (a, b, c, d), (-a, -b, c, d); their line is horizontal, at the height t_k = -d/c. At the point of this line and plane 2l+1 the plane 2l has the value 2 c_l (t_k - t_l). Orient every pair with c > 0 and number the pairs by increasing height:
this gives the two families of clauses for k < l. The sign of plane 2l in the direction of the line 0 cap 1 changes if the names 2l and 2l+1 are exchanged; the exchange does not change the first conditions. Orient plane 8 upwards; it is positive at the line of pair k
exactly if t_k is above it, so these signs increase with k. If more than two of the four lines are below plane 8, turn the picture upside down first. Then the lines of pairs 2 and 3 are above.

## 6. Checks of the program against this text

* Known solids: with a half-turn, seven faces have exactly the solid of Szilassi and its mirror image, eight faces have eight solutions; all are realized by integer planes and pass `witnesses/verify_s1_cells.py`.
* [evaluate.py](evaluate.py): random real solids with nine faces and the symmetry (exact integers, convex and not) satisfy all clauses except those for missing adjacencies, the lazy clauses included; some names and orientation always satisfy section 5.
* A second program by another AI system, written from the definitions alone, gives the same answers ([REVIEW](REVIEW.md)).
