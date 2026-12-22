# Parity of face-neighbourly polyhedra (PROVED-1, AI-written, elementary)

Setting: S is a closed connected embedded polyhedral surface with n faces (closed discs in distinct planes), every vertex on exactly three
faces, genus g.  e(p, q) is the number of common edges of the faces p and q.

Lemma 1.  E = 3(n - 2 + 2g), so E = n (mod 2).  If every two faces are adjacent, the number of pairs {p, q} with e(p, q) even is
congruent to n(n - 3)/2 (mod 2).  So for n = 1, 2 (mod 4) at least one pair shares an even number, hence at least two, edges.
Proof.  3V = 2E and V - E + n = 2 - 2g give E = 3(n - 2 + 2g) = n (mod 2).  The sum of e(p, q) over the pairs is E, so the number of pairs
with odd e(p, q) is E = n (mod 2), and C(n, 2) - n = n(n - 3)/2 is odd exactly for n = 1, 2 (mod 4).

Lemma 2.  If S is invariant under a half-turn r and n = 1, 2 (mod 4), some pair {p, rp} with p != rp shares an even number of edges.
Proof.  r permutes the pairs with even e; pairs that r moves come in twos, so one even pair is r-invariant.  If both of its faces were
r-invariant, both planes would be perpendicular to the axis (parallel, not adjacent) or one would contain the axis; planes that contain the
axis are excluded in the classes used here.

Lemma 3.  Let r be a half-turn with S invariant, and x_p the point where the plane p meets the axis.  Then e(p, rp) is odd exactly when the axis
crosses S at x_p.  The line p cap rp is perpendicular to the axis at x_p and r-invariant; edges that avoid x_p come in twos.
An r-invariant face contains its point of the axis (an involution of a disc has a fixed point).

Lemma 4 (three half-turns).  Let S be invariant under the group D2 of the half-turns about three perpendicular axes through O, let n = 4k with
every plane in an orbit of four, no plane through O and no vertex on an axis.  For a plane p of the orbit j and an axis a let m(j, a) be the number of common edges
of p and its image under the half-turn about a.  Then the number q(a) of orbits j with m(j, a) odd has the same parity for the three axes; it is odd
exactly when O lies inside S.
Proof.  The four planes of an orbit meet the axis a in two opposite points, two planes in each.  By Lemma 3 the axis crosses S there exactly
when m(j, a) is odd.  So the half-axis from infinity to O crosses S exactly q(a) times, and O is inside exactly when q(a) is odd.

Data (EXACT, `sw.py` on hits and near-misses).  m(j, .) per orbit, up to the order of the orbits and the axes:
* 8 faces, 20 of 20 solids: (1,1,1), (1,1,1); O outside.
* 12 faces, 30 of 30 solids: (4,2,1), (1,1,2), (1,1,1); O outside, so every axis needs an orbit with an even number.
* 16 faces, 12 near-misses with 116 of 120 pairs: only odd numbers, (1,1,1) or (1,1,3); O outside.
* 11 faces (one half-turn), 18 solids: the five swapped pairs share 1, 1, 1, 1, 3 edges.
* 10 faces (one half-turn), 109 near-misses: 73 have a swapped pair with two common edges and miss another pair orbit; 34 miss exactly one pair,
  a swapped one, as Lemma 2 suggests; the other two have three swapped pairs with two common edges.

Consequence for searches: the known solids have n = 4, 7, 8, 11, 12, all = 0, 3 (mod 4).  The first unknown cases without a forced double
adjacency are n = 15, 16, 19, 20, 23, 24.
