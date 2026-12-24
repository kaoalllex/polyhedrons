# Polyhedrons

Polyhedra in which every face shares an edge with every other face: a 3D viewer, and a search for new ones.

I do this just for fun. Some time ago I learned about the [Szilassi polyhedron](https://kaoalllex.github.io/polyhedrons/#szilassi), and unusual polyhedra have fascinated me ever since. I love mathematics, and this is how I play with it. If something significant comes out of it, I will simply be happy!

**[Open the 3D viewer](https://kaoalllex.github.io/polyhedrons/)**

[![The viewer with a solid found in this project: 16 faces, 21 holes, and all 120 pairs of faces share an edge](images/viewer.png)](https://kaoalllex.github.io/polyhedrons/)

| Holes: a loop of light runs through every hole | Flight: the solid is an asteroid, and a spaceship flies through its holes |
|---|---|
| [![The solid with 11 faces in the dark, with a glowing loop through each of its 8 holes](images/holes.png)](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) | [![View from the spaceship: a face with craters, the way through the holes, stars, and a map of the solid](images/flight.jpg)](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) |

The top of a cube never touches its bottom. In the solids here every face touches all the others. With more than four flat faces this is possible only if the solid has holes, like a ring. Until 2026 only two such solids were known: the tetrahedron and the Szilassi polyhedron with 7 faces.

## Which numbers of faces are possible?

The solid must not pass through itself, three faces meet at every vertex, and every two faces share **at least one** edge.

| Faces | Is there one? | Holes | Who |
|---|---|---|---|
| 4 | yes | 0 | the tetrahedron |
| 5, 6 | no | | known before, [checked again](proofs/five-and-six-faces.md) in this project |
| 7 | yes | 1 | Szilassi, 1977 |
| 8 | yes | 3 | Mizhaev, 2026; Röst and Vígh, 2026 |
| 9 | **probably not** | | **this project**: a complete computer search [found none](proofs/nine-faces.md). It is not a proof yet, because nobody can check it without trusting the programs |
| 10 | **yes** | 6 | **this project**: [see it](https://kaoalllex.github.io/polyhedrons/#lab_s1_10_genus6) |
| 11 | **yes** | 8 | **this project**: [see it](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) |
| 12 | yes | 11, now **10** | [fransys-code](https://github.com/fransys-code/math-computations), 2026; **this project** with 10 holes: [see it](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus10) |
| 14, 16, 18, … | **yes, every even number** | 15, 21, 28, … | **this project**: [one formula for all of them](proofs/even-number-of-faces.md). See the solids with [14](https://kaoalllex.github.io/polyhedrons/#lab_s1_14_genus15) and [16 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21) |
| 13, 15, 17, … | open | | |

This project has also proved that there is no *symmetric* solid with nine faces. This and the other proofs are in the folder [`proofs`](proofs/README.md).

## How significant is each solid?

This is a subjective rating: the rules and their weights are a matter of taste. They are the same for every solid, and [this is the algorithm](images/scale.py) that counts the points.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/scale-dark.svg">
  <img alt="Subjective rating from 0 to 100. Tetrahedron, Császár and Szilassi 100, Mizhaev 85, Fransys P1 70, Röst and Vígh 70, Fransys P2 45. From this project: 16 faces 80, 11 faces 70, 10 and 14 faces 60, 12 faces 45. Five partial solids 15 to 25" src="images/scale-light.svg">
</picture>

<details>
<summary>The rules and the points</summary>

* **Rule.** 30: every two faces share exactly one edge. 20: at least one. 10: some pairs do not touch.
* **First.** 30: the first known solid with its number of faces. 15: another one with a known number.
* **After.** 20: a series or a whole field grew out of it. 10: it answered or advanced a wider question.
* **Size.** 10: it cannot have fewer holes, or fewer faces for its holes. 5: perhaps it can.
* **Checks.** 10: known and checked for decades. 5: new in 2026, checked by computer without rounding.

The Császár polyhedron is the mirror case: every two of its *vertices* are joined by an edge.

| Solid | By | Rule | First | After | Size | Checks | **Total** |
|---|---|---|---|---|---|---|---|
| [4 faces, no holes](https://kaoalllex.github.io/polyhedrons/#tetrahedron) | tetrahedron | 30 | 30 | 20 | 10 | 10 | **100** |
| [7 vertices, 1 hole](https://kaoalllex.github.io/polyhedrons/#csaszar) | Császár, 1949 | 30 | 30 | 20 | 10 | 10 | **100** |
| [7 faces, 1 hole](https://kaoalllex.github.io/polyhedrons/#szilassi) | Szilassi, 1977 | 30 | 30 | 20 | 10 | 10 | **100** |
| [8 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#mizhaev) | Mizhaev, 2026 | 20 | 30 | 20 | 10 | 5 | **85** |
| [16 faces, 21 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21) | this project | 20 | 30 | 20 | 5 | 5 | **80** |
| [12 faces, 11 holes](https://kaoalllex.github.io/polyhedrons/#fransys_p1) | Fransys P1, 2026 | 20 | 30 | 10 | 5 | 5 | **70** |
| [11 faces, 8 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) | this project | 20 | 30 | 10 | 5 | 5 | **70** |
| [8 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#rost_vigh) | Röst and Vígh, 2026 | 20 | 15 | 20 | 10 | 5 | **70** |
| [10 faces, 6 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_10_genus6) | this project | 20 | 30 | 0 | 5 | 5 | **60** |
| [14 faces, 15 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_14_genus15) | this project | 20 | 30 | 0 | 5 | 5 | **60** |
| [12 faces, 11 holes](https://kaoalllex.github.io/polyhedrons/#fransys_p2) | Fransys P2, 2026 | 20 | 15 | 0 | 5 | 5 | **45** |
| [12 faces, 10 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus10) | this project | 20 | 15 | 0 | 5 | 5 | **45** |
| [12 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#lab_type0_genus3) | this project | 10 | 0 | 10 | 0 | 5 | **25** |
| [10 faces, 2 holes](https://kaoalllex.github.io/polyhedrons/#lab_s6_10_genus2) | this project | 10 | 0 | 0 | 10 | 5 | **25** |
| [12 faces, 3 holes, dead end](https://kaoalllex.github.io/polyhedrons/#lab_solid_genus3) | this project | 10 | 0 | 0 | 0 | 5 | **15** |
| [8 faces, 2 holes](https://kaoalllex.github.io/polyhedrons/#fransys_8_genus2) | Fransys, 2026 | 10 | 0 | 0 | 0 | 5 | **15** |
| [8 faces, 1 hole](https://kaoalllex.github.io/polyhedrons/#fransys_8_torus) | Fransys, 2026 | 10 | 0 | 0 | 0 | 5 | **15** |
</details>

## The strict question: 12 faces

This project began with a harder question: 12 faces, and every two share **exactly one** edge. The tetrahedron does this with 4 faces and the Szilassi polyhedron with 7. The next one would have 12 faces and 6 holes. I have not found it, and it may not exist:

* It would have no symmetry. The computer proofs of this project confirm this result of [Moki and Julio](https://github.com/Hashirama1337s/szilassi-12) (2026).
* A preprint of December 2026, [arXiv:2612.22739](https://arxiv.org/abs/2612.22739), claims a computer proof that there is none. I have not checked it.

In the best partial solid of this project 48 of the 66 pairs of faces touch ([see it](https://kaoalllex.github.io/polyhedrons/#lab_type0_genus3)).

## How sure is this?

* **The solids** are exact: planes with whole numbers, checked without rounding by three programs that share no code ([planes and checks](research/12-faced-polyhedron/witnesses/README.md)).
* **The proofs and the search for nine faces** were written by an AI system and read by a second one. No mathematician has reviewed them yet. If you find a mistake, please [open an issue](https://github.com/kaoalllex/polyhedrons/issues).
* **First** and **new** mean that I found nothing earlier in the literature (December 2026).

## More

* [Research map](https://kaoalllex.github.io/polyhedrons/research/12-faced-polyhedron/map/): every idea, hypothesis and experiment, and what came out of it. The [notes](research/12-faced-polyhedron/README.md) behind it and a [glossary](research/12-faced-polyhedron/GLOSSARY.md).
* [`rule.py`](research/12-faced-polyhedron/experiments/E-261222-04-the-rule/rule.py) writes a solid for any even number of faces, [`verify_s1_cells.py`](research/12-faced-polyhedron/witnesses/verify_s1_cells.py) checks one.
* Other authors: [Mizhaev](https://arxiv.org/abs/2609.17700), [Röst and Vígh](https://arxiv.org/abs/2609.32998), [fransys-code](https://totocaedres.fransys.io/en), [Szilassi](https://en.wikipedia.org/wiki/Szilassi_polyhedron), [Császár](https://en.wikipedia.org/wiki/Cs%C3%A1sz%C3%A1r_polyhedron), and [another 3D view](https://ex.rs/a-genus-3-polyhedron-relaxed/) of Mizhaev's solid.
