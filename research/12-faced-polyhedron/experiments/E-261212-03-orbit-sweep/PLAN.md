# E-261212-03: one bounded baseline attempt per remaining inward orientation orbit on P1 and P2

Pre-registration of both stages of the [week plan](../../ROADMAP-archive.md#week-plan-for-the-orbit-sweep-2026-12-12), written before any compute on the inputs. Design and limits come from [README](README.md).

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, exploit.
* **Question**: does one of the 224 remaining (planes, D2 orbit of inward masks) classes contain an embedded cubic 12-face surface with all 66 pairs adjacent and V <= 60 (genus <= 10)?
* **Hypothesis moved**: H-261212-04, only by a verified hit.
* **H1 / H0**: at least one class has such a surface / none has.
* **Why**: P1 and P2 carry all-pairs solids at genus 11. Twelve orbits are decided at solver level (E-261212-01, E-261212-02), the four non-invariant ones in 1.3-3.1 s each.
* **What is different from the parked cases**: other inward masks, size-two orbits for the first time. A rotation of the planes maps the solids of one mask to those of its image, so one representative per orbit suffices (PROVED-1). The solid itself may break every rotation.
* **Code**: `sweep.py`. Encoder, cut loop, exact checks and old control groups are imported unchanged from `E-261212-01/orient12.py`, the checker loop and the blocking test solver from `E-261212-02/paired.py`, the schedule from `allocation.py`. `inputs.json` holds the SHA-256 of 74 input and code files, checked at every launch; every own file must be committed. An edit of `sweep.py` after stage 1 invalidates its gate. `test_allocation.py` and `test_sweep.py` use synthetic data only.

## Stage 1, `controls` (at most 240 core-s)

Eight lanes, the ones the sweep uses, with the same allowance rule. Each lane runs in this order:

| Unit | Must hold |
|---|---|
| timeout | a blocking solver call with a child process, capped at 5 s: UNKNOWN, reason `local cap`, SIGKILL, no surviving child, no result, charge within its allowance; a lane with it is `incomplete`, never `exhausted` |
| sat | next job on the same lane, through the target worker: Röst-Vígh, mask 240, V <= 24 gives a model |
| unsat | Röst-Vígh, mask 240, V <= 20 gives UNSAT-SOLVER |

Then, spread over the lanes and after them:

| Unit | Must hold |
|---|---|
| base, indep (P1, P2) | complete inventories by the baseline screen with `eligible`, and by the independent `inventory.py` with the rotations applied to half-spaces. Equal masks, eligible counts and orbit members; transcript equal to `inventory.log` |
| allocation | `allocate` gives the same 8 x 28 cases from both inventories (22 + 87 on P1, 19 + 96 on P2). The file with orbit, eligible count, rank, shard and position is hashed in the ledger and committed before stage 2 |
| small | Szilassi V=14, Röst-Vígh V=24 found unhinted; V=20 rejected; masks 0 and 240 of 16; fixed V=24 accepted at bounds 26 (strict slack) and 24, rejected at 22 |
| planted P1, P2 | published solid accepted at the natural five-run cap and at bound 64, rejected at three runs and at bound 60 |
| full64 P1, P2 | all-pairs V=64 solid found unhinted and exactly verified |
| partial P1, P2 | V=60 solid without pairs (0,11), (2,4) found unhinted, EMBEDDED with the other 64 pairs, accepted at bound 60 |
| signs, signs2 (P1, P2) | `row_signs.py` reproduces its transcript; the same transport check on the least size-two mask of each parent |
| stop | a model on lane 0 stops seven blocked lanes: 1 MODEL, 7 INTERRUPTED, 8 NOT RUN |

* `verify_candidate.py --all-pairs` PASS on the nine Röst-Vígh models and on four of the six other saved objects; the two partial ones are EMBEDDED and fail it.
* **Gate**: every check. Any cap (except the forced one), failure or crash blocks the sweep. No repair and no second control run without the lead.

## Stage 2, `target` (at most 8 x 168 = 1,344 core-s), then `audit`

* Per case: fresh process and fresh CaDiCaL 1.9.5 with default options, `Formula(a, 60, True, [mask])`, twelve mask units, all 66 pairs, free cells, live connectivity cuts. No hints, imported cuts, cell symmetry, K limits or offset changes.
* Order: sort by parent, orbit size, eligible count, mask; deal round-robin over eight shards; inside a shard sort by eligible count, parent, mask.
* Cap of the next case = `allowance_ns(completed, spent)` = min(30 s, 168 - spent - 6 x cases after it), from process start, with 0.25 s kept for the kill. Charge = max(wall, CPU) in ns. A zero allowance starts nothing.
* A model is saved before any other work. Its exact check runs afterwards in its own process, outside the case cap; 60 s of wall are reserved for it.
* `audit` (no solver): rebuilds each attempted base and full formula hash from the encoder and the saved cuts, compares the mask units with the allocation and checks that every live cut separates its anchors. For a timeout it hashes the formula at the last complete cut round.

## Decisions

* **MODEL**: everything stops. candidate-check, `verify_candidate.py FILE --all-pairs` PASS, F = 12, cubic, E <= 90, 66 multiplicities, at g = 6 also `--target S0`; then to the lead for a predeclared transfer. A model that fails an exact check: DISCREPANCY, stop and diagnose.
* **UNSAT-SOLVER**: that orbit on those planes, all 66 pairs, V <= 60, planning only.
* **UNKNOWN** (local cap): no information, the shard goes on. **INTERRUPTED** (started, ended by a shared stop) and **NOT RUN** (never started) are listed apart. Coverage is reported as attempted and decided, by parent and orbit size, with every unresolved ID.
* Partial coverage parks nothing beyond the decided cases. Only 224 UNSAT-SOLVER answers park this inventory for planning and return reserve A for a decision. Neither is a negative existence claim.
* **Predictions** (planning numbers): controls pass (80%); all 224 decided (40%), else the lead gets the list of open IDs and their cut counts as a price; at least 202 decided (75%), else the one-pass price model of the paired pilot was wrong; a verified hit (3%).
* **Grid**: none. The allowance rule is fixed by the week plan.
* **Budget**: laptop on AC, `caffeinate -dimsu`, owner permission of 2026-12-12: at most 8 cores, 10 min wall and 0.5 core-h (1,800 core-s) in total with controls. Shared work (drivers, checks of a model, audit, software tests) at most 216 core-s. `results/budget.jsonl` carries the sums; its first row charges the synthetic software tests. Core, wall and case limits are enforced by the driver with SIGKILL.
* **Power and limitation**: on P1 and P2 every known solid sits at mask 15. The sign transport shows that the mask bits are read correctly on equivalent descriptions of those solids, not that the solver finds a solid at a new orientation. No hit rate follows from the controls. The allowance favours easy early cases, so UNKNOWN is not a random sample.
* **Proofs**: none, no negative claim is named. **Counter calibration**: no float diagnostic enters a verdict; the vertex bound is tested on both sides and with slack.
* **Scenario move**: none for S0 (A / B / C).
* **Follow-up tree**: none. No retry, second pass, offset change, reserve A or cut library.
* **Stop rule**: control failure, model, discrepancy, error, shared cap, or all cases ended.
* **STATUS / ROADMAP**: new STATUS section, DR12 and DR18 rows, ROADMAP row done, H-261212-04 and I-261212-05 updated.

## Amendments
