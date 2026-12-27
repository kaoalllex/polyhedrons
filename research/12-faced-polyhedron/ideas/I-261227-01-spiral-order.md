---
id: I-261227-01
title: Spiral order - the known solids with a half-turn are wound around their axis
date: 2026-12-27
status: tried
origin: [E-261226-05, E-261227-01]
---

**One line**: walk along the axis of the half-turn and note in which order the swapped pairs of planes meet it. Then look down the axis and note the directions of their common lines. In the known solids the two orders nearly agree, as in a spiral staircase; for random planes they do not.

**Seen** ([`spiral.py`](../reviews/2026-12-27-night/spiral.py), NUMERICAL). Both orders are circular, so they are compared up to turns and mirror images. *Disorder* is the sum of all displacements, 0 is a perfect spiral, 2 one exchange of neighbours.

| Faces | Solids | Disorder | Random orders with at most 2 |
|---|---|---|---|
| 8 | 4 types | 0, 0, 0, 2 | all |
| 11 | 30 on the 12 known types | always 2, always the same exchange | 50 % |
| 12 | 64 from random planes | at most 2 for 34, 4 for 28, 6 for 2 | 12 % |
| 12, three half-turns | 759 types, three axes each | 2 for 54 %, 4 for 6 %, 6 for 40 % | 12 % |

**Why it may matter**: with 15 faces only 2 % of the orders of seven pairs have disorder 2 or less. If the solids keep to the spiral, most of the search is spent in the wrong place. The best near-solids with 15 faces (101 of 105 pairs, E-261227-02) have disorder 4 and 6, no better than chance: they may be on a wrong track.

**Tested the same night** (NUMERICAL, about 15 core-minutes): as a rule for the search it brings nothing, because a walk led by the missing pairs finds the order by itself.

* Near-solids have it too: all 241 with 10 faces and one missing pair have disorder at most 2 (57 % have 0, chance 8 %); with 12 planes all three states with one missing orbit have 0 (chance 2 %), of 28 with two missing orbits 13.
* Walks with 12 planes kept at disorder 0: 1 solid and 4 at one missing orbit in 185 walks, 108 s; without the rule 1 and 3 in 130 walks, 140 s.
* With 15 planes kept at 2 or less the walks still stop at 8 and 9 missing orbits.

**What is left**: the order is a sign of a good state. The best near-solids with 15 faces lack it, a hint that they are a dead end. A reason for the order would be welcome; planes on one ruled quadric have disorder 0, but the solids with 11 faces have 2.
