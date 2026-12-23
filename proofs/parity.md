# Parity of polyhedra with pairwise adjacent faces

Label: PROVED-1 ([what this means](README.md#how-sure-is-this)): elementary, written by an AI session, read once by a second AI system (Codex, gpt-6.3-astra), whose objection to Lemma 2 is repaired here; no person has reviewed it. The small programs named below are in [this folder](../research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing).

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
the solid inside S, and the solid lies on one side of the plane of p all along the face p, but a half-turn about a line in this plane exchanges its two sides.  So both planes are
perpendicular to the axis, hence parallel and different, and p and q have no common edge, although every two faces are adjacent.  So r exchanges p and q.

Lemma 3.  Let r be a half-turn with S invariant, and x_p the point where the plane p meets the axis.  Then e(p, rp) is odd exactly when the axis
crosses S at x_p.  The line p cap rp is perpendicular to the axis at x_p and r-invariant; edges that avoid x_p come in twos.
An r-invariant face contains its point of the axis (an involution of a disc has a fixed point).

Lemma 4 (three half-turns).  Let S be invariant under the group D2 of the half-turns about three perpendicular axes through O, let n = 4k with
every plane in an orbit of four, no plane through O and no vertex on an axis.  For a plane p of the orbit j and an axis a let m(j, a) be the number of common edges
of p and its image under the half-turn about a.  Then the number q(a) of orbits j with m(j, a) odd has the same parity for the three axes; it is odd
exactly when O lies inside S.
Proof.  The four planes of an orbit meet the axis a in two opposite points, two planes in each.  By Lemma 3 the axis crosses S there exactly
when m(j, a) is odd.  So the half-axis from infinity to O crosses S exactly q(a) times, and O is inside exactly when q(a) is odd.

Lemma 5 (genus and axis crossings).  (a) If S is invariant under a half-turn whose axis crosses S in c points, then g = c/2 - 1 (mod 2).
(b) Under the assumptions of Lemma 4, g = q(x) + q(y) + q(z) + 1 (mod 4).
Proof.  Rotations that preserve the solid preserve the orientation of S, so the quotient surface is closed, connected and orientable, of genus h.
The fixed points of a rotation on S are the points where its axis crosses S.  Riemann-Hurwitz: (a) 2 - 2g = 2(2 - 2h) - c, so g = c/2 - 1 + 2h.
(b) The 2q(a) crossings on the axis a have stabilizers of order 2, so 2 - 2g = 4(2 - 2h) - 2(q(x) + q(y) + q(z)) and g = q(x) + q(y) + q(z) - 3 + 4h.
By Lemma 3, c is the number of swapped pairs with an odd number of common edges, plus one if a face is perpendicular to the axis.
Check (`gpar.py`): all 144 solids and near-misses tested with 7, 8, 10, 11, 12 and 16 faces obey the relations.  Ten faces with one even swapped pair
have c = 4, so their genus is odd; the near-misses have genus 5 and 7.

Data (exact arithmetic by `sw.py` and `par10.py` on hits and near-misses; not part of `verify_all.py`).  m(j, .) per orbit, up to the order of the orbits and the axes:
* 8 faces, 20 of 20 solids: (1,1,1), (1,1,1); O outside.
* 12 faces, 30 of 30 solids: (4,2,1), (1,1,2), (1,1,1); O outside, so every axis needs an orbit with an even number.
* 16 faces, 12 near-misses with 116 of 120 pairs: only odd numbers, (1,1,1) or (1,1,3); O outside.
* 11 faces (one half-turn), 18 solids: the five swapped pairs share 1, 1, 1, 1, 3 edges.
* 10 faces (one half-turn), 109 near-misses: 73 have a swapped pair with two common edges and miss another pair orbit; 34 miss exactly one pair,
  a swapped one, as Lemma 2 suggests; the other two have three swapped pairs with two common edges.

The data are of 2026-12-22. The restriction of Lemma 1 excludes no n by itself: the [solid with 10 faces](../research/12-faced-polyhedron/witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope) found a day later has nine pairs
with an even number of common edges, and n(n - 3)/2 = 35 is odd too.
