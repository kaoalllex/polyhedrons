---
id: I-261226-02
title: Warmer or colder - walk over arrangements of planes, led by the least number of missing pairs
date: 2026-12-26
status: tried
origin: [owner, I-261223-15, I-261225-01]
---

**One line**: the exact search says yes or no for every arrangement; let it say how far away a solid is instead, and walk downhill.

**Temperature**: the least number of orbits of pairs of planes without a common edge, over all closed solids on the planes with one disc on every plane. The search has this number built in (`setbudget` in `grp.hpp`), so far used with 0 and 1 only. It costs 1 to 3 ms with 11 planes.
**What is different from the annealing of 2026-12-22 and 2026-12-23**: there planes and cells moved together and the energy belonged to one choice of cells. Here the cells are always the best ones.

**Seen** (exploratory, NUMERICAL, one to six cores for a minute each): next to the known solids with 11 faces the temperature rises with the number of changed signs. From random planes 74 of 77 walks reach a solid with 8 faces in 5 s. With 11 faces about 100 walks end at 1 to 3, none at 0; walks that begin 5 to 15 changed signs away from a known solid come back in part, from 40 none of 21.
With 15 planes random starts have more than 14 missing orbits, so they would have to begin at glued solids.

**What would kill it**: the gate of [E-261226-02](../experiments/E-261226-02-missing-pairs-as-temperature/PLAN.md).
**If it passes**: 15 faces from the planes of a solid with 12 and a beam, or of one with 11 and four planes.

**2026-12-26, gate passed** ([E-261226-02](../experiments/E-261226-02-missing-pairs-as-temperature/CONCLUSION.md)): 17 solids with 11 faces in 300 core-minutes. Most walks stop at two missing orbits, so a finer temperature would help most.

**2026-12-26, evening** ([E-261226-03](../experiments/E-261226-03-descent-from-glued-solids/CONCLUSION.md)): from glued starts 11 faces come five times faster. With 15 planes the best of 171 walks stop at 4 missing orbits, and more than half of the searches hit their limit. Still open: a finer temperature.

**2026-12-26, night** ([page](../reviews/2026-12-26-judgement/README.md)): "stop at 4" was the limit of 300 nodes, not the landscape. Around six states with 15 planes it cut 1,042 of 1,716 neighbours and hid 99 of 104 better ones; with 30,000 nodes half of the cut ones are still undecided. So 15 planes need another way to compute this temperature, not more nodes.

2026-12-28: tried: the growth is led by this number; as a guide it is poor, edges and convex corners tell more ([strategy review](../reviews/strategy-review-2026-12-28.md)).
