---
id: E-261223-08
title: All solids with eight pairwise adjacent faces, every genus
date: 2026-12-23
status: done
concluded: 2026-12-23
verdict: exactly two solids with eight faces and one with seven, every genus; UNSAT-SOLVER for all other arrangements
origin: [I-261223-10, I-261223-12]
tests: [H-261123-01, H-261202-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 1 2, J 1, exploit | budget: 3 core-hours, 30 min wall on 5 or 6 cores by day.

## Goal

The complete list of all solids with eight pairwise adjacent faces (SPEC S1), for every genus and without any assumption about symmetry or shape. Seven faces come along as a control. Pre-registered in [PLAN](PLAN.md).

## Result

Exactly one solid with seven faces (Szilassi) and exactly two with eight (the two known maps, genus 3), for every genus. The solids are exact; that there are no others rests on the solver, without checked proofs. [CONCLUSION](CONCLUSION.md).

## Method

Instead of one large formula for all positions of the planes: list all simple arrangements of eight planes in projective space, there are only 2,628, and ask for each of them which cells can be solid.

* [arrangements.cpp](arrangements.cpp), [arrangements.hpp](arrangements.hpp): the list. Start with four planes and add one plane in all possible ways, on every line of two planes the sides of the new plane change once. Doubles are removed by a fingerprint of the cells that does not depend on names and orientations.
* [solids.cpp](solids.cpp): one formula per arrangement, 64 cells, solved by CaDiCaL; every solution is printed and blocked.
* [run_all.py](run_all.py): runner, chunks of 12 arrangements, restart, status.

## Why every solid is found

1. A solid has exactly three faces at every vertex. A small move of its planes keeps all vertices, edges and faces and brings the planes into general position (step by step in the [review](../E-261223-07-nine-faces-equal-corners/reviewer/report.md), Q1; an AI proof, PROVED-1 at most).
2. Eight planes in general position are a simple arrangement of planes in projective space, a uniform oriented matroid of rank 4. The list has every type if its length is the known number: 11 for seven and 2,628 for eight planes ([Fukuda, Miyata, Moriyama](https://arxiv.org/abs/1204.0645), Table 1, uniform, rank 4). A fingerprint shared by two types would make the list shorter.
3. Colour the cells inside the solid. At every point of three planes the eight cells around it look like nothing, like everything, or like a surface that is one disc without a plane on which only two opposite quarters belong to the surface.
4. The plane at infinity, moved a little, is a ninth plane in general position that misses the solid. So all corners of a solid cell lie on its finite side, and on every line of two planes its sides change once.
5. Every face is one polygon, so along its plane the solid lies on one side. A solid cell on the wrong side of a plane has a solid neighbour across this plane.
6. Every two faces share an edge: somewhere on the line of their planes one or three of the four cells around it are solid. This edge has two ends, and the corners of one face form a cycle that visits all other planes.
7. Every plane carries one disc. This is added step by step: a second piece, a hole or a band that closes through infinity is forbidden by a condition that is true for every solid.

The other direction is not automatic: a solution is a solid of curved planes. It becomes a solid with real planes only by integer planes that pass both exact checks.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-08 start 5      # then status, stop
