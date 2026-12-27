---
id: I-261227-03
title: One formula with the face map itself unknown, and a search that keeps a few outlines and invents the rest
date: 2026-12-27
status: tried
origin: [E-261223-01, E-261227-02, I-261227-02]
---

**One line**: do not walk through planes and do not test maps one by one. Let the solver choose the outlines of all faces and the signs of all determinants together, and give it a few outlines of a near-solid as a start.

**How** ([`onemap.py`](../reviews/2026-12-27-day/onemap.py)): one variable for every possible edge (faces a and b meet between the corners a b c and a b d), one for every sign of four planes, merged by the half-turn. Any number of holes, three faces at every corner. The idea comes from a blind session (Codex); it differs from the formula for nine faces ([E-261223-01](../experiments/E-261223-01-nine-faces-one-formula/README.md)), where the solid cells were the unknowns.

**Controls**: every real solid tried is accepted, 584 of 584 (7, 8, 11, 12, 15 and 16 faces, near-solids included). With nothing given it finds the solid of Szilassi in 0.2 s and one with 8 faces and 3 holes in seconds, and refuses 5 and 6 faces. With the outlines of 4 of 11 faces it gives back the known solid in one second.

**Why it matters**: it says why a near-solid is a dead end (which few outlines already exclude every full solid), and it searches a region no walk can reach: from near-solids with 11 faces, two of six orbits kept, a full solid came after 15 s on one core.

**Next** (for the strategy review): the numbers for 15 faces are on the [page of the day](../reviews/2026-12-27-day/README.md#one-formula-for-all-face-maps). A night of it needs a plan: which near-solids, how many outlines kept, the control with 11 faces inside. 13 faces with a half-turn could be decided the same way, one outline of the kept face after the other.
