---
id: I-261224-02
title: Balanced planes - at every corner of the arrangement half of the other planes have it on the inner side
date: 2026-12-24
status: tried
origin: [I-261224-01, I-261223-16, E-261222-04]
---

**One line**: turn every plane so that the solid lies on its inner side. Then every point where three planes meet is on the inner side of half of the other planes, as nearly as the parity allows. Search only among such sets of planes.

**Seen** ([exact check](../reviews/2026-12-24-balanced-planes/balance.py)): the stored solids with 10, 12, 14, 16 and 24 faces and 14 sizes of the even rule have only (n - 4)/2 and (n - 2)/2 inner planes among the other n - 3. The solids with 11 faces and Szilassi obey it together with one more plane (EMPIRICAL, floating point); this plane can often be infinity turned over. Some solids with 12 faces and only a half-turn are one step away, so this is not a law.
**The same in other words**: the inner normals, as vectors in R^4, are the Gale diagram of a neighbourly polytope with n vertices in dimension n - 5 (for odd n: n + 1 vertices, dimension n - 4). Such polytopes are a studied class with known ways to build them for every n (sewing).

**Why it may be so**: if all cells with more than half of the planes on their inner side were solid, every two planes would share an edge by themselves. The known solids are this set with corrections on the middle levels.

**Use**: (1) [`archb.cpp`](../reviews/2026-12-24-balanced-planes/README.md): 11 faces from nothing in 58 s and 24 s on one core, before about 400 s; made for 13 and 15 planes as well, not run long yet. (2) As extra clauses in a SAT formula for given maps, for example the five UNKNOWN orbits of the strict 12-face problem: it can only find solutions, an UNSAT with it says nothing about the map. (3) Build balanced sets by sewing instead of sampling.
**Measured the same day** ([table](../reviews/2026-12-24-balanced-planes/README.md#the-same-afternoon)): the control on 12 faces failed (two runs of 300 s) and one search at 15 planes costs 173 ms and mostly stays undecided. So no night with `archb`.
**Stronger form for 11 faces**: two planes are removable, the other ten are exactly balanced and always have the same neighbourly complex (not the same arrangement, corrected on 2026-12-25).
**Next**: [I-261224-03](I-261224-03-fifteen-faces-in-two-steps.md), 15 faces from the known solids with 12.
**What would kill it**: a solid far from balance, or no solid with 12 or 14 faces from nothing in a time that found 11 many times over.

2026-12-25: the law also holds for 7 faces (four planes can be left out). It is now the filter of the gluing search ([blocks](../reviews/2026-12-25-blocks/README.md)). Literature: balanced planes are the Gale dual of a neighbourly polytope (Padrol, arXiv:1202.2810; Sturmfels 1988), and there are no lists for 12, 14 or 16 planes.

**2026-12-26, the first killing condition has come true** ([page](../reviews/2026-12-26-judgement/README.md)): a family with 12 faces and genus 8 is 36 to 60 steps away from balance, and about half of the 2,647 types with 12 faces known before are 8 to 12 steps away. So balance describes the known solids with 11 faces and the even rule, not solids in general. As a filter it may be used only for a search that is meant to stay near those.
