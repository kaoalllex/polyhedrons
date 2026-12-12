# E-261212-02: conclusion

* **Runs** (2026-12-12, laptop, plan and code at 48eef0e1, amendment 1 at f541464a: battery allowed by the owner). Stages `prepare`, `controls`, `target`, `audit`, each once, no repair. **82.2 of 1,800 core-s (0.023 core-h) and 45 s of 600 s wall**, including 15 core-s charged for software tests before the registration (`results/budget.jsonl`, a manifest per unit, `results/power.log`).
* **Selection** (`results/prepare/select_*`): archived orbit counts and eligible range reproduced. P1 masks 820 (rank 1 of 89, 80 eligible cells) and 22 (rank 45, 123 cells); P2 masks 407 (rank 1 of 98, 78 cells) and 24 (rank 49, 116 cells).
* **Library** (`results/prepare/library_*`): 6,480 and 6,044 clauses as registered, no literal renumbered. A second implementation confirms every clause (PROVED-1, conditional on the segment graph). The published and the archived V=64 solids satisfy all of them.
* **Controls** (`results/controls`): eight of eight PASS, both versions where registered. The forced timeout gave UNKNOWN, `unit cap`, no surviving child, summary `incomplete`.

| Planes, slot, mask | Cut rounds, baseline / enhanced | Unit wall, s | Solve only, s |
|---|---|---|---|
| P1 first, 820 | 0 / 0 | 1.37 / 1.38 | 0.019 / 0.025 |
| P1 median, 22 | 43 / 0 | 3.09 / 1.39 | 1.823 / 0.028 |
| P2 first, 407 | 0 / 0 | 1.30 / 1.39 | 0.019 / 0.025 |
| P2 median, 24 | 18 / 0 | 1.88 / 1.39 | 0.640 / 0.028 |

* **Outcome 1, search**: all eight units **UNSAT-SOLVER**, both versions agree on every case, no model, no cap. The four cases are parked for planning.
* **Outcome 2, method**: valid comparison, **gate missed**. Four enhanced completions (needed 4), 2 strict wins (needed 3), cost 13.03 against 7.64 core-s, ratio 1.71 (needed <= 0.75). This version of the library is parked by the registered rule.
* **Reading of outcome 2** (post hoc, does not change the gate). The cases were too easy to price the method. Library preparation (7.48 core-s) alone nearly equals the whole baseline, and about 1 s of every unit is start-up. Both losses are on cases the baseline closes in one call without any cut, where a library cannot help; the margins 0.01 and 0.09 s are within plausible noise, which was not measured. Where the baseline needed cuts, the library removed all 61 rounds. Whether it pays on hard masks such as P2/240 (149 s in E-261212-01) was not tested.
* **Prediction vs outcome**: controls pass (85%), held. A baseline unit capped (45%), did not happen. Gate met (45%), no. A hit (3%), no.
* **Exact verification**: no candidate, so no candidate-check. The six all-pairs controls PASS `verify_candidate.py --all-pairs`; the two partial ones are EMBEDDED and fail it, as required. `results/audit`: all eight base, augmented and full formula hashes rebuilt, all 1,229 live cuts separate their anchors.
* **What may be claimed** (UNSAT-SOLVER, planning only): CaDiCaL 1.9.5 finds no assignment for "planes of P1 with mask 820 or 22, of P2 with mask 407 or 24, all 66 pairs, V <= 60".
* **What may NOT be claimed**: a negative result (no proof). Nothing on the other 87 / 96 size-four or the 22 / 19 size-two orbits, other offsets or planes, or the existence of the target surface. No general statement that the library is slow or fast. On P1 and P2 every positive control sits at mask 15, so no known solid tests the encoder at a non-invariant mask there.
* **Hypotheses**: H-261212-03 stays open, its four cases have only solver-level negatives. H-261212-02 is weakened: its registered thresholds were missed on these inputs.
* **Verdict**: 4/4 cases UNSAT-SOLVER @0.023 core-h, no hit; cost gate missed (2 strict wins, 3 needed; ratio 1.71, 0.75 allowed).
* **Next step**: none by the plan, back to the lead. Price fact for that decision: these four non-invariant cases took the baseline 1.3-3.1 s each, against 2-149 s for the invariant ones.
* **Rows updated**: STATUS 3bt, DR12, DR18; ROADMAP done; H-261212-02, H-261212-03, I-261212-03, I-261212-04; experiment-log.
