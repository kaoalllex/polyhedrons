---
id: I-261227-07
title: Electric current - measure how far two planes are from touching, not only whether they touch
date: 2026-12-27
status: open
origin: [I-261227-06, I-261226-02]
---

**One line**: connect a battery to two faces that share no edge; the resistance between them says how far a common edge is, and gives the walk a slope where the count of missing pairs is flat.

**Why**: most walks of [warmer or colder](I-261226-02-missing-pairs-as-temperature.md) stop at two missing orbits, and a finer temperature is still wanted there. Two solids with the same count can be one step or many steps from the next pair.

**How**: the other planes cut the plane of a face into cells. Cells of the face conduct freely, every other cell has a resistance. For a missing pair the current runs from the face to the common line of the two planes, in both planes. The shortest way is the number of cells that would have to become face; the resistance also counts how many ways there are. One small linear system for every missing pair.

**Cheapest test, before any walk**: stored states with 11 faces and one or two missing orbits, some of which a short search turns into full solids and some not. Does the resistance tell them apart when the count does not?
**Then**: the walk of [E-261226-02](../experiments/E-261226-02-missing-pairs-as-temperature/CONCLUSION.md) with the resistance as a tie-break, against its 17 solids with 11 faces in 300 core-minutes.
**What would kill it**: no difference in the first test, or no more solids for the same core-minutes in the second.

**Weak point**: a short way may still cost other pairs, as the [bridge on the torn face](I-261227-06-water-on-a-torn-face.md) does: 6 cells, four pairs lost.
