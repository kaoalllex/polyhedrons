---
id: E-261223-02
title: Growth over two frames - 13, 9 and 15 pairwise adjacent faces from the frames of the known solids
date: 2026-12-23
status: done
concluded: 2026-12-23
verdict: LOW-YIELD@12 core-h; no solid with 9, 13 or 15 faces, none excluded; eight faces with two frames completely searched (only the two known solids)
origin: [I-261223-06, E-261223-01, E-261222-02]
tests: [H-261223-02, H-261123-01, H-261222-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2 | budget: one session, batches of at most 50 min wall on at most 8 cores; a night only by the owner.

> Concluded 2026-12-23 ([CONCLUSION](CONCLUSION.md)): growth to 13 faces is too large for the formulas unless nearly all signs are kept, and then there is none. Eight faces with two frames: only the two known solids.

## Goal

Solids with eight or more faces look like two frames of four planes and r more planes ([I-261223-06](../../ideas/I-261223-06-two-frames.md); a control at the end showed that this means little for more than eight faces). Keep the two frames of a known solid, change r, and ask the
one-formula program of [E-261223-01](../E-261223-01-nine-faces-one-formula/explore/README.md) for all other signs and cells: r = 5 gives 13 faces, r = 1 nine, r = 7 fifteen (SPEC S1).

## Files

* [PLAN.md](PLAN.md), [CONCLUSION.md](CONCLUSION.md); [batches.log](results/batches.log): one line per batch.
* Makers of cases: [grow.py](grow.py) (frames kept), [bundle.py](bundle.py) and [like.py](like.py) with [bundles.cpp](bundles.cpp) (new planes near old ones), [subset.py](subset.py) (planes of a known solid); [run.sh](run.sh): one batch. The solver is `anygroup.cpp` of E-261223-01,
  unchanged; solutions become planes with `realize.py` there and are checked by `witnesses/verify_s1_cells.py`.
* [frame.cpp](frame.cpp): one formula per pattern of two frames; [twoframes.cpp](twoframes.cpp) and [patterns.txt](patterns.txt): the 211 patterns; [eight-faces.log](results/eight-faces.log).
* [known_solids.py](known_solids.py) and [flips.cpp](flips.cpp): frames and patterns of all recorded solids and of random planes, [known-solids.log](results/known-solids.log); [29 solids with 11 faces](results/11-faces-29-solids.txt) from night 1 of E-261222-02, not recorded elsewhere.
