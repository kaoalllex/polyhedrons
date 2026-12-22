# Polyhedrons

**Live page: https://kaoalllex.github.io/polyhedrons/**

Interactive 3D viewer of polyhedra in which every face shares an edge with every other face:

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
- **New (December 2026), from our own search:** a polyhedron with
  [11 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_11_genus8), genus 8, and one with
  [16 faces](https://kaoalllex.github.io/polyhedrons/#lab_s1_16_genus21), genus 21

The page opens on the solid with 16 faces. Link to a specific model with a hash, e.g. `#szilassi`, `#csaszar`,
`#tetrahedron`, `#rost_vigh`.

The list on the page starts with the results of our own search. The two with 11 and 16 faces have every pair of faces
adjacent. The group *Our partial results* holds exactly verified partial objects (for example 12 faces, genus 3, 48 of the
66 face pairs adjacent), **not solutions**. None of our models solves the 12-face problem below. Each one links to its
source file. Where they come from is in
[`research/12-faced-polyhedron/witnesses/`](research/12-faced-polyhedron/witnesses/README.md).

## Why these polyhedra are special

In a typical polyhedron a face touches only a few neighbours. A cube's top face, for example, never
touches its bottom face. In the polyhedra here, **every face touches every other face**. That is very
hard to achieve with flat faces and straight edges, and above 4 faces it forces the polyhedron
to have holes, like a donut.

The number of holes (the genus `g`) comes from Euler's formula `V − E + F = 2 − 2g`. The viewer
computes it and checks it for each model.

The models fall into two classic series, plus one that stands apart.

### Series 1: every face touches every other face

Every pair of faces shares exactly one edge. With `F` faces, each face is an `(F−1)`-gon, three
faces meet at every vertex, and the number of holes is `g = (F−3)(F−4)/12`. The genus must be a
whole number, so only some face counts are possible: 4, 7, 12, 15, 16, …

| Polyhedron | Faces | Face shape | Vertices | Edges | Holes | Status |
|---|---|---|---|---|---|---|
| Tetrahedron | 4 | triangle | 4 | 6 | 0 | known |
| Szilassi (1977) | 7 | hexagon | 14 | 21 | 1 | known |
| next one | 12 | 11-gon | 44 | 66 | 6 | **open problem** |

- **Tetrahedron.** The only polyhedron without holes where every face touches every other.
- **Szilassi polyhedron.** It shows that a map on a torus can need 7 colours: every face borders
  all the others, so no two faces can share a colour.
- **The next one** would have 12 faces, each an 11-gon touching the other 11, with three edges at
  every vertex. Nobody has built it, and nobody has proved it impossible. The hard part is to make
  all 12 faces flat without the polyhedron passing through itself.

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

### Standing apart: some pairs of faces share several edges

The Mizhaev octahedron has 8 flat nine-sided faces, 24 vertices, 36 edges, three faces at every vertex, and three holes
(`24 − 36 + 8 = −4`, so `g = 3`). Every face still meets every other, but the rule is relaxed:
20 pairs of faces share one edge, and the other 8 pairs share two.

It cannot belong to series 1: for 8 faces the formula gives `(8−3)(8−4)/12 = 20/12`, which is not
a whole number. All its vertices have integer coordinates, so every property can be checked exactly, with no rounding.

The [Röst–Vígh polyhedron](https://arxiv.org/abs/2609.32998) (2026) is a second, different example with the same
counts: 8 nine-sided faces, 20 pairs sharing one edge and 8 pairs sharing two, genus 3, rational coordinates.

Every face meets every other in all of these, and all leave a remainder of 0 or 3 when the number of faces is divided by 4:

| Faces | Vertices | Edges | Holes | Source |
|---|---|---|---|---|
| 8 | 24 | 36 | 3 | Mizhaev (2026), Röst and Vígh (2026) |
| 11 | 50 | 75 | 8 | this project (2026) |
| 12 | 64 | 96 | 11 | [fransys-code](https://github.com/fransys-code/math-computations) (2026) |
| 16 | 112 | 168 | 21 | this project (2026) |

Which numbers of faces are possible, and whether there is a rule behind them, is open. We found no earlier example with 11 or
16 faces (search of 2026-12-22). Three programs that share no code accept both solids in exact arithmetic. They have not been
reviewed by a human yet. Planes, face lists and checks are in the
[witness list](research/12-faced-polyhedron/witnesses/README.md).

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
- **Lamp:** a point light you can switch on, drag by its arrows (or move with the X/Y/Z sliders),
  and dim or brighten. Faces block its light and cast shadows.
- **Light background:** switch between dark and light themes. The page remembers the choice.

## See also

- [A genus-3 polyhedron, relaxed](https://ex.rs/a-genus-3-polyhedron-relaxed/): another interactive
  visualisation of Mizhaev's octahedron, which morphs it into a smooth genus-3 surface.
- [Totocaèdres](https://totocaedres.fransys.io/en): interactive figures of P1 and P2 by their author.
- [Ruslan Mizhaev, arXiv:2609.17700](https://arxiv.org/abs/2609.17700)
- [Szilassi polyhedron](https://en.wikipedia.org/wiki/Szilassi_polyhedron) and
  [Császár polyhedron](https://en.wikipedia.org/wiki/Cs%C3%A1sz%C3%A1r_polyhedron) on Wikipedia
