---
id: H-261223-02
title: A closed polyhedron with 13 pairwise adjacent faces exists
date: 2026-12-23
status: parked
origin: [I-261223-06]
---

CONJECTURE (S1, genus free). Solids are known for every even number of faces from 8 on (STATUS FD13) and, among the odd numbers, for 7 and 11. The rival: 11 is an exception and 13 does not exist.

Evidence so far: none for 13 itself. The first reason, a series 4 + 4 + r over two frames ([I-261223-06](../ideas/I-261223-06-two-frames.md)), is weak: random sets of 11 planes have two frames in 22 % of the cases.

Tried without success (E-261223-02, 2026-12-23, UNSAT-SOLVER, single cases only): one plane of the registered solid with 11 faces becomes three (I-261223-04); two single planes of three such solids become two each (151 of 168 cases decided); two new
planes that lie like one old plane, with a half-turn (36 of 36 decided). With only the frames kept, 13 faces stay open after 15 minutes per case, so nothing is known there.

Hardly searched: annealing with a rotation by 120 degrees made 1.6e9 steps with 726 near-misses and no solid, and two formula runs stayed open after 12 min ([log](../reviews/2026-12-22-joint-annealing/logs/batches_4_to_8.log)); The pilot of E-261223-03 added 1.2e10 steps: no solid, but two exact near-misses with 75 of 78 pairs adjacent (genus 11). With a half-turn a parity question is open for n = 1 (mod 4)
([I-261222-03](../ideas/I-261222-03-second-parity-invariant.md)); nine faces have none (FD14).

A verified solid proves it. Misses and UNSAT results for single frames never refute it.

2026-12-23, end of E-261223-03: 493 more near-misses with a rotation by 120 degrees, each with its own formula, no solid; no weight against existence. New way: solids with 11 faces that have thin plates ([I-261223-08](../ideas/I-261223-08-eleven-faces-with-plates.md)).

2026-12-23, [E-261223-05](../experiments/E-261223-05-growth-from-plates/CONCLUSION.md): growth of solids with 11 faces by one plane gives no solid with 13 faces in ten complete cases (UNSAT-SOLVER, kept thick cells). No weight against existence.

2026-12-23, evening ([fresh look](../reviews/2026-12-23-fresh-look/README.md)): growth from 11 faces without symmetry ends at closed solids on 13 planes with all 78 pairs of planes adjacent, two planes with two faces each (EXACT, [I-261223-18](../ideas/I-261223-18-planes-instead-of-faces.md)). The same program finds 10, 12 and 14 faces. No weight against existence.

2026-12-25, exploratory: a rotation of order four or more is impossible with 13 faces ([lemma](../../../proofs/rotations.md), STATUS FD15, PROVED-1). The solids with 11 faces are a solid with 8 faces and three more planes, so 13 could be a solid with 10 faces and three more ([I-261225-02](../ideas/I-261225-02-beam-on-ten-faces.md)); not tried yet.

2026-12-26 ([E-261226-01](../experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md)): two more sheets in one thin plate gave no solid with 13 faces for any of the 30 known solids with 11 faces, about 72,000 types of planes each. The control is valid for the program, but all its solids add 2n vertices, which parity forbids from 11 to 13. Almost no weight; this way is closed for planning.

2026-12-26, night ([page](../reviews/2026-12-26-judgement/README.md)): the way to 13 through the 12 types with 11 faces stays closed, and that list is now closed under single steps. New starts are the many solids with 12 faces that annealing finds from random planes. No change of the credence.

2026-12-27 ([E-261227-01](../experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md), [E-261226-05](../experiments/E-261226-05-walks-in-the-hub/CONCLUSION.md)): with 10 faces no type of planes with a half-turn carries a solid (3.29 million types, nearly all), with 5, 6 and 9 none either. 13 is of the same class (n = 1 or 2 mod 4), where at least one swapped pair of faces must share an even number of edges. So 13 faces with a half-turn are less likely than before (CONJECTURE, [I-261222-03](../ideas/I-261222-03-second-parity-invariant.md)); against that, solids with 12 faces and genus 11 have two such pairs, so such a pair is possible. About 3,600 walks with 13 planes and a half-turn stopped at one or more missing pair orbits. Left for 13: a threefold axis ([E-261227-03](../experiments/E-261227-03-threefold-axis-all-types/PLAN.md) looks at 12 faces first) or no symmetry, where every search is far more expensive.

2026-12-27 ([E-261227-03](../experiments/E-261227-03-threefold-axis-all-types/CONCLUSION.md)): no solid with 12 faces has a threefold axis on a nearly complete list (6.45 million types), as for 7, 9 and 10 faces. With 13 faces 1,523 walks ended at one missing orbit of pairs or more, without a valid control. A [count](../../../proofs/rotations.md#order-3-what-the-numbers-allow) says that 13 faces with this axis never have 10 or 13 holes (PROVED-1). So both symmetries that 13 faces could have look unlikely; a solid would probably have none, where searches are far more expensive.

2026-12-28: parked: both symmetries that 13 faces could have look empty, and there is no control without symmetry ([strategy review](../reviews/strategy-review-2026-12-28.md)).
