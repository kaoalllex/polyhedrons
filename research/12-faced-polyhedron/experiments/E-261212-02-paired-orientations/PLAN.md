# E-261212-02: four new inward orientations on P1 and P2, with and without the eleven-line cuts

Pre-registration of both stages of the [week plan](../../ROADMAP-archive.md#week-plan-for-the-paired-pilot-2026-12-12), written before any compute on the inputs.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, explore.
* **Questions**, answered separately:
  1. Search: does one of four new (planes, inward mask) cases contain an embedded cubic 12-face surface with all 66 pairs and genus at most 10?
  2. Method: does importing strengthened connectivity cuts from older masks lower the cost of deciding such a case?
* **Hypotheses moved**: H-261212-03 (question 1), only by a verified hit. H-261212-02 (question 2), by the registered gate below.
* **H1 / H0**: 1. at least one case has such a surface / none has. 2. the gate is met / at least one threshold is missed.
* **Why**: 228 surviving orientation orbits were not run in E-261212-01. In retrospect the library blocks 1,011 of 1,019 logged rounds of held-out masks ([review](../../reviews/strategy-review-2026-12-12.md#a-transferable-cut-from-the-neighbour-requirement)); that is coverage, not time.
* **What is different from the parked cases**: masks from size-four orbits, so the solid cannot be D2-invariant; a paired comparison.
* **Code**: `paired.py` imports the encoder, cut loop, exact checks and old control groups unchanged from `E-261212-01/orient12.py`. `inputs.json` holds the SHA-256 of 54 input and code files, checked at every launch. Any edit of `paired.py` after `prepare` invalidates the later gates.

## Stage 1a, `prepare` (no solver call)

* **Selection**, per parent. Screen for all pairs. D2 orbits of the survivors from the exact row permutation. They must partition the survivors and reproduce `orbits.log` (P1 115 = 4 + 22 + 89, P2 121 = 4 + 19 + 98) and the eligible range 78-161 of `orient.log`.
  Orbits of size four only, least mask of each, sorted by (cells left after inward closure, mask). Slots: `first` = rank 1, `median` = rank ceil(N/2), that is 45 of 89 and 49 of 98. `selection.json` keeps ranking, members and the four base-formula hashes.
* **Library**, per parent. The four archived `cuts.jsonl` of that parent, hashes checked. For every cut the shortest clause among itself and its strengthened subsets, ties by sorted literals. Distinct clauses must number 6,480 (P1) and 6,044 (P2). Order: (length, literals); hash recorded.
  A literal is identified by all its segments (face, line, two endpoint triples) and, by decoding the CNF, as the parity of its four cells. This table remaps the pool into each new formula. A second implementation (union-find) must confirm that each clause is necessary and reject shortened ones.
  The published V = 64 solid and the archived V = 64 control must satisfy every clause; a failure is a discrepancy.

## Stage 1b, `controls` (eight units, at most 60 s each)

| Unit | Must hold |
|---|---|
| small | Szilassi V=14 and Röst-Vígh V=24 found unhinted; V=20 rejected; masks 0 and 240 of 16; fixed V=24 accepted at bounds 26 (strict slack) and 24, rejected at 22; SAT and UNSAT shard controls |
| planted P1, P2, **both versions** | published solid accepted at the natural five-run cap and at bound 64, rejected at three runs and at bound 60 |
| full64 P1, P2, **both versions** | all-pairs V=64 solid found unhinted, exactly verified |
| partial P1, P2, baseline only | V=60 solid without pairs (0,11), (2,4) found unhinted, EMBEDDED with the other 64 pairs, accepted at bound 60 |
| timeout | a blocking solver call with a child process, cap 10 s: status UNKNOWN, reason `unit cap`, no survivor, no result, summary `incomplete`, never `exhausted` |

* `verify_candidate.py --all-pairs` on the eight saved objects: PASS on six, exit 1 with EMBEDDED on the two partial ones.
* **Gate**: every check, with the registered number of checks per unit. A cap or a failure blocks all targets; no repair and no second control run. Only a crash in `prepare`, before any solver call, may be repaired once by a dated amendment.

## Stage 2, `target` (eight single-worker units, 180 s each, killed at 179.5 s)

* {P1, P2} x {first, median} x {baseline, enhanced}, launch order in `matrix.json` (each version has position sum 18). All start together on eight cores.
* Both versions: fresh CaDiCaL 1.9.5, default options, twelve mask units, all 66 pairs, V <= 60, free cells, same live lazy cuts, no hints, nothing shared. Enhanced adds only the ordered pool. Base hash must equal the registered one in both versions.
* Each unit first runs a SAT (Röst-Vígh V <= 24) and an UNSAT (V <= 20) control, without the library.
* `selection.json` and `pool.json` are committed with the control results before this stage.
* Afterwards `audit` rebuilds all hashes from encoder, pool and logs and checks that every live cut separates its anchors.

## Decisions

* **Search**. Model: candidate-check, `verify_candidate.py FILE --all-pairs` PASS, F = 12, cubic, E <= 90, 66 multiplicities, at g = 6 also `--target S0`; then to the lead for a predeclared transfer. A model that fails an exact check, or a model whose pair is UNSAT: DISCREPANCY, stop and diagnose. UNSAT-SOLVER: that mask on those planes, V <= 60, planning only. Cap or kill: UNKNOWN, no information.
* **Method**. Valid only without hit, discrepancy or interruption, with both units of every pair and equal base hashes. Cost of a unit = max(wall, CPU); a local timeout is priced 180 s; enhanced also pays both `library` units in full. Keep the library for future pricing only if all four enhanced units finish, at least three beat their baseline strictly on unit wall, and enhanced cost <= 0.75 x baseline. A valid miss parks this version. Void: H-261212-02 unresolved. This is a cost rule for four inputs, not a speed ratio.
* **Predictions** (planning numbers): controls pass (85%); at least one baseline unit is capped (45%); the gate is met (45%); a verified hit (3%).
* **Grid**: none, the cap and the slots are set by the week plan.
* **Budget**: laptop on AC, `caffeinate -dimsu`, owner permission of 2026-12-12: at most 8 cores, 10 min wall and 0.5 core-h (1,800 core-s) in total. Controls <= 240, target <= 1,440, shared <= 120 core-s (preparation, drivers, checkers, audit). `results/budget.jsonl` carries the sums; its first row charges the software test of the job runner (sleep commands, no input read). The driver kills on cap, core or wall limit and says why each unit ended.
* **Power**: four inputs. One run per version, eight at once, so timing noise is not measured; close wins are reported as such.
* **Proofs**: none. No negative claim is named. **Counter calibration**: no float diagnostic enters a verdict.
* **Scenario move**: none for S0 (A / B / C).
* **Follow-up tree**: none. No retry, other orbit, offset move or reserve A.
* **Stop rule**: failed control, verified hit, discrepancy, shared budget, or all eight units ended.
* **STATUS / ROADMAP**: new STATUS section, DR12 and DR18 rows, ROADMAP row done, both hypotheses updated.

## Amendments

1. 2026-12-12, before any compute on the inputs. The owner allows this run on battery and watches the laptop. `run.sh` logs the
   power state per stage instead of refusing. Limits, code, inputs, gates and order are unchanged. Both versions run side by side, so
   a power-related slowdown hits both; a sleep or a forced shutdown counts as an interruption and voids the comparison.
