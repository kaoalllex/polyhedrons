---
id: I-261223-13
title: The seed of eight planes - every known larger solid contains the arrangement of an eight-face solid
date: 2026-12-23
status: tried
origin: [I-261223-12]
---

Forget which cells are solid and look only at how the planes lie: the type of their arrangement in projective space. Eight planes have 2,628 types. Then ask which types occur among the planes of the known solids.

**Counted, exact arithmetic, exploratory:**

| Solids | Looked at | Eight of their planes lie as in one of our two solids with eight faces |
|---|---|---|
| 10 faces | 32 | in 6 ways, every solid |
| 11 faces | 130, with 73 different arrangements | in exactly 1 way, 129 solids; in 2 ways, 1 solid |
| 12 faces, families P1 and P2 | 16, one arrangement | in 4 ways, every solid |
| 12 faces, genus 10 | 1 | in 36 ways |
| 16 faces, genus 21 | 1 | in about 1,300 of 12,870 ways |
| 60 random sets of 11 planes | 9,900 choices of eight | in a handful |

* The solids live in a small dictionary: the sets of eight planes of the solids with 10, 12 and 16 faces of the even series have only 13, 17 and 24 types, 9,900 random sets of eight have 2,166.
* The 32 solids with ten faces have 32 face maps but only **two** arrangements: the planes are the same, only other cells are filled.
* The Szilassi arrangement of seven planes is in all solids with 10 and more faces that were looked at (4 times in each solid with ten), and not in those with eight.
* **Eleven faces are the seed and three planes.** Seen from the corner with two equal edges the roofs are a to h with the signs +-+--++- and the third edge meets them as g d c h f e b a. In all ten solids that were read off this way the seed is b, c, d, f, h and the three walls; its signs alternate, -+-+-, along all three edges. The planes a, e and g are added.
  The seed is a place for planes, not a smaller solid inside: with the same planes other cells are filled.

**The idea.** A solid with nine faces should be the seed and one more plane. That is the smallest possible step, and it is a small class: eight planes are known, one plane and the plane at infinity are free. For 13 faces: the seed and five planes, or an 11-face arrangement and two.

**Cheapest test.** First the complete list of types with a solid with eight faces ([E-261223-08](../experiments/E-261223-08-all-solids-with-eight-faces/README.md)). Then one formula for each type with 70 of the 210 signs given. Controls: eight faces from seven given planes, ten faces from nine given planes.
**What would kill it**: a price of more than a night, or a complete search without a solid.

**Outcome, 2026-12-24** ([E-261223-10](../experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md)): all 16,621 arrangements that contain a seed and one more plane were searched, then all others: no solid with nine faces (UNSAT-SOLVER). The step from the seed to nine fails; the observation about the larger solids stays.
