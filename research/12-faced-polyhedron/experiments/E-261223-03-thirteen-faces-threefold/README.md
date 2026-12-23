---
id: E-261223-03
title: 13 pairwise adjacent faces with a rotation by 120 degrees, joint annealing
date: 2026-12-23
status: done
origin: [H-261223-02, E-261222-02]
tests: [H-261223-02]
produces: [I-261223-07]
preregistered: true
concluded: 2026-12-23
verdict: LOW-YIELD@7 core-h, no solid with 13 faces; the control of the combined search missed its threshold, no night
---

> Scores T D F G R: 2 2 2 1 2, J 2, explore | budget: 40 min on 8 cores in a session (pilot), then one owner night of 8 h on 8 cores.

## Goal

Find a closed polyhedron with 13 pairwise adjacent faces (SPEC S1, any genus), or measure how rare it must be for this search. 13 is the smallest odd number above 11, no solid is known there, and little was tried: 23 core-minutes of annealing in this class and two short formula runs.
Pre-registered in [PLAN](PLAN.md). Runner and engine are those of [E-261222-02](../E-261222-02-fifteen-faces-by-merging/README.md).

## Pilot (2026-12-23, 08:00 to 08:41, at most ten cores)

* **Annealing, 3.9 core-hours**: no solid with 13 faces. The control with 11 faces gave 4 solids (three known face maps). Energies of all runs: `energies.py`.

| Faces | Rotation | Runs | At 1.0 | At 1.6 | Solids |
|---|---|---|---|---|---|
| 13 | 120 degrees | 18,272 | 60 | 5,645 | 0 |
| 13 | half-turn | 3,100 | 61 | 173 | 0 |
| 12 | 120 degrees | 4,292 | 0 | 1,864 | 0 |
| 11, control | half-turn, merged starts | 11,643 | 2,153 | 3,860 | 4 |

* **Two exact near-misses with 13 faces** ([planes and cells](results/near-misses-13.txt)): closed, embedded, genus 11, 66 vertices, 99 edges, 75 of 78 pairs adjacent; one orbit of three pairs is missing. Near-misses are no evidence for a solid.
* **Formulas around near-misses** ([I-261223-07](../../ideas/I-261223-07-formulas-around-near-misses.md), `near.sh`, `near_sat.py`, `real_sym.py`, [log](results/stage2.log)): with 11 faces 1 of 16 near-misses gives 72 solids that pass both exact checks. With 13 faces none was found around the 151 saved states (K = 60: 141 complete without a solution, 10 open after 60 s; UNSAT-SOLVER, single cases); around the two clean near-misses also with K = 80 (2 of 2 complete); none around 5 states with a half-turn (4 complete).
* **Is a rotation by 120 degrees possible at all?** No solid with more than four faces and this symmetry is known. With every face in one piece the least number of missing orbits of pairs seen so far is 1, 2, 3, 2, 4 and 1 for 6, 7, 9, 10, 12 and 13 planes (one or two core-minutes each, 13 from the pilot). No general obstruction was found.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-03 start 8      # then status, stop

## Stage 3, annealing and formulas in turn (2026-12-23)

[alternate.py](alternate.py) runs both steps in one loop; [night3.json](night3.json) was a control and pilot run of 25 min on 8 cores ([amendment 4](PLAN.md#amendments)). Formulas gave a solid with 8 faces in 24 of 32 turns, annealing in 6, but per core-minute this is a factor of 1.9 and 3 was asked.
So the control did not pass and there is no night ([CONCLUSION](CONCLUSION.md)).
Sizing before the plan ([log](results/stage3-sizing.log), exploratory): with 8 faces and no symmetry the formulas gave a solid in 5 of 12 turns, annealing in 1 of 12. Review of the design: [Codex](reviewer/report.md).
