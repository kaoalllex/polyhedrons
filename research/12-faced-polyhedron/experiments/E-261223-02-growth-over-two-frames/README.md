---
id: E-261223-02
title: Growth over two frames - 13, 9 and 15 pairwise adjacent faces from the frames of the known solids
date: 2026-12-23
status: running
origin: [I-261223-06, E-261223-01, E-261222-02]
tests: [H-261223-02, H-261123-01, H-261222-01]
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2 | budget: one session, batches of at most 50 min wall on at most 8 cores; a night only by the owner.

## Goal

Every tested solid with eight or more faces is two frames of four planes and r more planes ([I-261223-06](../../ideas/I-261223-06-two-frames.md)). Keep the two frames of a known solid, change r, and ask the
one-formula program of [E-261223-01](../E-261223-01-nine-faces-one-formula/explore/README.md) for all other signs and cells: r = 5 gives 13 faces, r = 1 nine, r = 7 fifteen (SPEC S1).

## Files

* [PLAN.md](PLAN.md); [grow.py](grow.py): the frames of a solid, and the known signs and cells for a larger one; [run.sh](run.sh): one batch of cases.
* The solver is `anygroup.cpp` of E-261223-01, unchanged; solutions become planes with `realize.py` there and are checked by `witnesses/verify_s1_cells.py`.
