---
id: E-261225-01
title: Fifteen pairwise adjacent faces as a solid with 12 faces and a beam of three planes
date: 2026-12-25
status: done
direction: [DR20]
origin: [I-261225-01, H-261222-01]
tests: [H-261222-01]
produces: []
preregistered: true
concluded: 2026-12-26
verdict: LOW-YIELD@105 core-h, valid controls, no solid with 15 faces; night 2 stopped by the owner after a quarter
---

> Scores T D F G R: 2 2 2 2 2, J 2, exploit | items 1a and 1b of the [week plan](../../ROADMAP-archive.md#week-plan-15-faces-by-gluing-2026-12-25) | [`PLAN.md`](PLAN.md), runner [`beam.py`](beam.py). **Item 1a done 2026-12-25**: control passed (24 walks with a solid with 11 faces), no solid with 15 faces over the solid of the even rule ([amendment 1](PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces)). **Night 1 done 2026-12-26**: valid control, no solid with 15 faces ([conclusion](CONCLUSION.md)). Night 2 was stopped after 188 of 720 units, no solid.

## Goal

A closed polyhedron with 15 pairwise adjacent faces (S1, any genus, one half-turn) as 12 + 7 - 4: a known solid with 12 faces keeps its type, three new planes lie on it like the beam in the solids with 11 faces, and every type of planes met on the way gets a complete search.

## Set-up, as approved

* Program: [`glue.cpp`](../../reviews/2026-12-25-blocks/glue.cpp) with a random start before every walk (`BURN` 10,000, 30,000 for the even rule), 40 types per walk, `XBLOCKS=2 NOCORE=2`, no limit of exceptions. Commands, measured prices and the list of first places: [final checks](../../reviews/2026-12-25-final-checks/README.md).
* The runner records walks, types, searches and cut searches for every place and survives stop and start.
* **Control**: 8 blind runs of 5 min for 11 faces with the command of the night. About 20 walks with a solid are expected; fewer than 8 is a failure, and nothing is searched for 15 until it is explained.
* **By day** (item 1a): the solid of the even rule with 12 faces, its 8 first places for 45 min, its other 112 places for 30 min, 8 cores.
* **Night 1** (item 1b): the 3,952 first places of the 494 types glued with K1 or K2, all equally often, 6 cores, 8 h. **Night 2**, only if the control inside night 1 passes: their other 55,328 places.

## What the outcomes mean

* A solid with 15 faces: `candidate-check`, then registration; 19 faces next.
* None: no exclusion. If one walk in a hundred at a right place finds a solid, as with 11 faces, night 1 finds a single right gluing with probability 0.30 and ten with 0.97. After both nights this form is parked with its walks per place.
