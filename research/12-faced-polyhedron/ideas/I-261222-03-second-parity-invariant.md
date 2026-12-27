---
id: I-261222-03
title: A second invariant for n = 1, 2 (mod 4) with a half-turn
date: 2026-12-22
status: open
origin: [owner, H-261222-03]
---

For n = 1, 2 (mod 4) some pair of faces must share an even number of edges, and with a half-turn this pair is swapped by the turn
([parity notes](../../../proofs/parity.md), PROVED-1). This alone does not exclude 9 or 10 faces: 73 of
109 near-misses with ten faces obey it and miss another pair.

Why it might help: 9 and 10 faces gave no hit in 2e10 and 6e10 steps, far below the trend from 8 to 11 (NUMERICAL). A second
invariant would turn this into a proof for symmetric solids, or show where to look.

Cheapest test: compare the ten-face near-misses that miss only a swapped pair with the 11-face solids, one session.

2026-12-23: the counts alone are no obstacle: the rule of E-261222-04 gives solids with 10, 14 and 18 faces (STATUS 3by). They have no half-turn; the solids of the rule with a half-turn all have a multiple of 4 faces.
So the question is now only about symmetric solids, and a search at 9 or 13 faces should not insist on a half-turn before it is answered.

2026-12-26, tested: the parity of the number of reflex edges is no such invariant. Two solids with 12 faces and no symmetry have 36 and 37 (counted from the cells, NUMERICAL); with a half-turn it only repeats the parity of the axis crossings.

2026-12-27, two answers.

* **The pattern is stronger.** Nearly complete lists of all types of planes with a half-turn ([E-261227-01](../experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md), NUMERICAL): 7 faces 1 of 7 types carries a solid, 8 faces 4 of 285; 5, 6, 9 and 10 faces none, the last among 3.29 million types. CONJECTURE: a solid with a half-turn has n = 0 or 3 (mod 4) faces.
* **Topology alone cannot prove it.** Codex (gpt-6.3-astra) was asked for a proof and found two closed surfaces in space with six pairwise adjacent faces, a half-turn and different corners everywhere, one with one even swapped pair (genus 2), one with three (genus 1). In the second even all edges are straight; only the faces are curved.
  Checked by [`six_faces.py`](../reviews/2026-12-27-night/six_faces.py) (both maps exactly, the embedding of the second one; that of the first one is Codex's argument with a branched covering, PROVED-1). So a proof must use that the faces are flat.
* For six flat faces with a half-turn Codex gave a short argument by the order of points on two half-lines; it breaks down for more faces, where a common line has room for corners that are not used. For n = 6 the result is known anyway.
* **Against the conjecture**: solids with 12 faces and genus 11, P1 and P2 among them, have an axis with two even swapped pairs. So one such pair costs edges, but it is not forbidden as such, and 10 faces may just be too few.
* **What exactly fails with 10 faces** (NUMERICAL, the 71 best states of 244 walks, each a closed polyhedron with one missing orbit of pairs, [`missing.py`](../reviews/2026-12-27-night/missing.py)): 41 times a swapped pair has no common edge; 30 times every swapped pair has one, and then a face of an even swapped pair misses one other face. In these 71 states the gap never lies elsewhere. **That was chance** (2026-12-27, seen by Codex, repeated with `missing.py`): of 123 further states of the same kind 7 have their gap at two other pairs, away from the only even swapped pair. The solids with 12 faces and 11 holes have two even swapped pairs, both complete.
  It is no property of one face alone: in worse states with 9 and 10 faces, where several orbits are missing, a single even swapped pair touched all other faces in 54 of 1,561 cases. So a proof must use all pairs at once.
* What is left to try: the plane of one face of an even swapped pair, with its two symmetric edges on one line and nothing at the axis between them.
