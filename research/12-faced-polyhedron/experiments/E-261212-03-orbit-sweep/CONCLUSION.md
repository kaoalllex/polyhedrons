# E-261212-03: conclusion

* **Runs** (2026-12-12, laptop on AC under `caffeinate`, plan and code at 3287f687, allocation frozen at 42619311). `controls`, `target`, `audit`, each run once, no repair, no amendment. **1,175.8 of 1,800 core-s (0.327 core-h) and 216 of 600 s wall**, with 15 core-s for synthetic software tests (`results/budget.jsonl`, a manifest per unit group and shard, `results/power.log`).
* **One refused launch**: the first `target` start ended in the driver's own check before any unit, because the stage-1 commit had failed on a transient git lock. No case was touched; 2 core-s charged.
* **Controls** (`results/controls`): all passed at the first attempt. Both inventories agree on every mask, eligible count and orbit, and give the same 8 x 28 allocation (SHA-256 81a5ed2b...). On each of the eight lanes the forced timeout gave UNKNOWN without a surviving child, then the SAT and UNSAT controls succeeded. A model on one lane stopped the others (7 INTERRUPTED, 8 NOT RUN).

| Planes, orbit size | Cases | Attempted | UNSAT-SOLVER | UNKNOWN (30 s cap) | Interrupted / NOT RUN |
|---|---|---|---|---|---|
| P1, 2 | 22 | 22 | 21 | 1: q 245 | 0 / 0 |
| P1, 4 | 87 | 87 | 86 | 1: q 247 | 0 / 0 |
| P2, 2 | 19 | 19 | 18 | 1: q 245 | 0 / 0 |
| P2, 4 | 96 | 96 | 94 | 2: q 241, 247 | 0 / 0 |
| **All** | **224** | **224** | **219** | **5** | **0 / 0** |

* **Outcome**: no model. Per-case records with orbit, rank, shard, position, allowance, times, cut rounds and hashes are in `results/target/cases.jsonl`. No shard ran out of its 168 s.
* **Cost**: decided cases took 0.98-29.65 s, median 1.78 s; 33 needed more than the 6 s reserve. The slowest decided one, P2 q 120, ended by itself (exit 0, complete cut loop) 0.1 s before its kill point.
* **Open cases** (post hoc reading): all five had the full 30 s and reached 104-149 complete cut rounds. All have the positive side of rows 4-7 and the negative side of rows 8-11 inward, like the invariant mask 240 (77 and 149 s in E-261212-01). The other five of the ten remaining orbits of this form took 15-29 s. Cost grows towards that mask; nothing follows about a solution there.
* **Prediction vs outcome**: controls pass (80%), held. All 224 decided (40%), no. At least 202 decided (75%), held. A hit (3%), no.
* **Exact verification**: no candidate, so no candidate-check. The nine Röst-Vígh models and four saved control solids PASS `verify_candidate.py --all-pairs`; the two partial ones are EMBEDDED and fail it, as required. `results/audit`: base and full formula hashes of all 224 attempts rebuilt, all 130,977 live cuts separate their anchors. For the five open cases the hash covers the last complete round.
* **What may be claimed** (UNSAT-SOLVER, planning only): CaDiCaL 1.9.5 finds no assignment for the 219 listed formulas "planes of P1 or P2 as registered, the inward mask of the case, all 66 pairs, V <= 60". With the two pilots 231 of the 236 surviving orbits on these planes are decided at this level.
* **What may NOT be claimed**: a negative result (no proof). Anything on the five open orbits. That the inventory is exhausted. Anything on other offsets or planes, or on the existence of the target surface. Every known solid on P1 and P2 sits at mask 15, so no control shows discovery at a new orientation.
* **Hypothesis**: H-261212-04 stays open.
* **Verdict**: 219/224 UNSAT-SOLVER, 5 UNKNOWN, 0 NOT RUN @0.327 core-h, no hit. The 219 formulas are parked for planning; the registered condition for parking the whole inventory (224 of 224) is not met.
* **Next step**: none by the plan, back to the lead: what to do with the five open orbits, reserve A or a pause. No retry was made.
* **Rows updated**: STATUS 3bu, DR12, DR18; ROADMAP done; H-261212-04, I-261212-05; experiment-log.
