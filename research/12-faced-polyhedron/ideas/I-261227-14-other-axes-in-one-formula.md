---
id: I-261227-14
title: The one formula for other axes - 13 and 15 faces with an axis of order 3 to 7
date: 2026-12-27
status: open
origin: [I-261227-03, E-261227-03]
---

**One line**: with an axis of order k the formula for all face maps is k times smaller, so for 13 and 15 faces every axis but the half-turn may be decided for good, any number of holes.

**Which axes are possible.** An odd number of faces needs one kept face or a number of faces that the order divides. A plane is kept only if it is perpendicular to the axis, and two such planes are parallel. So 13 faces: order 2, 3, 4, 6, 12 (one kept face) and 13; 15 faces: order 2, 7, 14 (one kept face), 3, 5 and 15; and the groups with extra half-turns D13, D3, D5 and D15.

**First answers** (UNSAT-SOLVER, no symmetry assumed beyond the group):

| Faces | Group | Answer |
|---|---|---|
| 7 | C3 | none |
| 9 | C4, D3 | none, 1 s |
| 13 | C12 | none, at once |
| 11 | C5 | open after 60 s |
| 13 | C3, C4, C6 | open after 60 s |
| 15 | C5, C7, D3, D5 | open after 60 s |

**What makes it slow** is not size but faces in several pieces: 15 faces with D5 has an answer after 1 s, 13 with C4 after 16 s, and all of them have torn faces. Every torn ring has to be refused. A program that refuses it under all names at once and keeps what the solver has learned (CaDiCaL, 100 refusals a minute for D5) is a start, not enough.

**Next**: the rule "a face is one ring" inside the formula for the small groups, then a run of a few hours that decides them one after the other. Controls: the solid of Szilassi with C2, 9 faces with C4.
