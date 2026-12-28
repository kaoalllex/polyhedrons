---
id: I-261228-01
title: The pattern on the axis - a short code of a solid with a half-turn that makes the search much faster
date: 2026-12-28
status: open
origin: [E-261227-04, I-261227-12]
---

**One line**: the edges that the axis of the half-turn crosses, and where they end, are a code of a few signs; when the right code is given, solids with 11 and 12 faces appear within seconds and new solids with 16 faces within minutes; for 15 faces no right code has been found.

**The code** (`RING`, `TYPES` in [`grow.cpp`](../reviews/2026-12-27-day/grow.cpp)). In every solid with 7, 8, 11 and 16 faces looked at, and in 56 of 64 types with 12, the axis crosses one edge of every pair of faces that the half-turn exchanges. Number the pairs along the axis, from the kept face X on with an odd number of faces, else from infinity. For each pair write the number of the pair whose planes end its edge, and whether the edge is convex (c) or reflex (r). An even code can be read in both directions.

| Faces | Codes that carry solids (NUMERICAL) |
|---|---|
| 7 | 231 ccr |
| 8 | 2413 crrc, 3142 crrc, 2143 rrrr |
| 11 | 23151 crcrr |
| 12 | 16 classes in 37 known face maps; the common ones 262113 crcrrc (8 holes), 261515 crrcrc, 241515 crrcrc, 232615 cccrrc (10 holes) |
| 16 | the known family has 16 codes along its three axes, each the same from both ends, for example 53236764 cccrrccc, 53436564 ccrrrrcc, 41236785 rrcrrcrr; new, not the same from both ends: 53236564 cccrrrcc (half of the first and half of the second), 23454817 ccrccrrc, 23454517 ccrccrrc, 23254517 cccccrrc, 23456517 ccrcrrrc, 23456817 ccrcrrrc |

**What it does** (solids per minute of one core): 11 faces from 7: 0.2 without rules, 2 when the axis has to cross every pair, 187 with the code. 12 faces from 8: 0.1 against about 50. 16 faces from 12: one valley in 64 minutes against one solid in three to five minutes.

**Wall or solid?** Most codes lead to a wall: hundreds of families of planes stop at the same number of missing pairs, and always the same pairs are missing. With a code that carries solids the lowest families lack different pairs. That is visible after a dozen families.

**What failed**: changing single signs of a good code, also only at the pairs that are short of a neighbour. 60 % of 922 such codes have no start at all, 0.3 % come to three missing orbits, against 8 % of the codes met in free growth. Good codes come from free growth, not from surgery on codes.

**What sits inside.** Every solid with 16 faces looked at (15, a complete search on all choices of six pairs) holds 6 to 12 solids with 12 faces, all with one of three codes: 214543 rrrccr, 314542 crrccc, 232615 cccrrc, in the known family one for each of its three axes. The other codes with 12 faces lead to no 16 that is known.

**15 faces.** X can have 1, 3, 5 or 7 of the seven pairs on the side where the solid is; until the night of 2026-12-28 only 3 was searched. About 5,900 codes were tried on their own: walls only. The best is 3546435 rrcrccr with 5 pairs: one missing orbit in 260 families, always X and the sixth pair, and only [ten different solids](../experiments/E-261227-04-fifteen-from-eleven/results/near/15-faces-103-of-105.json) among them. The near miss of 2026-12-27 has the code 2461354 crccrcr with 3 pairs; there X lacks the second pair.

**Open questions**

1. Which codes are possible at all? A rule that forbids X and the sixth pair in 3546435 would be a first step to a proof that 15 faces with a half-turn do not exist, or show the way around.
2. The three codes with 12 faces that go on to 16: do they go on to 20, 24, ... like the even rule? Is there a chain 7, 11, 15, ... of the same kind?
3. The code for solids with other symmetries, for example three corners on a threefold axis.

**2026-12-28, [strategy review](../reviews/strategy-review-2026-12-28-checks/README.md)** (NUMERICAL unless marked):

* **The type follows from the end**: convex exactly if the line enters the inner side of the end plane, except at the two outermost pairs ([H-261228-01](../hypotheses/H-261228-01-no-corner-with-three-concave-edges.md)). 2.7 of 143 million codes with 15 faces obey this.
* **Codes are switches.** The second kind with 16 faces has eight: pair 3 ends at 4 or 2, pair 5 at 4 or 6, pair 6 at 8 or 5, the rest is fixed. The three not in the table above, 23254817 cccccrrc, 23256517 ccccrrrc and 23256817 ccccrrrc, were foretold and carry solids (EXACT). Together with 53236564 these are nine codes and 284 face maps.
* **Question 1**: with 15 faces 112 codes put together from such ends and halves give nothing. In both dead ends X touches the second pair above it or the second pair below it, never both; with 11 faces it touches both.
* **Question 2** is open: does the second kind go on to 20 or 24 faces? No sign of odd numbers in it.
