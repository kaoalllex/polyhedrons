---
id: E-261223-11
title: All arrangements of nine planes, second program
date: 2026-12-23
status: done
concluded: 2026-12-24
verdict: "same answer as the first program, no solid with nine faces in the complete list: UNSAT-SOLVER@45 core-h"
origin: [E-261223-10]
tests: [H-261123-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 1 2 1 2, J 0, consolidate | budget: about 48 core-hours, one owner night. Started after [E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md) had ended without a solid.

> **Done 2026-12-24**: all 9,276,595 arrangements, no solid, all controls right. Two programs agree ([CONCLUSION](CONCLUSION.md)).

## Goal

The same question and the same list as [E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/), answered by the independent search that Codex wrote for its review. Pre-registered in [PLAN](PLAN.md).

## Files

* [second.cpp](second.cpp): [check.cpp](../E-261223-10-all-arrangements-of-nine-planes/reviewer/check.cpp) of the reviewer with a reader for the list and controls; its search is unchanged. The method is in the [report](../E-261223-10-all-arrangements-of-nine-planes/reviewer/report.md).
* [shared_check.cpp](shared_check.cpp), [shared_cells.cpp](shared_cells.cpp), [shared_check.sh](shared_check.sh): independent check of what both searches share, the list and the cells; [log](results/shared_check.log).
* [REVIEW.md](REVIEW.md), [reviewer/](reviewer/report.md): the text [proofs/nine-faces.md](../../../../proofs/nine-faces.md) refereed by Codex, with its own test programs.
* [run_all.py](run_all.py), `run.sh`, `progress.sh`: runner, pieces of 10,000 arrangements, restart, status.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-11 start 8      # then status, stop
    python3 run_all.py check                                                    # complete?  before any conclusion

## Next

Both programs found nothing. The argument for both is in [proofs/nine-faces.md](../../../../proofs/nine-faces.md).
