---
id: E-261227-01
title: All solids with 12 pairwise adjacent faces and three half-turns - which numbers of holes occur
date: 2026-12-27
status: done
concluded: 2026-12-27
verdict: FOUNDATION for the symmetry classes of 12 and 10 faces (NUMERICAL); 15 faces with D3 none on a list with about 99 % of random sets
direction: []
origin: [H-261222-01]
tests: []
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 1 2, J 2, explore | [`PLAN.md`](PLAN.md), program [`scan.cpp`](../../reviews/2026-12-24-balanced-planes/scan.cpp) (unchanged)

## Goal

Our solids with 12 faces have 8, 10 and 11 holes, and the open question is 7 (week plan items 8 and 15). With three half-turns the planes have only six free numbers, so nearly all types of planes can be searched one by one.

## Files

* [`results/types-with-a-solid.txt`](results/types-with-a-solid.txt): for each of the 759 types twelve numbers, one plane (a, b, c, d) of each of the three orbits; the other planes are (-a, -b, c, d), (a, -b, -c, d) and (-a, b, -c, d). After the bar: how many solids it carries.
* The logs of the scans. The full lists (about 1 GB for 12 planes) stay on the laptop in `overnight/work/E-261227-01`, outside git.

## Commands

    cd research/12-faced-polyhedron/reviews/2026-12-24-balanced-planes && export T=$(mktemp -d)
    ./cc.sh $T/scan12 scan.cpp 12 && THREADS=4 RAYS=6 $T/scan12 D2 ggg 21 10800 $T/12.txt
    ./cc.sh $T/scan10 scan.cpp 10 -DORBITS=5 && THREADS=4 RAYS=6 $T/scan10 C2 ggggg 31 2400 $T/10.txt
    c++ -O2 -std=c++17 -DPLANES=12 -o $T/names ../2026-12-27-night/names.cpp && $T/names < ../../experiments/E-261227-01-twelve-faces-three-half-turns/results/types-with-a-solid.txt

## Result

12 faces with three half-turns: only P1 and P2, 11 holes. 10 faces: no half-turn. 15 faces with a threefold axis and three half-turns: none found. See [`CONCLUSION.md`](CONCLUSION.md).
