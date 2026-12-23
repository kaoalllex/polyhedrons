---
id: E-261223-06
title: Nine faces between eight and ten, near a tetrahedron with a solid inside
date: 2026-12-23
status: done
concluded: 2026-12-23
verdict: LOW-YIELD@3.5 core-h; no solid with nine faces in 38 complete cases, one case open; controls with 8 and 10 faces passed
origin: [I-261223-09, E-261223-04]
tests: [H-261123-01, H-261223-03]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | budget: at most 21 core-hours, expected far less, on at most 8 cores by day.

## Goal

All known solids with 7, 8 and 10 pairwise adjacent faces follow one pattern of outer and inner sheets near a tetrahedron ([table](../../ideas/I-261223-09-nine-faces-between-eight-and-ten.md)). The place for nine faces in it is empty. Fill it or show that the closest cases are empty. Pre-registered in [PLAN](PLAN.md).

## Result

None. The class 2+2, 1+1, 1+1, 1+0 is empty for nine faces (all 36 corner patterns), two patterns of 2+2, 2+1, 1+0, 1+0 too; 3+2, 1+1, 1+0, 1+0 is open after 2 h. The controls gave solids with 8 and 10 faces. [CONCLUSION](CONCLUSION.md).

## Files

* [link.py](link.py) makes one formula per unit of [units.json](units.json), turns solutions into integer planes and runs both exact checks. [sides.patch](sides.patch) changes `anygroup.cpp` of [E-261223-01](../E-261223-01-nine-faces-one-formula/explore/README.md): thin bundles, and the side of the solid given for every plane.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-06 start 8      # then status, stop
