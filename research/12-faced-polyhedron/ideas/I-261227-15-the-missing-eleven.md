---
id: I-261227-15
title: The missing solid with 11 faces - near-solids with 15 faces hold 7, 8 and 12 faces, never 11
date: 2026-12-27
status: tried
origin: [I-261225-01, I-261227-02, E-261227-02]
---

**One line**: every known solid with a half-turn holds smaller ones, so grow 15 faces from planes that carry a solid with 11 faces and never let that solid become impossible.

**Seen** (NUMERICAL, complete search on every choice of pairs of planes):

| Near-solids with 15 faces, at most 3 missing orbits of pairs | Hold a complete solid with |
|---|---|
| 37 face maps, grown from 12 faces and a beam | 7 faces: 29 of 37; 8 faces: 35; 12 faces: 34; **11 faces: none** |

The solids with 11 faces themselves always hold one with 7 and one with 8 faces. The near-solid with 101 of 105 pairs of [E-261227-02](../experiments/E-261227-02-new-sheets-led-by-missing-pairs/CONCLUSION.md) holds one with 11 faces by construction; it is the only good one of this kind so far.

**Only 12 types.** Random walks through the shapes of the 30 known solids with 11 faces (1,500 shapes) never leave the 12 known types of planes.

**The old region is nearly used up.** 64 core-minutes of growth from all states of the day met 37 maps with at most three missing orbits; 33 of them were known, 112 are known in all.

**Tools made for this** (options of [`grow.cpp`](../reviews/2026-12-27-day/grow.cpp)): the old planes keep their type (`TYPE`), new planes start near old ones (`NEARP`), and a step searches only around the places where the planes changed (`LAYERS`, `FOCUS`). Together four to five times as many families reach five missing orbits in the same time. Heavier weights for the pairs of the beam did not help with 15 faces.

**Runs in**: [E-261227-04](../experiments/E-261227-04-fifteen-from-eleven/PLAN.md).

**A caution**: in the step from 7 to 11 faces the seven planes that carry the smaller solid are not the seven faces that keep its map. So a solid with 15 faces need not hold one with 11 on its own planes.

2026-12-28: tried: done in E-261227-04, no solid with 15 faces ([strategy review](../reviews/strategy-review-2026-12-28.md)).
