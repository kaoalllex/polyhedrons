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
