---
id: E-261227-03
title: A threefold axis with 12 pairwise adjacent faces - all types of planes
date: 2026-12-27
status: done
concluded: 2026-12-27
verdict: FOUNDATION for 12 faces with a threefold axis (NUMERICAL, list nearly complete, no solid); 13 faces underpowered@2.25 core-h
direction: []
origin: [H-261223-02, E-261227-01]
tests: [H-261223-02]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 1 2, J 2, explore | [`PLAN.md`](PLAN.md), program [`scan.cpp`](../../reviews/2026-12-24-balanced-planes/scan.cpp)

## Goal

Which symmetries can a solid with pairwise adjacent faces have? For 13 faces only a half-turn or a threefold axis is possible. This is the largest case below 13 in which all types of planes with a threefold axis can be searched.

## Result

No solid with 12 faces and a threefold axis on 6.45 million types of planes, nearly all. The walks with 13 faces have no valid control. See [`CONCLUSION.md`](CONCLUSION.md).

## Commands

    cd research/12-faced-polyhedron/reviews/2026-12-24-balanced-planes && export T=$(mktemp -d)
    ./cc.sh $T/scan12 scan.cpp 12 && THREADS=4 RAYS=6 $T/scan12 C3 gggg 41 7200 $T/12.txt
    ./cc.sh $T/rot13 ../2026-12-27-night/rot.cpp 13 -DORDER=3 -I . -I ../../experiments/E-261226-05-walks-in-the-hub
    LOW=0 SAVE=2 LIM2=20000 DEEPV=4 Q=.2 $T/rot13 1301 300 1000 24 .25 1500 $T/13
