# E-261212-01: eight invariant inward orientations on P1 and P2

Pre-registration of week items 2a and 2b ([week plan](../../ROADMAP-archive.md#week-plan-owner-approved-2026-12-12)), written before any compute.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, explore.
* **Question**: does one of eight cases {P1, P2} x {mask 0, 15, 240, 255} contain an embedded cubic 12-face surface with all 66 pairs adjacent and genus at most 10?
* **Hypotheses moved**: H-261212-01. A verified hit supports it. Eight UNSAT-SOLVER outcomes park these eight formulas for planning. Anything else leaves the open cases unresolved.
* **H1 / H0**: at least one case has such a surface / none has.
* **Why**: P1 and P2 carry all-pairs solids at genus 11 and 64-pair solids at genus 10 under mask 15 ([cross-review](../../reviews/strategy-review-2026-12-10-codex.md)). Masks constant on the three D2 orbits of planes were the fast ones in the ordered prototype; the solid itself may break D2.
* **What is different from the parked methods**: no parent, patch, K bound or cell symmetry. Only the twelve inward sides are fixed.
* **Formula** (`orient12.py`, class `Formula`, adapted from the review prototype at 530c142d). Variables: inward side q_i of each plane (bit i of the mask = 1 when the positive side of row i is inward, rows in file order) and one free variable per bounded cell; unbounded cells are outside.
  1. Crossing plane i towards its inward side never leaves the solid (one face per plane, constant inward normal).
  2. An elementary segment is an edge when its four cells have odd parity; every required pair has an edge segment.
  3. A triple point is a vertex when its eight cells have odd parity; at most one line runs straight through a triple point.
  4. Number of vertices V <= 60 (totalizer, upper bound). Cubic F = 12 gives V = 20 + 4g and E = 30 + 6g (PROVED-1), so this is g <= 10 and keeps every g from 6 to 10.
  5. Lazy cuts: the boundary of a face is one cycle, so two selected parts need a selected segment across the split.
  All are necessary conditions (PROVED-1 argument in the cross-review). In a target unit all twelve mask bits are unit clauses.
* **Solver**: CaDiCaL 1.9.5 in python-sat 1.9.dev17, one worker per unit, default options. Recorded: SHA-256 of the base CNF and of the CNF with all cuts; the cuts; the cells of every model.
* **Stage 2a, controls**: seven single-worker units, each at most 60 s.

| Unit | Must hold |
|---|---|
| small | Szilassi V=14 and Röst–Vígh V=24 recovered without a hint and exactly verified; Röst–Vígh V=20 rejected; its invariant masks are 0 and 240 of 16 survivors. Strict slack: the V=24 selection, all cells fixed, accepted at bounds 26 and 24, rejected at 22 |
| planted P1, P2 | Invariant masks exactly 0, 15, 240, 255 of 404 / 434 survivors. Published solid accepted at the natural cap of five runs, rejected at three; accepted at bound 64, rejected at bound 60 with all pairs |
| full64 P1, P2 | All-pairs solid with V=64 found unhinted, masks tried in order (invariant first) |
| partial P1, P2 | With (0,11) and (2,4) forbidden, V=60 found unhinted, EMBEDDED with exactly the other 64 pairs; accepted at bound 60 on its own pair set |

* **Exact check of controls**: `ladder_exact.verify`, the standalone rational checker of E-261103-05 with adjusted counts (all-pairs records), and `verify_candidate.py --all-pairs`: exit 0 on the four full records, exit 1 on the two partial ones. The partial clauses never enter a target formula.
* **Pilot gate**: 2b starts only if every 2a check holds with the same `orient12.py` (hash checked by the driver). One repair of `orient12.py` is allowed, inside the 360 core-s. A cap counts as a failure.
* **Stage 2b, target**: eight single-worker units of at most 150 s, shard k = (P1 if k < 4 else P2, mask k mod 4 of 0, 15, 240, 255), all 66 pairs, V <= 60. Each shard first runs a SAT control (Röst–Vígh, mask 240, V <= 24, exactly verified) and an UNSAT control (V <= 20) through the target encoder.
* **Predictions** (planning numbers, none for a hit): all 2a controls pass at the first attempt (70%; if not, one repair); at least one target unit is cut by its cap (50%; its case stays UNKNOWN and is reported to the lead); both mask-0 units finish (60%).
* **Grid**: none. The eight cases are the whole family; the single cap is set by the week plan.
* **Budget**: laptop on AC under `caffeinate -dimsu`, owner permission of 2026-12-12 for at most 8 cores, 10 min wall and 0.5 core-h (1,800 core-s) in total. Controls at most 360 core-s with the repair, target at most 1,200, overhead at most 240. A unit is charged max(wall, CPU) including start-up and exact checks. Wall is the sum over the driver launches. `results/budget.jsonl` carries both between launches; external SIGKILL enforces them.
* **Power**: the fixed-plane controls show the encoder finds objects on these two arrangements. They were known when the method was designed, so they give no hit rate and are not the random-plane rung R4.
* **Proofs**: none. UNSAT is `UNSAT-SOLVER` and names no negative claim.
* **Counter calibration**: no float diagnostic enters a verdict. The vertex bound is tested on both sides and with slack.
* **Scenario move**: none for S0 (A / B / C).
* **Outcomes**:
  * model that passes: candidate-check, `verify_candidate.py FILE --all-pairs` PASS, F = 12, cubic, E <= 90, 66 multiplicities; at g = 6 also `--target S0`. Then to the lead for a predeclared transfer.
  * model that fails an exact check: DISCREPANCY, stop and diagnose, no further target run.
  * UNSAT-SOLVER: that mask on that arrangement, all 66 pairs, V <= 60, these planes only.
  * cap, kill or incomplete cut loop: UNKNOWN, no information about the case.
* **Follow-up tree**: none. No extension, other masks, moved offsets or second attempt at an UNKNOWN case.
* **Stop rule**: failed control after one repair, first verified hit, checker discrepancy, budget, or exhaustion of the eight cases.
* **STATUS / ROADMAP**: new STATUS section, DR12 and DR18 rows, ROADMAP row done; H-261212-01 stays open unless a hit is verified.

## Amendments
