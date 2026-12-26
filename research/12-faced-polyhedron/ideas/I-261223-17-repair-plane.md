---
id: I-261223-17
title: Repair plane - every known solid with 11 faces is a near-solid with 10 faces and one plane that repairs it
date: 2026-12-23
status: tried
origin: [I-261223-16, I-261222-01]
---

**One line**: take the crossing plane x away from a solid with 11 faces and a closed solid with 10 faces is left that misses exactly two pairs, one orbit of the half-turn. x cuts one small piece off (5 or 9 cells in the four looked at) and repairs both pairs.

**Seen** (exact arithmetic, exploratory; 29 stored solids, 29 of 29): all ten faces stay discs, 43 of 45 pairs adjacent. In the registered solid no other plane has this property.
Second pattern: in the middle of the four edges ac, ad, bc, bd of the [core](I-261223-16-core-tetrahedron.md) the solid is convex or reflex. All even solids looked at (8 to 16 faces) have an even number of reflex edges (0 or 2), all 48 solids with 11 faces exactly one. No reason known.

**Test of the method** ([programs](../reviews/2026-12-23-fresh-look/README.md)): annealing in core coordinates makes near-solids with 10 faces and a half-turn, then all places of x and all cuts are tried. 10 solids with 11 faces in about 100 core-seconds, all pass the exact check; the old annealing needs about 111 core-minutes for one.

**Why it matters**: 15 = near-solid with 14 faces + x, with a half-turn (x has one free number, about 100 to 200 places). For 13 the half-turn is doubtful: it is impossible for 9 and was never found for 10 or 14, so search 12 + x without symmetry.
**Not reached yet**: near-solids with 12 and 14 faces that a plane repairs. A random cut of the complete solid with 10 faces always loses five pairs or more, so complete solids are no start.
**Later the same evening** ([results](../reviews/2026-12-23-fresh-look/README.md#results-and-failures)): a faster annealer (`fb.cpp`, moves of planes about 6 times faster at 14 planes) and starts by the step n to n + 2 of the even rule give solids with 10, 12 and 14 faces without any symmetry in seconds. The same from 11 to 13 and, with the half-turn, from 11 to 15 stops at 3.2 and 2.6.
The 29 repairable near-solids with 10 faces have one reflex core edge, as the solids with 11 faces do. This is not enough: of 133 near-solids from `fb`, 60 with one reflex edge and 73 with two, none was repaired.
**Next**: near-solids with 14 faces and one reflex core edge, grown from the repairable ones with 10 faces (lowest energy so far 3.2, about 2 is needed); then a plan with 11 faces as live control. **What would kill it**: no near-solid with 14 faces in a night, or thousands of them without a repair.

2026-12-25: its gate is passed and it is a step of the present search. For 15 faces one missing pair orbit is a guess, no law: without x the solid with 11 faces misses one orbit of pairs, the solid with 7 faces two ([blocks](../reviews/2026-12-25-blocks/README.md)).

2026-12-26: [`addx.cpp`](../reviews/2026-12-26-judgement/addx.cpp) repairs all 16 near-solids made from known solids with 11 faces, but blind it found nothing: 6 units with 11 faces in E-261226-04 (one core-hour), 155 near-solids with 10 planes before. The near-solids that annealing meets are the wrong ones.
