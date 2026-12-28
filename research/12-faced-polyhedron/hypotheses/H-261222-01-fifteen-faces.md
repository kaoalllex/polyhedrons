---
id: H-261222-01
title: A closed polyhedron with 15 pairwise adjacent faces exists
date: 2026-12-22
status: open
origin: [I-261222-01]
---

CONJECTURE (S1, genus free). Solids are known with 4, 7, 8, 11, 12, 16 and 24 faces. All these counts leave 0 or 3 after
division by 4, and between 4 and 16 only 15 is missing from that pattern. The rival: no such solid exists.

Evidence so far: 7.6e9 steps with the symmetry D3 ended at one face in two pieces, no hit
([review](../reviews/strategy-review-2026-12-22.md)). NUMERICAL, no weight against existence.

A verified solid proves it. Misses of a random search never refute it.

2026-12-23 (E-261222-02, night 1): no solid in 2.6e10 steps from merged 16-face solids (16 core-hours, valid control at 11 faces); the best runs miss by one face in two pieces.
Since then solids are known for every even number of faces from 8 on (STATUS FD13), so the pattern "0 or 3 after division by 4" is no longer a reason for 15.
2026-12-23 (E-261223-02): 15 faces over two frames or from the planes of the solids with 16 and 18 faces were planned and not run, because 13 faces are already too large for the formulas. No new evidence.

2026-12-23, [E-261223-05](../experiments/E-261223-05-growth-from-plates/CONCLUSION.md): growth of a solid with 11 faces by two planes at once, with its half-turn, gives no solid with 15 faces in five complete cases (UNSAT-SOLVER, one seed). No weight against existence.

2026-12-23, evening ([fresh look](../reviews/2026-12-23-fresh-look/README.md)): growth from 11 faces by two pairs of planes with the half-turn, about 300 s, lowest 2.6; the night above had come closer (1.6). Among odd numbers the remainder 3 after division by 4 still fits everything: 7 and 11 exist, 5 does not, 9 and 13 were not found. A guess, no weight.

2026-12-25, exploratory: stronger as a guess, no solid. The known solids with 11, 12 and 16 faces are glued from smaller ones ([I-261225-01](../ideas/I-261225-01-growth-by-four.md)), and 15 = 12 + 7 - 4 = 11 + 8 - 4 would be the next; the first searches of this kind for 15 faces found nothing and are far from complete ([blocks](../reviews/2026-12-25-blocks/README.md)).

2026-12-25, evening ([final review](../reviews/strategy-review-2026-12-25-final.md)): those first searches carry no weight, because every walk began at the same planes and a filter lost the known solids. The pattern "even + 3" rests on 11 alone. The first run with a working control is [E-261225-01](../experiments/E-261225-01-beam-on-twelve-faces/README.md).

2026-12-25, night ([E-261225-01](../experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces), day part): with a valid blind control no beam was found on the solid of the even rule with 12 faces. That makes this one gluing less likely, it says nothing against 15 faces over other types.

2026-12-26 ([E-261225-01, night 1](../experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md)): no beam at the first places of all 494 types either, with a valid control. If 15 faces are as easy to hit as 11, few right gluings are left there; nothing is excluded.

2026-12-26 ([E-261226-01](../experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md)): two more sheets in both thin plates gave no solid with 15 faces for any of the 30 known solids with 11 faces, about 11,000 types of planes each, valid control. One start that works would have been found with probability about 0.7 if it is as easy as from 8 to 12 faces. Little weight, no exclusion.

2026-12-26, evening ([E-261226-03](../experiments/E-261226-03-descent-from-glued-solids/CONCLUSION.md)): descents led by the number of missing pairs, from a solid with 12 faces and a beam, stop at 4 or more missing orbits; no weight. More promising: a recipe that builds 11 faces from 7 ([I-261226-03](../ideas/I-261226-03-hub.md)), whose next size would be 15.

2026-12-26, night ([page](../reviews/2026-12-26-judgement/README.md)): the last point loses its weight, the walks were stopped by a limit of the search. New: annealing from random planes finds solids with 12 faces that the lists did not have, one whole family of genus 8 among them, so all searches for 15 since 2026-12-24 covered one part of the possible shapes only. No change of the credence.

2026-12-27 ([E-261227-02](../experiments/E-261227-02-new-sheets-led-by-missing-pairs/CONCLUSION.md)): four new sheets at any two planes of the 12 types with 11 faces give no solid with 15 faces in 8,800 walks, valid control (81 solids from 8 to 12 faces). The nearest has 101 of 105 pairs (EXACT as a polyhedron). The way "11 faces and thin sheets" is closed for planning; nothing against 15 faces over other shapes. In favour, weakly: solids with a half-turn exist for n = 0 and 3 (mod 4) and for no other small n ([E-261227-01](../experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md)), and 15 is of that class. Credence unchanged.

2026-12-28 ([E-261227-04](../experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md)): no solid with 15 faces and a half-turn in 60 core-hours of growth from all known solids with 11 and 12 faces, at best one missing orbit, always the face on the axis with one pair (ten near misses, EXACT). The same procedure finds solids with 16 faces in 4 core-hours without a hint. NUMERICAL; weight against solids with a half-turn that hold a known smaller one, none against others.

2026-12-28, [strategy review](../reviews/strategy-review-2026-12-28.md): credence 0.60 to 0.45. 112 more codes made after real ones give nothing (NUMERICAL). In both dead ends with 103 of 105 pairs the kept face touches the second pair above it or the second pair below it, never both. No growth before there is a reason for this on paper.
