# Polyhedrons

**Live page: https://kaoalllex.github.io/polyhedrons/**

Polyhedra in which every face shares an edge with every other face: an interactive 3D viewer, and our research into which of them exist.

## What we have found

### For which numbers of faces?

The question: a polyhedron with flat faces that does not pass through itself, three faces at every vertex, and every two faces share **at least one** edge.

| Faces | Is there one? | Holes | Source |
|---|---|---|---|
| 4 | yes | 0 | the tetrahedron |
| 5, 6 | no | | known before; [our own check](proofs/five-and-six-faces.md) |
| 7 | yes | 1 | Szilassi (1977) |
| 8 | yes | 3 | Mizhaev (2026), Röst and Vígh (2026) |
| 9 | **none found** in a complete computer search | | this project: [two programs](research/12-faced-polyhedron/experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md) went through all 9,276,595 arrangements of nine planes. There is no proof yet that others can check. Proved so far: if there is one, [it has no symmetry](proofs/nine-faces-have-no-symmetry.md) |
| 10 | **yes** | 6 | **this project**: [model](https://kaoalllex.github.io/polyhedrons/#lab_s1_10_genus6) |
| 11 | **yes** | 8 | **this project**: [model](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8) |
| 12 | yes | 11, now **10** | [fransys-code](https://github.com/fransys-code/math-computations) (2026) with 11 holes; **this project** with 10: [model](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus10) |
| 14, 16, 18, … | **yes, every even number** | (n − 2)(n − 4)/8 | **this project**: [proof](proofs/even-number-of-faces.md), models with [14](https://kaoalllex.github.io/polyhedrons/#lab_s1_14_genus15) and [16 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21), [planes of one with 24 faces](research/12-faced-polyhedron/witnesses/s1_24_genus55.json) |
| 13, 15, 17, … | **open** | | not found yet; in [our closest attempt with 13 faces](research/12-faced-polyhedron/experiments/E-261223-03-thirteen-faces-threefold/results/near-misses-13.txt), 3 of the 78 pairs of faces share no edge |

The proofs were written by an AI system and no mathematician has reviewed them yet. The solids with 10, 11, 12, 14 and 16 faces do not depend on them, and the formula for even numbers is also checked directly up to 24 faces.

### Theorems

All texts, with their status and the commands to check them, are in the folder [`proofs/`](proofs/README.md).

- **One formula gives such a polyhedron for every even number of faces from 8 on**, n faces with (n − 2)(n − 4)/8 holes ([proof](proofs/even-number-of-faces.md)).
- **A polyhedron with nine faces has no symmetry**, and no polyhedron of this kind with five or more faces has a mirror symmetry ([proof](proofs/nine-faces-have-no-symmetry.md)).
- Five and six faces are impossible ([proof](proofs/five-and-six-faces.md)).
- With 9, 10, 13, 14, 17, 18, … faces some two faces must share an even number of edges, so at least two ([proof](proofs/parity.md)).

### The strict 12-face problem

This project began with a harder question: 12 faces, and every two share **exactly one** edge. It is [the next step](#series-1-every-face-touches-every-other-face) after the tetrahedron and the Szilassi polyhedron. We have not solved it.

- Such a polyhedron would have no symmetry. Our computer proofs confirm the result of [Moki and Julio](https://github.com/Hashirama1337s/szilassi-12) (2026). Even if the surface may pass through itself (a polyhedral immersion), it has no rotational symmetry
  ([certificates](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-11-01), the [written part](research/12-faced-polyhedron/proof-no-symmetric-immersion/README.md) is not finished).
- Our best partial solids have 12 faces, 3 holes and 48 of the 66 pairs. [One of them](https://kaoalllex.github.io/polyhedrons/#lab_type0_genus3) can be completed on paper: three more holes would give a solution, but nobody knows how to build them with flat faces.
- All 1,005 near-misses in the collection of HackerPoet fail an exact topological test that every solution passes ([ledger](research/12-faced-polyhedron/STATUS.md#1-foundations-rely-on-these), FD11).
- A preprint of December 2026, [arXiv:2612.22739](https://arxiv.org/abs/2612.22739), claims a computer proof that there is no such polyhedron. We have not checked it.

### Smaller results and tools

- An independent check of [Mizhaev's classification](https://arxiv.org/abs/2611.28066) for 8 and 9 faces: our programs find the same numbers of candidate maps (2 with 8 faces and 2 holes, 42,122 with 8 and 3, 203 with 9 and 3)
  and also no polyhedron with 8 faces and 2 holes or with 9 faces and 3 holes ([ledger](research/12-faced-polyhedron/STATUS.md)).
- [A solid with 10 faces and 2 holes](https://kaoalllex.github.io/polyhedrons/#lab_s6_10_genus2) in which no two faces share more than one edge. With two holes, ten is the smallest number of faces for this.
- [`rule.py`](research/12-faced-polyhedron/experiments/E-261222-04-the-rule/rule.py) writes a solid for any even number of faces. Two exact checkers ([one](research/12-faced-polyhedron/verification/verify_candidate.py), [two](research/12-faced-polyhedron/witnesses/verify_s1_cells.py)), the 59 maps of the strict problem ([data](research/12-faced-polyhedron/data/README.md)) and the
  [search programs](research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing/README.md) are free to use.

### How sure is this?

- **The solids** are exact: whole-number planes, checked without rounding by three programs that share no code. Planes, face lists and checks are in the [witness list](research/12-faced-polyhedron/witnesses/README.md).
- **The proofs** were written by an AI system. A second AI system has read them. No mathematician has reviewed them yet; corrections are welcome as [issues](https://github.com/kaoalllex/polyhedrons/issues).
- **New** means that our searches of the literature (December 2026) found nothing earlier. That is no proof of novelty.

## Models in the viewer

- **Our own results**, every two faces share an edge: [10 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_10_genus6), [11 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8), [12 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_12_genus10),
  [14 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_14_genus15) and [16 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21)
- Tetrahedron
- Császár polyhedron (1949): the dual case, where every vertex is joined to every other vertex
- Szilassi polyhedron (1977): 7 faces, genus 1
- Mizhaev equivelar octahedron (2026): 8 faces, genus 3
- Röst–Vígh polyhedron (2026): a second 8-face, genus-3 example, with rational coordinates
- [P1](https://kaoalllex.github.io/polyhedrons/#fransys_p1) and [P2](https://kaoalllex.github.io/polyhedrons/#fransys_p2) by
  [fransys-code](https://github.com/fransys-code/math-computations) (2026): 12 faces, genus 11
- Two solids with 8 faces from the same author's collection, in which almost every two faces touch:
  [26 of the 28 pairs](https://kaoalllex.github.io/polyhedrons/#fransys_8_genus2), genus 2, and a
  [ring of eight hexagons](https://kaoalllex.github.io/polyhedrons/#fransys_8_torus), 24 of the 28 pairs, genus 1

In the *Holes* view you can fly through the holes: the solid becomes an asteroid 1000 km across, and a spaceship makes a round trip through all chosen holes, with an autopilot or by hand. A map shows where the ship is, and a click on a face lights it here and there.

The page opens on the solid with 16 faces. Link to a specific model with a hash, e.g. `#szilassi`, `#csaszar`,
`#tetrahedron`, `#rost_vigh`.

The list on the page starts with our own results. The group *Our partial results* holds exactly verified partial objects (for example 12 faces, genus 3, 48 of the
66 face pairs adjacent), **not solutions**. None of our models solves the strict 12-face problem. Each one links to its
source file.

## Why these polyhedra are special

In a typical polyhedron a face touches only a few neighbours. A cube's top face, for example, never
touches its bottom face. In the polyhedra here, **every face touches every other face**. That is very
hard to achieve with flat faces and straight edges, and above 4 faces it forces the polyhedron
to have holes, like a donut.

The number of holes (the genus `g`) comes from Euler's formula `V − E + F = 2 − 2g`. The viewer
computes it and checks it for each model.

The models fall into two classic series and a relaxed one, in which two faces may share several edges.

### Series 1: every face touches every other face

Every pair of faces shares exactly one edge. With `F` faces, each face is an `(F−1)`-gon, three
faces meet at every vertex, and the number of holes is `g = (F−3)(F−4)/12`. The genus must be a
whole number, so only some face counts are possible: 4, 7, 12, 15, 16, …

| Polyhedron | Faces | Face shape | Vertices | Edges | Holes | Status |
|---|---|---|---|---|---|---|
| Tetrahedron | 4 | triangle | 4 | 6 | 0 | known |
| Szilassi (1977) | 7 | hexagon | 14 | 21 | 1 | known |
| next one | 12 | 11-gon | 44 | 66 | 6 | **not known**; a preprint says impossible |

- **Tetrahedron.** The only polyhedron without holes where every face touches every other.
- **Szilassi polyhedron.** It shows that a map on a torus can need 7 colours: every face borders
  all the others, so no two faces can share a colour.
- **The next one** would have 12 faces, each an 11-gon touching the other 11, with three edges at
  every vertex. Nobody has built it. The hard part is to make all 12 faces flat without the polyhedron passing
  through itself. A preprint of December 2026 claims a computer proof that this is impossible
  ([arXiv:2612.22739](https://arxiv.org/abs/2612.22739)); we have not checked it.

### Series 2: every vertex is joined to every other vertex

The "mirror image" (dual) of series 1: swap faces and vertices. All faces are triangles, every
pair of vertices is joined by an edge, so the polyhedron has no diagonals at all. With `V` vertices,
`g = (V−3)(V−4)/12`.

| Polyhedron | Vertices | Faces | Edges | Holes | Status |
|---|---|---|---|---|---|
| Tetrahedron | 4 | 4 | 6 | 0 | known |
| Császár (1949) | 7 | 14 | 21 | 1 | known |
| next one | 12 | 44 | 66 | 6 | **impossible** |

The tetrahedron is its own dual, so it starts both series. Here the next step is settled:
in 2010 Lars Schewe proved that a 12-vertex polyhedron of this kind cannot be built without
self-intersections.

### The relaxed series: some pairs of faces share several edges

The Mizhaev octahedron has 8 flat nine-sided faces, 24 vertices, 36 edges, three faces at every vertex, and three holes
(`24 − 36 + 8 = −4`, so `g = 3`). Every face still meets every other, but the rule is relaxed:
20 pairs of faces share one edge, and the other 8 pairs share two.

It cannot belong to series 1: for 8 faces the formula gives `(8−3)(8−4)/12 = 20/12`, which is not
a whole number. All its vertices have integer coordinates, so every property can be checked exactly, with no rounding.

The [Röst–Vígh polyhedron](https://arxiv.org/abs/2609.32998) (2026) is a second, different example with the same
counts: 8 nine-sided faces, 20 pairs sharing one edge and 8 pairs sharing two, genus 3, rational coordinates.

Since December 2026 there is a formula for all even numbers: take a tetrahedron, replace each of its four faces by an even number of almost
equal planes, and fill every second gap between them. It gives a polyhedron of this kind for every even number of faces from 8 on
([proof](proofs/even-number-of-faces.md)); the larger ones are extremely thin. The solid with 11 faces was found by a computer search. We know no
formula for odd numbers of faces; which of them are possible beyond 7 and 11 is open. The full table is [above](#for-which-numbers-of-faces).

## Research

New to the terms (genus, map, handle, UNSAT, DRAT, Gauss degree)? Read the plain-language
[glossary](research/12-faced-polyhedron/GLOSSARY.md).

Interactive [research map](https://kaoalllex.github.io/polyhedrons/research/12-faced-polyhedron/map/): every idea,
hypothesis and experiment of the 12-face search, and how they lead to each other and to the results.

Ongoing research: start at [`research/12-faced-polyhedron/README.md`](research/12-faced-polyhedron/README.md)
(state of the problem, verdicts, experiment queue, how to verify every claim with one command).
To run the overnight search locally see
[`research/12-faced-polyhedron/overnight/HOW_TO_RUN.md`](research/12-faced-polyhedron/overnight/HOW_TO_RUN.md).

## Viewer controls

- **Pick a face** in the model or by its number in the list: its outline takes the colours of the faces it touches there.
  Pick a second face to see the edges the two share. Esc or a click beside the model clears the choice.
- **Faces:** show or hide individual faces, or change their opacity, to look inside the model.
- **Holes:** switch the lights off to see a closed loop of light through every hole. No loop can be taken off the solid.
  Pick a loop, in the model or by its number, to fly to that hole.
- **Fly through:** in the *Holes* view, tick the holes and board the ship. Space stops the engines, W A S D and the arrows
  steer by hand, a click lights a face, and the map in the corner shows where you are. Esc leaves the ship.
- **Light background:** switch between dark and light themes. The page remembers the choice.

## See also

- [A genus-3 polyhedron, relaxed](https://ex.rs/a-genus-3-polyhedron-relaxed/): another interactive
  visualisation of Mizhaev's octahedron, which morphs it into a smooth genus-3 surface.
- [Totocaèdres](https://totocaedres.fransys.io/en): interactive figures of P1 and P2 by their author.
- [Ruslan Mizhaev, arXiv:2609.17700](https://arxiv.org/abs/2609.17700)
- [Szilassi polyhedron](https://en.wikipedia.org/wiki/Szilassi_polyhedron) and
  [Császár polyhedron](https://en.wikipedia.org/wiki/Cs%C3%A1sz%C3%A1r_polyhedron) on Wikipedia
