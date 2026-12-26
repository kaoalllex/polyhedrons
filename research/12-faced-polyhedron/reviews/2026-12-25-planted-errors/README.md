# Would the controls of the nine-face searches notice a wrong rule? 2026-12-25

"No solid with nine faces" rests on two programs ([E-261223-10](../../experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md), [E-261223-11](../../experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md)) and on their controls. A control is worth what it catches.
So 50 small errors were planted, one at a time, each making one rule a little too strong (29 in `search.hpp`, 21 in `second.cpp`), and every changed program had to pass the controls that the real one had passed. The errors are hypothetical; none is in the code that ran.

**Result: the old controls catch 44 of 50. Three new controls catch the other six, and both unchanged programs pass the new ones too.** The claim stays what it was, UNSAT-SOLVER, and stands on better ground. One AI session planted the errors and wrote the new controls. A second one ran all six controls again on both real programs (passed) and planted P1-18 and P2-02 again: the old controls miss both, the new ones catch them with the same numbers. A third session that was to judge the report stopped at a usage limit, so its opinion is missing.

| | Control | Catches |
|---|---|---|
| C1 | all 11 arrangements of 7 planes: only Szilassi's solid | old |
| C2 | all 2,628 arrangements of 8 planes: the two known solids | old |
| C3 | 40 problems with nine planes where some pairs may be missing, 180 solutions | old |
| **C4** | the same problems at the bound for the number of holes that the nine-face search uses (at least three holes): 21 solutions | new: two of the holes |
| **C5** | the same problems at two bounds that some solutions meet exactly: 80 problems, 255 solutions | new: all but one of the errors in this bound |
| **C6** | every problem with other names and sides, so that solutions lie in the first and in the last class of sides: 80 problems, 360 solutions | new: errors in the loop over the sides |

* **The gap.** Three errors would really have lost solids and no old control saw them: P1-18, P2-02 and P2-04, all in the bound for the number of holes. The old problems never came near the bound at three holes, where a solid with nine faces would first appear.
* **Harmless.** The other three (P1-22, P1-25, P2-17) change nothing for the search that ran: one makes the bound weaker, two skip a class of sides that both programs skip anyway for every arrangement of the list.
* **Not tested**: errors in the parts that both programs share (the list, the cells, the test for infinity), combinations of errors, changed programs on the whole list.
* `search.hpp` is made for at most ten planes; compiled for eleven as it stands it loses solids without a warning (16 bits for 18 positions). [`on_planes.py`](../2026-12-22-joint-annealing/on_planes.py) widens it, and the control with 11 faces was made with that.

    python3 run_mutants.py ../../../.. WORK --list
    python3 run_mutants.py ../../../.. WORK --new --only P1-18,P2-02,P2-04

The six controls on the two real programs alone, three minutes on one core (2026-12-26: all right):

    python3 run_mutants.py ../../../.. WORK --new --only none

WORK is any empty folder for copies and builds; one error takes one to three minutes on one core, all of them about two hours. Every row of the table can be rebuilt; the full list of errors is in the program and in the [report](REPORT.md).
