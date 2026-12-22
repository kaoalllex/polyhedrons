# E-261212-01: conclusion

* **Runs** (2026-12-12, laptop on AC under `caffeinate`, plan and code at e92fbc66, no repair, no amendment). Controls 41.7 core-s, 10.4 s wall. Target 355.7 core-s, 149.5 s wall, eight single-worker shards. Hash rebuild afterwards 1.7 s. Total **0.11 of 0.5 core-h and under 3 of 10 min wall** (`results/budget.jsonl`, a manifest per unit).
* **Controls** (`results/controls1/`): all seven units PASS at the first attempt. Szilassi V=14 and Röst–Vígh V=24 recovered; Röst–Vígh V=20 rejected; its fixed V=24 selection accepted at bounds 26 and 24, rejected at 22. P1 and P2: invariant masks 0, 15, 240, 255 of 404 / 434 survivors; published solid accepted at the natural run cap and at bound 64, rejected at three runs and at bound 60. Unhinted on each arrangement: an all-pairs V=64 solid (4.9 s and 3.4 s of solving) and the V=60 solid without pairs (0,11), (2,4) (1.8 s and 1.5 s), all at mask 15. This is the fixed-plane benchmark, not the random-plane rung R4.
* **Outcome**: all eight cases **UNSAT-SOLVER**; no model, no cap, no kill.

| Planes, mask | Cut rounds | Cuts | Unit wall, s |
|---|---|---|---|
| P1, 0 / 15 / 240 / 255 | 14 / 121 / 225 / 174 | 283 / 2102 / 4505 / 3338 | 2.2 / 17.0 / 76.8 / 56.9 |
| P2, 0 / 15 / 240 / 255 | 13 / 108 / 232 / 132 | 267 / 1706 / 4641 / 2542 | 1.9 / 11.3 / 149.2 / 39.9 |

* **Near the cap**: P2 with mask 240 ended by itself at 149.2 s of 150 s (exit 0, complete cut loop). It counts as decided, with no time reserve.
* **Prediction vs outcome**: controls at the first attempt (70%), held. At least one unit cut by the cap (50%), did not happen. Both mask-0 units finish (60%), held.
* **Exact verification**: no candidate, so no candidate-check. The four all-pairs controls pass `ladder_exact`, the standalone rational checker and `verify_candidate.py --all-pairs`; the two partial ones are EMBEDDED with exactly 64 pairs and fail all-pairs, as required. Each shard passed its SAT and UNSAT control. The eight base and full formula hashes were rebuilt from `orient12.py` and the saved cuts (`results/rebuild.log`).
* **What may be claimed** (UNSAT-SOLVER, planning only): CaDiCaL 1.9.5 finds no assignment for the eight formulas "planes of P1 or P2 as registered, inward mask 0, 15, 240 or 255, all 66 pairs, V <= 60". The recoveries are PROVED-1 exact checks outside `verify_all`.
* **What may NOT be claimed**: a negative result, since no proof was produced or checked. Nothing about the other 400 / 430 surviving masks, other planes or offsets, the 175 reported types, or the existence of a 12-face S1 surface at genus <= 10. The encoder is one implementation, checked on controls only.
* **Hypotheses**: H-261212-01 stays open; its eight cases have only solver-level negatives.
* **Verdict**: family exhausted, UNSAT-SOLVER 8/8 @0.11 core-h, no hit. The eight formulas are parked for planning.
* **Next step**: none by the plan. The lead decides between the two parked reserves and a pause. Price note: the units took 2-149 s, and a 60 s cap, as proposed for reserve B in the cross-review, would have cut two of these eight.
* **Rows updated**: STATUS 3bs, DR12, DR18; ROADMAP done; H-261212-01, I-261212-01; experiment-log (2026-12-12).
