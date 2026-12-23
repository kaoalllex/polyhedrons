# Parity of polyhedra with pairwise adjacent faces

Label: PROVED-1 ([what this means](README.md#how-sure-is-this)): elementary, written by an AI session; no person has reviewed it. A second AI system (Codex, gpt-6.3-astra) read it three times. It found gaps in
Lemmas 2, 4 and 5 and a [false statement in Lemma 3](#correction), accepted the text that repairs them ([reports](../research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing/reviewer/parity.md)) and asked for one more sentence in Lemma 5, which is added.
The small programs named below are in [this folder](../research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing).

Setting: S is a closed connected embedded polyhedral surface with n faces (closed discs in distinct planes), every vertex on exactly three
faces, genus g.  e(p, q) is the number of common edges of the faces p and q.

Lemma 1.  E = 3(n - 2 + 2g), so E = n (mod 2).  If every two faces are adjacent, the number of pairs {p, q} with e(p, q) even is
congruent to n(n - 3)/2 (mod 2).  So for n = 1, 2 (mod 4) at least one pair shares an even number, hence at least two, edges.
Proof.  3V = 2E and V - E + n = 2 - 2g give E = 3(n - 2 + 2g) = n (mod 2).  The sum of e(p, q) over the pairs is E, so the number of pairs
with odd e(p, q) is E = n (mod 2), and C(n, 2) - n = n(n - 3)/2 is odd exactly for n = 1, 2 (mod 4).

Lemma 2.  If S is invariant under a half-turn r, every two faces are adjacent and n = 1, 2 (mod 4), some pair {p, rp} with p != rp shares an even
number of edges, at least two.
Proof.  By Lemma 1 the number of pairs with even e is odd.  r permutes these pairs, and pairs that r moves come in twos, so one even pair {p, q} is
r-invariant.  Suppose r keeps both faces.  The plane of a face that r keeps is perpendicular to the axis or contains it.  It cannot contain it: r keeps
the solid inside S.  The normal that points into the solid is the same at all inner points of a face, because the interior of the face is connected.  So r maps the inward normal
of a face it keeps to itself, but a half-turn about a line in the plane of the face reverses this normal.  So both planes are
perpendicular to the axis, hence parallel and different, and p and q have no common edge, although every two faces are adjacent.  So r exchanges p and q.

Lemma 3 (where the axis meets S).  Let S be invariant under a half-turn r.
(a) No vertex lies on the axis.  A face that r keeps lies in a plane perpendicular to the axis and has exactly one point on the axis, an inner point of the face.
(b) Let p != rp.  If the planes of p and rp are parallel, e(p, rp) = 0.  Otherwise their common line L is perpendicular to the axis and meets it in a point x, and e(p, rp) is odd
exactly when x lies on a common edge of p and rp.
(c) The axis meets S in finitely many points and passes from one side of S to the other at each of them.  Their number c is the number of pairs {p, rp}, p != rp, with e(p, rp) odd,
plus the number of faces that r keeps.  If every two faces are adjacent, r keeps at most one face.
Proof.  (a) r keeps the solid and the orientation of space, so it keeps the orientation of S.  If r keeps a vertex v, it permutes the three edges at v and keeps their cyclic order.  A cyclic
permutation of three things whose square is the identity is the identity, so r keeps each of the three edges.  An edge at v that r keeps lies on the axis.  But three edges at one vertex have three
different directions, and the axis has two.  By the proof of Lemma 2 the plane of a face that r keeps is perpendicular to the axis, so it has one point x on the axis.  A continuous map of a disc
to itself has a fixed point, so x belongs to the face.  It is not a vertex.  It is not on an edge either: r would also keep the other face at this edge, and both faces would lie in the plane perpendicular to the axis at x.
(b) r exchanges the two planes, so it keeps L.  L is not the axis, because r keeps every plane that contains the axis.  So L is perpendicular to the axis, meets it in a point x, and r reflects L
in x.  The common edges of p and rp lie on L and r permutes them.  Those that avoid x come in twos.  By (a) x is not an end of an edge, so at most one of them contains x.
(c) Let x be a point of S on the axis; it is not a vertex.  If it is an inner point of a face, r keeps this face.  If it is an inner point of an edge, r keeps or exchanges the two faces at this edge.  It
does not keep them, as in (a), so they are p and rp, and e(p, rp) is odd by (b).  In the other direction every face that r keeps and every pair {p, rp} with e(p, rp) odd gives one such point, and different ones
give different points, since an inner point of an edge lies on two faces only.  At a kept face the axis is perpendicular to the plane.  At an edge of p and rp cut the solid with the plane through the axis that is
perpendicular to the edge: near x it is a sector whose two sides are mirror images in the axis, so exactly one of the two directions of the axis points into it.  Two kept faces lie in parallel planes, so they have no common edge.

Lemma 4 (three half-turns).  Let S be invariant under the group D2 of the half-turns about three perpendicular axes through O, let n = 4k with
every face in an orbit of four, and no face plane through O.  For a face p of the orbit j and an axis a let m(j, a) be the number of common edges
of p and its image under the half-turn about a; it is the same for the four faces of the orbit, because the half-turns commute.  Then the number q(a) of orbits j with m(j, a) odd has the same parity for the three axes; it is odd
exactly when O lies inside S.
Proof.  Let r be the half-turn about a and s another one.  r keeps no face.  It splits the orbit of p into the pairs {p, rp} and {sp, srp}, both with m(j, a) common edges.  By Lemma 3 (c) every point of S on the
axis a belongs to exactly one pair with an odd number, and every such pair has one point.  So an orbit with m(j, a) odd gives two points; s exchanges them and reverses the axis, and neither is O, because O is on no face plane.
So each of the two half-axes from O crosses S exactly q(a) times, and O is inside exactly when q(a) is odd.

Lemma 5 (genus and axis crossings).  (a) If S is invariant under a half-turn whose axis crosses S in c points, then g = c/2 - 1 (mod 2).
(b) Under the assumptions of Lemma 4, g = q(x) + q(y) + q(z) + 1 (mod 4).
Proof.  Away from the fixed points the map from S to its quotient is a covering.  By Lemma 3 a fixed point is an inner point of a face or of an edge.  There the half-turn acts on S like the half-turn of a
flat disc (at an edge unfold the two faces), so the quotient is a disc there too, and the map winds twice around its centre.  Rotations that keep the solid keep the orientation of S, so the quotient surface is
closed, connected and orientable, of genus h.  The fixed points of a half-turn on S are the points where its axis crosses S.  Riemann-Hurwitz: (a) 2 - 2g = 2(2 - 2h) - c, so g = c/2 - 1 + 2h.
(b) By Lemma 4 the axis a has 2q(a) crossings.  O is not on S, so each crossing is kept by one half-turn only, and 2 - 2g = 4(2 - 2h) - 2(q(x) + q(y) + q(z)), so g = q(x) + q(y) + q(z) - 3 + 4h.
Check (`gpar.py`): all 144 solids and near-misses tested with 7, 8, 10, 11, 12 and 16 faces obey the relations.  Ten pairwise adjacent faces with a half-turn
form five swapped pairs (an even number of faces is kept, so none).  If exactly one of these pairs shares an even number of edges, c = 4 and the genus is odd; the near-misses have genus 5 and 7.

Data (exact arithmetic by `sw.py` and `par10.py` on hits and near-misses; not part of `verify_all.py`).  m(j, .) per orbit, up to the order of the orbits and the axes:
* 8 faces, 20 of 20 solids: (1,1,1), (1,1,1); O outside.
* 12 faces, 30 of 30 solids: (4,2,1), (1,1,2), (1,1,1); O outside, so every axis needs an orbit with an even number.
* 16 faces, 12 near-misses with 116 of 120 pairs: only odd numbers, (1,1,1) or (1,1,3); O outside.
* 11 faces (one half-turn), 18 solids: the five swapped pairs share 1, 1, 1, 1, 3 edges.
* 10 faces (one half-turn), 109 near-misses: 73 have a swapped pair with two common edges and miss another pair orbit; 34 miss exactly one pair,
  a swapped one, as Lemma 2 suggests; the other two have three swapped pairs with two common edges.

The data are of 2026-12-22. The restriction of Lemma 1 excludes no n by itself: the [solid with 10 faces](../research/12-faced-polyhedron/witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope) found a day later has nine pairs
with an even number of common edges, and n(n - 3)/2 = 35 is odd too.

## Correction

Until 2026-12-23 Lemma 3 said: let x be the point where the plane of p meets the axis; then e(p, rp) is odd exactly when the axis crosses S at x. This is false, because another face can pass through x.
Example (Codex): in the plane y = 0 take the polygon with the upper boundary (-2, 2), (-1, 1), (0, 3), (1, 1), (2, 2) (coordinates x, z), vertical sides down to z = 0 and a flat bottom, and extrude it over -1 <= y <= 1.
The half-turn about the z axis exchanges the faces in the planes z = x and z = -x. They have no common edge, and both planes meet the axis in the origin, where the axis crosses the bottom.
The proofs of Lemmas 4 and 5 used the old statement; their results are unchanged. We found no other text or program in this repository that used it.
