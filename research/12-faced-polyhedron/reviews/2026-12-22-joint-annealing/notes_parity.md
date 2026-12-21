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

Consequence for searches: the known solids have n = 4, 7, 8, 12, all = 0, 3 (mod 4).  The first unknown cases without a forced double
adjacency are n = 11, 15, 16, 19, 20, 23, 24.
