# A polyhedron with nine pairwise adjacent faces has no symmetry

This text says what the two formulas of the computer proof mean and why they lose no solid. Label of the text: PROVED-1 ([what this means](README.md#how-sure-is-this)): an AI author; a second AI system refereed it,
[REVIEW](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/REVIEW.md); no human has read it. Label of the two computations: CERTIFIED, a formally verified checker accepted both proofs.
The programs (`onesat.cpp` and others) and the logs are in [this folder](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula). L0 to L3 are the lemmas of
[LEMMAS](../research/12-faced-polyhedron/experiments/E-261116-09-uniformity-perturbation-lemmas/LEMMAS.md).

**Words.** P is a cubic S1 object: a closed embedded polyhedral surface, every face a planar simple polygon (a closed disc, no angle 0 or 180 degrees), different faces in different planes, exactly three faces at every vertex,
every two faces with a common edge. So P is connected, and it separates space. The **solid** S is P together with the bounded component of its complement. Its boundary is P, and near an inner point of a face it lies on exactly
one side of the face. A **symmetry** is an isometry phi with phi(P) = P; this is the same as phi(S) = S.

> **Theorem.** No solid with nine faces has a symmetry other than the identity, at any genus.

The proof has three parts: which symmetries are possible (1, 2), a formula that every solid with such a symmetry satisfies (3 to 5), and the computation: both formulas are unsatisfiable ([CONCLUSION](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/CONCLUSION.md)).

The theorem also excludes affine symmetries. Let phi be affine with phi(P) = P. P is not in a plane, so phi is invertible. The other planes meet a face plane H only in lines, so the face in H is the closure of the interior (in H) of P cap H. So phi permutes the faces and the vertices, and a power of phi is the identity.
So phi fixes the centroid of the vertices, and it keeps an inner product (the average over its powers). In coordinates in which this product is the standard one phi is an isometry; all conditions on P are affine.
The theorem says nothing about symmetries of the face map alone.

## 1. No mirror (every number of faces F >= 5)

> **Lemma M.** A solid with F >= 5 faces has no mirror symmetry.

Let s be the reflection in the plane M and s(S) = S.

(a) *A face X with sX = X lies in a plane perpendicular to M.* Its plane is s-invariant, so it is M or perpendicular to M. If it is M, S lies on one side of X near an inner point of X, and s exchanges the sides.

(b) *A face X with sX != X lies in one of the two closed half-spaces of M.* A point of M in the relative interior of X is fixed by s, so it is also in the relative interior of sX; different
faces do not meet there. So the relative interior of X, a connected set, does not meet M. (X may touch M with its boundary.)

(c) *At most one pair {X, sX} is exchanged.* Let {X, sX} and {Y, sY} be two pairs, names chosen such that X and Y lie in the upper half-space. X and sY share an edge e. It lies in both closed half-spaces, so in
M, and s fixes it pointwise. So the open edge e lies in the four faces X, sX, Y and sY, but an edge has two faces.

(d) *There is exactly one pair.* If all planes are perpendicular to M, no three of them have independent normals, so P has no vertex.

(e) So there are F - 2 faces Z_1, ..., Z_(F-2) perpendicular to M and one pair X (above), sX (below). The plane of X is not perpendicular to M, since then it would be the plane of sX too. Every vertex has independent normals, so it lies in X or sX.
Z_i and Z_j share an edge. Its line is perpendicular to M and meets the plane of X in one point v and the plane of sX in the mirror image s(v). The two ends of the edge are different vertices, so they are v and s(v).
So the edge e_ij crosses M at an inner point, and it is the only edge of Z_i and Z_j.

(f) *Z_i cap M is a segment.* Let a, b be points of Z_i on the line m = plane(Z_i) cap M and c a point of m between them, not in Z_i. Take a path in Z_i from a to b and reflect its lower parts into the closed upper half-plane; Z_i is symmetric, so the
folded path stays in Z_i and avoids c. Seen from c its direction turns by a half-turn. Go back along the mirror image of the folded path: the direction turns by another half-turn in the same sense. So this closed curve in Z_i has winding number 1 or -1
around c. But the complement of the closed disc Z_i in its plane is connected and unbounded, so the winding number is 0.

(g) Near the crossing point with e_ij the polygon Z_i lies on one side of e_ij, and e_ij is perpendicular to m. So this point is an end of the segment Z_i cap M. Different edges cross at different points, since these are inner points of edges. So Z_i has at
most two such edges, and F - 3 <= 2.

(h) *F = 5.* Then the two ends of Z_i cap M are two crossing points, for i = 1, 2, 3. X and sX share an edge; it lies in M by (b). An end w of it is a vertex with the faces X, sX and some Z_i. The two edges of Z_i at w are exchanged by s, and the angle
between them is not 180 degrees. So exactly one of the two half-lines of m at w lies in Z_i near w, and Z_i cap M ends at w. But w is a vertex, so it is not a crossing point: a third end, a contradiction.

## 2. The two symmetries that remain, and general position

The symmetry group is finite (L0). If it contains a rotation, it contains one of prime order p. Such a rotation fixes at most one face, because the normal of a fixed face lies on the axis and two such planes are parallel; the other faces form orbits of
length p. So 9 = p a + f with f <= 1: p = 3, f = 0 or p = 2, f = 1. If it contains no rotation, its only other element is a mirror, impossible by Lemma M, or the inversion, impossible because X and its image would be parallel (L3).
So a solid with nine faces and a symmetry other than the identity has one of these symmetries R:

* **C3**: a rotation R by 120 degrees, the nine faces form three free orbits;
* **C2**: a half-turn R with four exchanged pairs and one face X with RX = X. The plane of X is perpendicular to the axis: R maps the outward normal n of X to itself.

*General position.* The axis is the z axis. A plane n x + d = 0 has the vector h = (n, d), and R acts by R(n, d) = (R n, d). The families with h_(RX) = R h_X form a linear space: one free vector for every free orbit, (0, 0, c, d) for the fixed face.
Every small change of the planes inside this space gives a solid with the same face map (L1, part 2) and with the symmetry R; other symmetries may disappear. Let h_9 = (0, 0, 0, 1). There are 210 determinants of four of the vectors h_0, ..., h_9.
Those of {p, Rp, X, 9} vanish on the whole space: h_p + h_(Rp), h_X and h_9 have only the last two coordinates, so they are dependent. These are four for C2, and there is no fixed face for C3. The other ones, 210 and 206, are polynomials that are not identically zero: [forced.py](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/forced.py) has one integer example for each case in which
none of them is 0. So their product is not zero either, and we may assume that only the four forced determinants vanish. Then no four planes have a common point, no three contain a line, and three planes are parallel to a line only for {p, Rp, X}.

## 3. The variables

Planes 0..8 with vectors h_i and h_(Ri) = R h_i; the sign of one vector of every orbit is free. A point x is *above* plane i, and plane i is *below* x, if n_i x + d_i > 0. [abcd] is the determinant of h_a, h_b, h_c, h_d. The signs + and - are the values true and false.
A **cell** is a component of the complement of the planes; it is convex and given by the set q of the planes below it. A **region** (p, q) is a component of plane p minus the other planes, q the set of the other planes below it.
S is a union of closed cells, and the face in p is a union of closed regions of p; the set q of a region of p does not contain p. Given a solid as in section 2, the variables of `onesat.cpp` get these values (names as in the file `.names`; all sets q are allowed, also those of no cell or region):

* `chi a b c d`: the sign of [abcd]. R acts with determinant 1 and fixes h_9, so the determinants of an orbit of 4-sets are equal up to the sign of the order: one variable for the orbit. If a power of R maps the 4-set to itself by an odd permutation, the determinant is a forced zero; terms with it are omitted.
* `true`: variable 1, always true. `same x y`: the variables x and y are equal, that is the product of the two signs is +.
* *side of plane e at the point v of a, b, c*: (v, 1) = w / [abc9], where w h_e = [abce] for all e. So plane e is below v exactly if [abce] and [abc9] have the same sign: a variable `same`, its negation or a constant.
* `cell q`: the cell q exists and lies in S. One variable for an orbit, since R(S) = S.
* `at a b c q`: q is the set of planes below the point of a, b, c (a, b, c themselves not counted).
* `octant a b c o`: the cell in the octant o at this point lies in S; bit k of o means "above the k-th plane of the point". This cell always exists.
* `edge a b c s`: of the four octants at the point of a, b, c that lie on the side s of plane c (1: above, 0: below), an odd number lies in S.
* `infinity p a q`: q is the set of planes e with n_e u > 0 for the direction u = n_a x n_p of the line p cap a; planes parallel to u are not counted. The sign of n_e u is that of [pa9e]. The opposite direction has the complement among the planes that are counted.
* `exists p q`: (p, q) is a region. `active p q`: exactly one of the variables `cell` of q and of q with p is true (also if there is no region). `face` = exists and active: the region is a part of the face in p. `hole` = exists and not active: it is not.
* `unbounded p q`: (p, q) is an unbounded region.

All values above are invariant under R. Cells and regions have one variable for an orbit; R moves the plane p and the set q together. The points of an orbit share the variables of one of them: the program moves the sets q back and renames the octants. The variables `infinity` are made for
every pair p < a separately (if R changes the order of the pair, u changes its sign).

## 4. Every clause holds

1. *Grassmann-Pluecker.* [xyab][xycd] - [xyac][xybd] + [xyad][xybc] = 0, so the non-zero terms do not all have one sign.
2. *Points of three planes.* The clauses for `at` and `octant` repeat the definitions; exactly one set q is the right one. The local picture: let v be the point of a, b, c. If v is not in P, all octants have one state. If v is in P, P is a disc near v and
   its trace on a small sphere is a simple closed curve; so the solid octants are connected through common walls, the empty ones too, and no half-line has four faces. The face in plane a is a closed disc bounded by a simple closed curve, so near v it is
   nothing, everything or one sector: two opposite quadrants alone are impossible. The program lists all 256 pictures and takes clauses that exclude exactly the pictures which break one of these rules; 96 are left.
3. *Infinity.* Let u be a direction of p cap a, and q a set that agrees with u at all planes that are not parallel to u. If the cell q exists, it contains with a point x the ray x + tu, because a plane parallel to u keeps its side. S is compact, so the cell is not in S.
   If it does not exist, the variable is false anyway.
4. *Adjacency.* The faces a and b share an edge. It lies on the line a cap b and is bounded, so it ends at a vertex, a point of a, b and a third plane c. On one side s of c, next to the vertex, one or three of the four cells around the line are solid: the faces a and b lie in
   different planes, and an edge has two faces. So some variable `edge` of the pair is true. The other clauses say that a true `edge` has an odd number of solid octants.
5. *Regions.* The other planes meet p in lines that are not all parallel (p contains a polygon with edges on them), so the closure of a region contains no line and has a corner. This is the point of p and exactly two other planes, and each of the four quadrants of p at this point lies in one region. So a region exists exactly if it contains a quadrant at
   some point of p and two other planes: the clauses for `exists`. An unbounded region has a cone of directions that contains no line; an end ray of this cone is a direction u of some line p cap a, and the sides of the region agree with u at all planes that are not
   parallel to u. So `unbounded` implies one of these variables `infinity`: the only clause for `unbounded`.
6. *Lazy clauses.* Let K be any set of sets q for the plane p, and N(K) the sets that differ from one in K by one plane other than p and are not in K. Let X be the face in p, a closed disc and the only face in p. No line lies in three planes, so a polygonal path in p that
   crosses the lines and avoids the points of three planes changes q by one plane at a time; in a connected open set of p there is such a path between any two points off the lines.
   * x in K, y not in K: *`face x` and `face y` imply `face z` for some z in N(K)*. The interior of X is connected. A path in it from x to y runs through regions of X; the first one outside K is in N(K).
   * x in K: *`hole x` implies `hole z` for some z in N(K), or `unbounded z` for some z in K*. The complement of X in the plane is open, connected and unbounded, and an unbounded region is never in X. A path in this complement from x to an unbounded region runs through regions
     outside X. Either it leaves K, and the first region outside K is in N(K), or its last region is in K.

   So these clauses hold for every solid and every K, whatever model of the solver led to them. The program takes for K one connected part of the regions of p in the model, for x up to three of its members, and in the clauses of the first kind for y a member of the largest part of the face.

## 5. Symmetry breaking

The names of the orbits, the names inside an orbit (a cyclic shift commutes with R) and the sign of the vectors of an orbit are free. For C3 let R be the rotation by +120 degrees (R or its inverse). In the C2 case the picture may also be turned upside down by
(x, y, z) -> (x, -y, -z), which commutes with R. All determinants used here are not forced zeros. All conditions of a case hold at once if the choices are made in the order of the text.

*C3.* Let h_3k = (a, b, c, d). [3k, 3k+1, 3k+2, 9] = (3/2) sqrt(3) c (a^2 + b^2). Take the sign of every orbit such that c > 0. The three planes meet on the axis at the height t_k = -d/c, and plane 3l has there the value c_l (t_k - t_l). Number the orbits by increasing height: plane 3l
is negative at the point of orbit k < l. Last, for l = 1, 2 let x, y, z be the signs of n_i u for the three planes i = 3l, 3l+1, 3l+2 and u = n_0 x n_1, that is of [0, 1, i, 9]. A cyclic shift inside the orbit l gives x >= y >= z, as for every cyclic word of three signs. It does not change c, d and the heights.

*C2.* Planes 2k, 2k+1 = (a, b, c, d), (-a, -b, c, d); they are not parallel, so c != 0, and their line is horizontal, at the height t_k = -d/c. Plane 8 = (0, 0, c, d) has the height t = -d/c.

* If more than two of the four lines are below plane 8, turn the picture upside down. Take the signs such that c > 0 for every plane, and number the pairs by increasing height.
* At the point of 2k, 2k+1 and 2l+1 the plane 2l has the value 2 c_l (t_k - t_l), because the values of 2l and 2l+1 have the sum 2 c_l (z - t_l). For k < l this is negative, and with k and l exchanged it is positive: the two families of clauses.
* n_0 x n_1 is horizontal, so the sign of [0, 1, 2l, 9] changes if the names 2l and 2l+1 are exchanged. Make it positive for l = 1, 2, 3; the exchange does not change the conditions before.
* Plane 8 is positive on the line of pair k exactly if t_k > t (tested at the point with plane 0, or with plane 2 for k = 0). At most two lines are below, so it is positive for k = 2 and 3, and positive for k = 0 only if it is positive for k = 1.

## 6. Checks of the program against this text

* With a half-turn, the complete formula has two solutions (assignments of signs under the conditions of section 5, with one set of cells for each) for seven faces, the solid of Szilassi and its mirror image, and eight for eight faces; all are realized by integer planes and pass
  `witnesses/verify_s1_cells.py`.
* [evaluate.py](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/evaluate.py): random real solids with nine faces and the symmetry (exact integers, convex and not) satisfy all clauses of the two formulas, the lazy ones included, except exactly the adjacency clauses of the pairs that share no edge; some names and signs always
  satisfy section 5. Sets of cells that are wrong at a point of three planes or at infinity violate a clause. (A set that is wrong only in the number of polygons in a plane may pass: the lazy clauses in the file are not all possible ones.)
* A second program by another AI system, written from the definitions alone, gives the same answers, and the same system refereed this text and checked the clauses against its own list of local pictures, of adjacency clauses and of names ([REVIEW](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/REVIEW.md)).
* `onesat.cpp` is the version of the certificates (SHA-256 in `results/run2/*.log`); its comment "section 4" at the symmetry breaking means section 5 here.
