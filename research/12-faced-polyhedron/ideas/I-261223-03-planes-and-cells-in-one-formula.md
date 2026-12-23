---
id: I-261223-03
title: One SAT formula whose unknowns are the types of the planes and the solid cells
date: 2026-12-23
status: tried
origin: [E-261222-04, I-261223-01, E-261116-07]
---

So far a search fixed one thing first: a face map (then planes for it), or a set of planes (then cells). Here both are unknown at once. The signs of all
determinants of four planes, the plane at infinity included, are Boolean variables with the 3-term Grassmann-Pluecker relations; every sign vector has a variable
"this cell is solid". At a point of three planes the local picture of the surface depends on the signs around it. That every plane carries exactly one
polygon is added lazily, by clauses that hold for every type of arrangement.

Why it might help: no map, no genus and no start are needed, so an answer "unsatisfiable" covers all genera at once. The price of a type is a few conflicts,
not one solver call.

Cheapest test: seven and eight faces with a half-turn (solids are known), then nine faces with a symmetry ([E-261223-01](../experiments/E-261223-01-nine-faces-one-formula/README.md)).
E-261116-07 also had cells and no map, but fixed the number of edges, demanded connected faces by eager clauses and had no symmetry; it stopped at eight
faces without a model. New here: the lazy clauses, the free genus, and the symmetry inside the formula.

2026-12-23: it decides nine faces with a symmetry (none, FD14). Without symmetry nine faces would take more than about 1,500 core-hours ([price](../experiments/E-261223-01-nine-faces-one-formula/explore/README.md)).
