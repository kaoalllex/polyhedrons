# Rotations of a polyhedron with pairwise adjacent faces

Label: PROVED-1 ([what this means](README.md#how-sure-is-this)): elementary, by an AI system. Two of its sessions found the theorem (without n >= 2k in one of them) and the corollary on 2026-12-25 without knowing of each other ([reports](../research/12-faced-polyhedron/reviews/2026-12-25-blocks/reviewer)). No second AI system and no person has read this text yet.

**Words** as in [nine faces have no symmetry](nine-faces-have-no-symmetry.md). P is a closed surface that does not pass through itself. Its faces are flat polygons without holes, different faces lie in different planes,
exactly three faces meet at every vertex, and every two faces share an edge. The solid S is P together with the bounded part of space inside it. Near an inner point of a face, S lies on exactly one side of the face.
Let r be a rotation about a line a, the axis, by 360/k degrees, k >= 2, that maps P to itself. Then it also maps S to itself. (A symmetry that is a rotation of order k always has such an r among its powers.)

> **Theorem.** Let a solid with n pairwise adjacent faces have a rotation of order k as a symmetry.
> 1. n leaves the remainder 0 or 1 after division by k.
> 2. If k >= 4, then n is a multiple of k, and n >= 2k.

> **Corollary.** If n >= 5 is odd, every symmetry of the solid is a rotation, and the symmetry group is one of these: only the identity; one half-turn; the rotations of odd order k about one axis;
> the same together with k half-turns about axes perpendicular to it, and then n is a multiple of k.

| Faces | What is left |
|---|---|
| 11, 17 | one half-turn |
| 13, 19 | one half-turn, or an axis of order 3 |
| 15 | one half-turn, or an axis of order 3 or 5, with or without half-turns perpendicular to it |

## Proof of the theorem

**(a) No face lies in a plane through the axis.** Suppose that the plane H of a face X contains a.

* *k is even.* A power h of r is the half-turn about a. It maps H to itself, so it maps X to itself, because X is the only face in H. It maps S to itself and exchanges the two sides of H.
  But S lies on the same side of X near all inner points of X, because the interior of X is connected. This is a contradiction.
* *k is odd.* Then H, rH and r²H are three different planes, because a plane through a returns to itself only after a turn by a multiple of 180 degrees. So X, rX and r²X are three different faces.
  X and rX share an edge e. It lies in H and in rH, so it lies on a, and r fixes each of its points. So e = r(e) is also an edge of rX and r²X. But an edge belongs to only two faces.

**(b) At most one face is mapped to itself by one of the rotations r, r², ..., r^(k-1); all other faces form orbits of k faces.** If such a rotation maps a face to itself, it maps its plane to itself.
Then the plane is perpendicular to a or contains a, and (a) excludes the second case. Two planes perpendicular to a are parallel, so their faces would share no edge. This proves part 1. Call this face X0, if there is one. All rotations about a keep its plane, so r maps X0 to itself.

**(c) If k >= 4, the axis meets P in no point outside X0, and in no point of the boundary of X0.** Let p be a point of P on the axis. At most three faces contain p, and r permutes them, because it fixes p. An orbit of k >= 4 faces has no room there. So X0 is the only face that contains p.

**(d) If k >= 4, there is no X0.** Suppose there is one. It is a closed disc and r maps it to itself, so by Brouwer's theorem r fixes a point of X0. The only fixed point of r in the plane of X0 is its point O on the axis. So O lies in X0, by (c) it is an inner point of X0, and it is the only point of P on the axis.
The axis is perpendicular to X0, so one of its two half-lines from O starts into the interior of S. It never meets P again, so it stays in S. But S is bounded. So n is a multiple of k.

**(e) n = k is impossible for k >= 4.** Then all planes are images of one plane H under powers of r, and by (a) and (d) H neither contains a nor is perpendicular to it.
If H meets a in a point O, all planes pass through O. If not, all planes are parallel to a. In both cases every part of space between the planes is unbounded: with a point it contains a half-line. But S is bounded and consists of such parts. So n >= 2k. ∎

## Proof of the corollary

The symmetry group is finite and fixes the centroid Z of the vertices, so all axes contain Z. Let n be odd.

**(f) No two half-turns have perpendicular axes.** Let h and h' be half-turns about perpendicular axes b and b'. A face that h keeps lies in a plane perpendicular to b, by (b). h' reverses b, so it maps this plane to a parallel plane or to itself.
Parallel planes share no edge. If the plane is mapped to itself, it contains Z and so b', which (a) excludes. So h keeps no face, the faces come in pairs, and n is even: a contradiction.

**(g) The rotations.** By the theorem a rotation of even order k >= 4 would make n even. A finite group of rotations is cyclic, dihedral, or the rotation group of a tetrahedron, a cube or an icosahedron. The last three contain two half-turns with perpendicular axes,
and so does a dihedral group with an axis of even order. This leaves the groups of the list. In the last one let r be a rotation of order k and h a half-turn about a perpendicular axis. A face that r keeps lies in a plane perpendicular to the axis of r; as in (f), h excludes it.
So all faces form orbits of k faces.

**(h) No other symmetries.** Suppose that there is a symmetry that is not a rotation. One of its odd powers s has an order 2^m, m >= 1, and is not a rotation either. If m = 1, s is the reflection in a plane, which [Lemma M](nine-faces-have-no-symmetry.md) excludes, or the reflection in the point Z.
The second one maps the plane of a face to a parallel plane, or to itself with its sides exchanged; both are impossible. If m >= 2, a power h of s is a half-turn, and s reverses its axis b. By (b) h keeps exactly one face X, because n is odd. s commutes with h, so s keeps X too.
But the plane of X is perpendicular to b, so s exchanges its two sides, which is impossible as in (a). ∎

## Remarks

* For k = 2 and 3 the axis may meet an edge or a vertex, so (c) fails. The regular tetrahedron has 4 = 3 + 1 faces and a rotation by 120 degrees that keeps one of them; the solid of Szilassi has 7 = 3 · 2 + 1 faces and a half-turn that keeps one.
* The theorem also holds for affine maps, because every affine symmetry is an isometry for a suitable inner product ([why](nine-faces-have-no-symmetry.md)).
* It does not say that the remaining rotations occur.
