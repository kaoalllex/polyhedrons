---
id: I-261227-08
title: Balance of forces - when a sign table gets no planes, ask which planes press on each other
date: 2026-12-27
status: open
origin: [I-261227-06, I-261227-04, I-261101-19]
---

**One line**: planes that cannot be placed are held by a few signs that push against each other; read these forces from the linear programme and change the sign under the greatest one.

**Why**: the walk through sign tables gives several tables with 15 planes and all 105 pairs, two faces torn; only one of them has got [real planes](../reviews/2026-12-27-day/README.md#sign-tables-with-all-105-pairs). The other tables had short tries only. [`signs-to-planes.py`](../reviews/2026-12-27-day/blind/signs-to-planes.py) moves one plane after the other by a linear programme and forgets why it stopped.

**How**: at a stop the dual solution of the programme is a set of forces in balance, one for every sign in the way. Add them up over the planes and seeds. Then flip the sign under the greatest force, if the table stays an oriented matroid and the solid keeps its pairs, and go on.

**Earlier relatives**, both parked and never run: [Farkas-certificate descent](I-261101-19-farkas-certificate-descent.md), the same forces used to turn the normals, and [rigidity and stress](I-261031-05-rigidity-config-space.md). New here: the forces choose a sign to give up, not a direction to move.

**Cheapest test**: tables with 11 faces from the walk for which the programme finds no planes. Change signs by force and, as a control, at random, with the same number of tries; count the tables that get planes and still carry their solid.
**What would kill it**: the forces spread over many signs or change with every seed, or the random control does as well.
