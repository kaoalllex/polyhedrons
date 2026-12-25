---
id: E-261223-10
title: All arrangements of nine planes
date: 2026-12-23
status: done
concluded: 2026-12-24
verdict: "no solid with nine faces in the complete list, any genus, one program: UNSAT-SOLVER@58 core-h"
origin: [I-261223-15, E-261223-08]
tests: [H-261123-01, H-261112-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 2 2 2 2, J 1, exploit | budget: about 55 core-hours, one owner night on 8 cores; the first 50 min by day.

> **Done 2026-12-24**: all 9,276,595 arrangements, no solid, all controls right ([CONCLUSION](CONCLUSION.md)). The second, independent program gives the same answer ([E-261223-11](../E-261223-11-nine-planes-second-program/CONCLUSION.md)).

## Goal

Is there a solid with nine pairwise adjacent faces (SPEC S1), of any genus? All 9,276,595 simple arrangements of nine planes are tried, each once. Pre-registered in [PLAN](PLAN.md).

## Method

The nine planes of a solid can be moved a little into general position, the face map stays. Then they form a simple arrangement in projective space, and there are finitely many. For each one a search made for this question asks which cells can be solid. It replaces the formula of [E-261223-08](../E-261223-08-all-solids-with-eight-faces/): 0.02 s for nine planes instead of 40 s.

Notation: both lifts of the cells to the sphere are used. `sigma` says on which side of each plane the solid lies; a cell is the set of planes that have it on this side. Rules, each true for every solid:

1. **Upwards.** A face is one connected polygon, so the solid lies on one side of its plane along the whole face. A solid cell and a wall seen from the wrong side: the cell behind the wall is solid too. Walls can be crossed on a shortest way, so all cells with a larger set are solid.
2. **Infinity** misses the solid: the corners of solid cells never contain two opposite points, and on every line they lie in one half. A cell with three planes or fewer in its set would bring opposite points.
3. **Faces.** The face of plane p is one connected piece of possible regions, and it reaches every other plane along a segment that can be an edge. A region that cannot belong to the face has equal cells on both sides.
4. **Pairs.** Every pair of planes has a segment with one solid quarter (convex edge) or one empty quarter (reflex edge).
5. **Euler sum** (found by the reviewer). Give a cell the weight 1 - walls + segments - corners, counting only those where the cell is on the wrong side of all planes through them. A wall, segment or corner lies inside the solid exactly if the lowest cell around it is solid, so the sum over the solid cells is the Euler characteristic of the solid, 1 - genus. With V = 2E/3 and E >= 36 the genus is at least 3 and the sum at most -2.
6. If one cell is on the right side of all planes, the solid is star-shaped, its genus is 0, and nine faces are impossible.

Rule 6 and the Euler sum are for genus 1 or more; relaxed problems without this property may lose spheres, the 40 controls have it.

Complete lists of cells get a full test that uses only which cells are solid: one disc in every plane, allowed corners, infinity.

## Files

* [planes9.cpp](planes9.cpp): the list, from all one-plane extensions of the 2,628 arrangements of eight planes, with an exact canonical form. [arrangements.hpp](arrangements.hpp) is the file of E-261223-08.
* [search.hpp](search.hpp), [solids9.cpp](solids9.cpp): the search. After the runs, on 2026-12-24, `solids9.cpp` got the line `#include <string>`, without which it does not compile on Linux; nothing else changed. [controls.txt](controls.txt): 40 relaxed problems on nine planes with 180 solutions, checked before every piece.
* [run_all.py](run_all.py), `run.sh`, `progress.sh`: runner, pieces of 10,000 arrangements, restart, status.
* [reviewer/](reviewer/report.md): the answer of Codex (gpt-6.3-astra, high) with its own, independent program `check.cpp`. Second task, [try to lose a solid](reviewer/search-review.md): it found no way in the search or the list, repeated a small case without any pruning (2^20 sets of cells, equal), and asked for one repair: the driver did not stop when the list ends too early. Repaired in `solids9.cpp`; `run_all.py check` tests that every arrangement was read exactly once. [fresh-look.md](reviewer/fresh-look.md): another session looked for structure ([I-261223-16](../../ideas/I-261223-16-core-tetrahedron.md)).

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-10 start 8      # then status, stop
    python3 run_all.py check                                                    # complete?  before any conclusion
