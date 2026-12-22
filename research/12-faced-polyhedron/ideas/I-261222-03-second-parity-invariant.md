---
id: I-261222-03
title: A second invariant for n = 1, 2 (mod 4) with a half-turn
date: 2026-12-22
status: open
origin: [owner, H-261222-03]
---

For n = 1, 2 (mod 4) some pair of faces must share an even number of edges, and with a half-turn this pair is swapped by the turn
([parity notes](../reviews/2026-12-22-joint-annealing/notes_parity.md), PROVED-1). This alone does not exclude 9 or 10 faces: 73 of
109 near-misses with ten faces obey it and miss another pair.

Why it might help: 9 and 10 faces gave no hit in 2e10 and 6e10 steps, far below the trend from 8 to 11 (NUMERICAL). A second
invariant would turn this into a proof for symmetric solids, or show where to look.

Cheapest test: compare the ten-face near-misses that miss only a swapped pair with the 11-face solids, one session.
