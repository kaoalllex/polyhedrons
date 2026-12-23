---
id: E-261223-04
title: Can a thin bundle near a tetrahedron have an odd number of planes?
date: 2026-12-23
status: done
origin: [I-261223-01, E-261222-04, E-261223-01]
tests: [H-261223-03, H-261123-01]
produces: [I-261223-09]
preregistered: true
concluded: 2026-12-23
verdict: no solid with nine faces in bundles of 3, 2, 2, 2 near a tetrahedron (UNSAT-SOLVER, planning only)
---

> Scores T D F G R: 2 2 2 2 2, J 2, explore | budget: at most one core-hour in a session. Larger sizes need the owner's word.

## Goal

The rule for even n replaces the four faces of a tetrahedron by bundles of 2, 4, 6, ... nearly equal planes. With an odd bundle it fails by a single pair of faces, for every n that was looked at. Is that a fault of the rule or of odd bundles?
One formula covers all solids with given bundle sizes: the signs of the determinants that depend on the lines inside the bundles and all cells are unknown. Pre-registered in [PLAN](PLAN.md).

## Commands

    python3 odd.py 2,2,2,2 60            # the whole class with eight faces; MAX=0 lists all solutions
    python3 odd.py 3,2,2,2 2400          # the whole class with nine faces
    python3 odd.py 3,2,2,2 60 0          # only the bundle of three is free, the others are those of the rule

`odd.py` builds the solver from `anygroup.cpp` of [E-261223-01](../E-261223-01-nine-faces-one-formula/explore/README.md) and [bundles.patch](bundles.patch).

## Result

None of the three classes with a bundle of three has a solid; with two planes at every face there are exactly the two known face maps with eight faces ([CONCLUSION](CONCLUSION.md)). Every sheet has the solid on one side only. Counting outer and inner sheets shows a regular pattern in all known solids with 7, 8 and 10 faces,
and it leaves four natural cases for nine faces ([I-261223-09](../../ideas/I-261223-09-nine-faces-between-eight-and-ten.md)).

    python3 planes.py 2,2,2,2 results/2,2,2,2_0,1,2,3.sol OUT_          # integer planes and both exact checks for all solutions
