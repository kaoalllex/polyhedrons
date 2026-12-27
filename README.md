# Polyhedrons

Polyhedra in which every face shares an edge with every other face: a 3D viewer, and a search for new ones.

I do this just for fun. Some time ago I learned about the [Szilassi polyhedron](https://kaoalllex.github.io/polyhedrons/#szilassi), and unusual polyhedra have fascinated me ever since. I love mathematics, and this is how I play with it. If something significant comes out of it, I will simply be happy!

**[Open the 3D viewer](https://kaoalllex.github.io/polyhedrons/)**

[![The viewer with a solid found in this project: 11 faces, 8 holes, and every two faces share an edge. From this side one can look straight through six of the holes](images/viewer.png)](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8)

| Holes: a loop of light runs through every hole | Pieces: the solid comes apart, and equal faces lie in one stack | Flight: the solid is an asteroid, and a spaceship flies through its holes |
|---|---|---|
| [![The solid with 11 faces in the dark, with a glowing loop through each of its 8 holes](images/holes.png)](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) | [![The empty frame of the solid with 11 faces, and around it its faces in six stacks: five pairs and a single face](images/pieces.png)](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) | [![View from the spaceship: a face with craters, the way through the holes, stars, and a map of the solid](images/flight.jpg)](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) |

The top of a cube never touches its bottom. In the solids here every face touches all the others. With more than four flat faces this is possible only if the solid has holes, like a ring. Until 2020 only two such solids were known: the tetrahedron and the Szilassi polyhedron with 7 faces.

## Which numbers of faces are possible?

The solid must not pass through itself, three faces meet at every vertex, and every two faces share **at least one** edge.

| Faces | Is there one? | Holes | Who |
|---|---|---|---|
| 4 | yes | 0 | the tetrahedron |
| 5, 6 | no | | known before, [checked again](proofs/five-and-six-faces.md) in this project |
| 7 | yes | 1 | Szilassi, 1977 |
| 8 | yes | 3 | Mizhaev, 2020; Röst and Vígh, 2026 |
| 9 | **probably not** | | **this project**: a complete computer search [found none](proofs/nine-faces.md). It is not a proof yet, because nobody can check it without trusting the programs |
| 10 | **yes** | 6 | **this project**: [see it](https://kaoalllex.github.io/polyhedrons/#lab_s1_10_genus6) |
| 11 | **yes** | 8 | **this project**: [see it](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) |
| 12 | **yes** | 8 | **this project**: [see it](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus8) |
| 12 | yes | 11 | [fransys-code](https://github.com/fransys-code/math-computations), 2026 |
| 14, 16, 18, … | **yes, every even number** | 15, 21, 28, … | **this project**: [one formula for all of them](proofs/even-number-of-faces.md). See the solids with [14](https://kaoalllex.github.io/polyhedrons/#lab_s1_14_genus15) and [16 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21) |
| 13, 15, 17, … | open | | |

This project has also proved that there is no *symmetric* solid with nine faces. This and the other proofs are in the folder [`proofs`](proofs/README.md).

## How close to perfect is each solid?

This is a subjective rating: which facts count, and for how much, is a matter of taste. The rules are the same for every solid, and [this is the algorithm](images/scale.py) that measures the solids and counts the points. A perfect solid has 100 points. The columns on the right say what was taken off, the most important first:

* **no touch**: 30 points at once if some faces do not touch, because this is the main condition, and 1 point more for every percent of the pairs that do not touch.
* **edges**: 1 point for every percent of the edges that are extra, because two faces need only one common edge. This is also the distance from Euler's formula: when all faces touch, every hole too many means exactly 6 extra edges.
* **no symmetry**: 10 points when all faces have different shapes. In all the other solids here a symmetry exchanges the faces that are equal.
* **thin walls**: the thinnest wall or gap when the solid is 20 cm across. Below 1 mm: 5 points. Below 0.1 mm, thinner than a hair: 10 points. The same solid can be thin or thick: its planes can move a little while every face keeps its neighbours. So four solids by other authors are measured [in a thicker shape](images/shaped.json) than the one shown here, found by the program that also shaped the solids of this project.

The column **shapes** takes nothing off. It says how many different shapes the faces have: "6 of 11" means 6 shapes for 11 faces. The Pieces button of the viewer shows them as stacks.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/scale-dark.svg">
  <img alt="Subjective rating: 100 points minus what is not perfect. Tetrahedron, Császár and Szilassi 100, Röst and Vígh 78, Mizhaev 78, Fransys P1 and P2 69. From this project: 12 faces with 8 holes 80, 11 faces 68, 12 faces with 10 holes 68, 16 faces 61, 10 faces 60, 14 faces 52. Six partial solids 33 to 53, the best one with 12 faces and 6 holes" src="images/scale-light.svg">
</picture>

The same solids in the same order, to open in 3D. The Császár polyhedron is the mirror case: every two of its *vertices* share an edge.

| Open in 3D | Papers, pages and files |
|---|---|
| [4 faces, no holes](https://kaoalllex.github.io/polyhedrons/#tetrahedron), tetrahedron | [Wikipedia](https://en.wikipedia.org/wiki/Tetrahedron) · [MathWorld](https://mathworld.wolfram.com/Tetrahedron.html) |
| [7 vertices, 1 hole](https://kaoalllex.github.io/polyhedrons/#csaszar), Császár | [Ákos Császár: A polyhedron without diagonals, 1949 (PDF)](https://web.archive.org/web/20170918064243/http://www.diale.org/pdf/csaszar.pdf) · [Wikipedia](https://en.wikipedia.org/wiki/Cs%C3%A1sz%C3%A1r_polyhedron) · [MathWorld](https://mathworld.wolfram.com/CsaszarPolyhedron.html) |
| [7 faces, 1 hole](https://kaoalllex.github.io/polyhedrons/#szilassi), Szilassi | [Lajos Szilassi: Regular toroids, 1986 (PDF)](http://www-iri.upc.es/people/ros/StructuralTopology/ST13/st13-06-a3-ocr.pdf) · [Wikipedia](https://en.wikipedia.org/wiki/Szilassi_polyhedron) · [MathWorld](https://mathworld.wolfram.com/SzilassiPolyhedron.html) |
| [12 faces, 8 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus8), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s1_12_genus8_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s1-with-12-faces-genus-8-provenance-and-scope) · [How it was found](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/reviews/2026-12-26-judgement/README.md#the-new-solid) |
| [8 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#rost_vigh), Röst and Vígh | [Gergely Röst and Viktor Vígh, 2026 (arXiv)](https://arxiv.org/abs/2609.32998) · [Exact check](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/code/control_rost_vigh.py) · [The formula that begins with this solid](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261222-04-the-rule/README.md) |
| [8 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#mizhaev), Mizhaev | [Ruslan Mizhaev, April 2020 (OSF)](https://doi.org/10.31219/osf.io/hvtey) · [The same solid with whole numbers, 2026 (arXiv)](https://arxiv.org/abs/2609.17700) · [Face-neighbourly polyhedra with eight or nine faces (arXiv)](https://arxiv.org/abs/2611.28066) · [Another 3D view](https://ex.rs/a-genus-3-polyhedron-relaxed/) · [Planes](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/literature/mizhaev2026-planes.json) |
| [12 faces, 11 holes](https://kaoalllex.github.io/polyhedrons/#fransys_p1), Fransys P1 | [fransys-code on GitHub, November 2026 (CC BY 4.0)](https://github.com/fransys-code/math-computations/tree/main/face-neighborly-polyhedra) · [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/external_s1_g11/P1.json) · [3D view by the author](https://totocaedres.fransys.io/en) |
| [12 faces, 11 holes](https://kaoalllex.github.io/polyhedrons/#fransys_p2), Fransys P2 | [fransys-code on GitHub, November 2026 (CC BY 4.0)](https://github.com/fransys-code/math-computations/tree/main/face-neighborly-polyhedra) · [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/external_s1_g11/P2.json) · [3D view by the author](https://totocaedres.fransys.io/en) |
| [11 faces, 8 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s1_11_genus8_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s1-with-11-faces-genus-8-provenance-and-scope) · [How it was found](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing/README.md) |
| [12 faces, 10 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus10), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s1_12_genus10_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope) · [Proof for every even number](https://github.com/kaoalllex/polyhedrons/blob/main/proofs/even-number-of-faces.md) · [Formula](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261222-04-the-rule/README.md) |
| [16 faces, 21 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s1_16_genus21_rule_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s1-with-16-faces-genus-21-provenance-and-scope) · [Proof for every even number](https://github.com/kaoalllex/polyhedrons/blob/main/proofs/even-number-of-faces.md) · [Formula](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261222-04-the-rule/README.md) |
| [10 faces, 6 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_10_genus6), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s1_10_genus6_compact.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope) · [Proof for every even number](https://github.com/kaoalllex/polyhedrons/blob/main/proofs/even-number-of-faces.md) · [Formula](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261222-04-the-rule/README.md) |
| [14 faces, 15 holes](https://kaoalllex.github.io/polyhedrons/#lab_s1_14_genus15), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s1_14_genus15_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s1-with-14-faces-from-the-rule-provenance-and-scope) · [Proof for every even number](https://github.com/kaoalllex/polyhedrons/blob/main/proofs/even-number-of-faces.md) · [Formula](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261222-04-the-rule/README.md) |
| [12 faces, 6 holes](https://kaoalllex.github.io/polyhedrons/#lab_12_genus6_62pairs), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/near_12_genus6_62pairs.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#near-miss-with-12-faces-and-6-holes-provenance-and-scope) · [How it was found](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/reviews/2026-12-27-day/README.md#12-faces-with-7-holes) |
| [8 faces, 1 hole](https://kaoalllex.github.io/polyhedrons/#fransys_8_torus), Fransys | [fransys-code on GitHub, December 2026 (CC BY 4.0)](https://github.com/fransys-code/math-computations/tree/main/eight-face-polyhedra) · [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/external_octahedra/torus_eight_hexagons.json) · [3D view by the author](https://totocaedres.fransys.io/en) |
| [8 faces, 2 holes](https://kaoalllex.github.io/polyhedrons/#fransys_8_genus2), Fransys | [fransys-code on GitHub, December 2026 (CC BY 4.0)](https://github.com/fransys-code/math-computations/tree/main/eight-face-polyhedra) · [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/external_octahedra/octahedron_two_holes.json) · [3D view by the author](https://totocaedres.fransys.io/en) |
| [10 faces, 2 holes](https://kaoalllex.github.io/polyhedrons/#lab_s6_10_genus2), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/s6_10_2_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md#s6-102-provenance-and-scope) |
| [12 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#lab_solid_genus3), this project, dead end | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261030-02-solid-first-exact-inner-n12/results/genus3_12faces_48pairs_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md) · [How it was found](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261030-02-solid-first-exact-inner-n12/README.md) |
| [12 faces, 3 holes](https://kaoalllex.github.io/polyhedrons/#lab_type0_genus3), this project | [Planes and map](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261030-03-genus-ladder-type0-genus3/results/type0_genus3_extendable_polished.json) · [How it was checked](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/witnesses/README.md) · [How it was found](https://github.com/kaoalllex/polyhedrons/blob/main/research/12-faced-polyhedron/experiments/E-261030-03-genus-ladder-type0-genus3/README.md) |

## The strict question: 12 faces

This project began with a harder question: 12 faces, and every two share **exactly one** edge. The tetrahedron does this with 4 faces and the Szilassi polyhedron with 7. The next one would have 12 faces and 6 holes. I have not found it, and it may not exist:

* It would have no symmetry. The computer proofs of this project confirm this result of [Moki and Julio](https://github.com/Hashirama1337s/szilassi-12) (2026).
* A preprint of December 2026, [arXiv:2612.22739](https://arxiv.org/abs/2612.22739), claims a computer proof that there is none. I have not checked it.

In the best partial solid of this project, with 12 faces and 6 holes, 62 of the 66 pairs of faces touch ([see it](https://kaoalllex.github.io/polyhedrons/#lab_12_genus6_62pairs)).

## How sure is this?

* **The solids** are exact: planes with whole numbers, checked without rounding by three programs that share no code ([planes and checks](research/12-faced-polyhedron/witnesses/README.md)).
* **The proofs and the search for nine faces** were written by an AI system and read by a second one. No mathematician has reviewed them yet. If you find a mistake, please [open an issue](https://github.com/kaoalllex/polyhedrons/issues).
* **"This project"** as the finder means that I found nothing earlier in the literature (December 2026).

## More

* [Research map](https://kaoalllex.github.io/polyhedrons/research/12-faced-polyhedron/map/): every idea, hypothesis and experiment, and what came out of it. The [notes](research/12-faced-polyhedron/README.md) behind it and a [glossary](research/12-faced-polyhedron/GLOSSARY.md).
* [`rule.py`](research/12-faced-polyhedron/experiments/E-261222-04-the-rule/rule.py) writes a solid for any even number of faces, [`verify_s1_cells.py`](research/12-faced-polyhedron/witnesses/verify_s1_cells.py) checks one.
