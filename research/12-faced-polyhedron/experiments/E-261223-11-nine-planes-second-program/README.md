---
id: E-261223-11
title: All arrangements of nine planes, second program
date: 2026-12-23
status: running
origin: [E-261223-10]
tests: [H-261123-01]
produces: []
preregistered: true
---

> Scores T D F G R: 2 1 2 1 2, J 0, consolidate | budget: about 48 core-hours, one owner night. **Started by the owner on 2026-12-24 at 05:22 on six processes, after [E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md) had ended without a solid.**

## Goal

The same question and the same list as [E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/), answered by the independent search that Codex wrote for its review. Pre-registered in [PLAN](PLAN.md).

## Files

* [second.cpp](second.cpp): [check.cpp](../E-261223-10-all-arrangements-of-nine-planes/reviewer/check.cpp) of the reviewer with a reader for the list and controls; its search is unchanged. The method is in the [report](../E-261223-10-all-arrangements-of-nine-planes/reviewer/report.md).
* [run_all.py](run_all.py), `run.sh`, `progress.sh`: runner, pieces of 10,000 arrangements, restart, status.

## Commands

    bash research/12-faced-polyhedron/overnight/launch.sh 1223-11 start 8      # then status, stop
    python3 run_all.py check                                                    # complete?  before any conclusion

## Next

If both programs find nothing: STATUS, and the owner decides about a note.
