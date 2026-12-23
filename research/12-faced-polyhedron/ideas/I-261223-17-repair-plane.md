---
id: I-261223-17
title: Repair plane - every known solid with 11 faces is a near-solid with 10 faces and one plane that repairs it
date: 2026-12-23
status: open
origin: [I-261223-16, I-261222-01]
---

**One line**: take the crossing plane x away from a solid with 11 faces and a closed solid with 10 faces is left that misses exactly two pairs, one orbit of the half-turn. x cuts one small piece off (5 or 9 cells in the four looked at) and repairs both pairs.

**Seen** (exact arithmetic, exploratory; 29 stored solids, 29 of 29): all ten faces stay discs, 43 of 45 pairs adjacent. In the registered solid no other plane has this property.
Second pattern: in the middle of the four edges ac, ad, bc, bd of the [core](I-261223-16-core-tetrahedron.md) the solid is convex or reflex. All even solids looked at (8 to 16 faces) have an even number of reflex edges (0 or 2), all 48 solids with 11 faces exactly one. No reason known.

**Test of the method** ([programs](../reviews/2026-12-23-fresh-look/README.md)): annealing in core coordinates makes near-solids with 10 faces and a half-turn, then all places of x and all cuts are tried. 10 solids with 11 faces in about 100 core-seconds, all pass the exact check; the old annealing needs about 111 core-minutes for one.

**Why it matters**: 15 = near-solid with 14 faces + x, with a half-turn (x has one free number, about 100 to 200 places). For 13 the half-turn is doubtful: it is impossible for 9 and was never found for 10 or 14, so search 12 + x without symmetry.
**Not reached yet**: near-solids with 12 and 14 faces. In 48 s on one core each the annealer stopped at energy 1.6 (12) and 4.7 (14); 1 or less is needed. A random cut of the complete solid with 10 faces always loses five pairs or more, so complete solids are no start.
**Next**: make `fa.cpp` 5 to 10 times faster (energy only for planes that change), then a plan with 11 faces as live control. **What would kill it**: no near-solid with 14 faces in a night, or thousands of them without a repair.
