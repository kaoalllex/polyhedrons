# E-261226-01: conclusion

* **Result**: no solid with 13 or 15 faces. In none of the 30 known solids with 11 faces did a thin plate take two more sheets. NUMERICAL, no exclusion.
* **Runs**: 2026-12-26, laptop, 8 shards, commit 7b3e9733, 8.2 core-hours in the manifests. 104 units from 12:55 to 13:52, the last 8 after a second start from 15:01 to 15:06. All 112 units ended, none lost ([records](results/)).

| Phase | Types of planes | With a solid | For each starting solid: least, mean |
|---|---|---|---|
| control-10, 8 to 10 faces | 566,580 | 64 (20 needed) | 42,252, 47,215 |
| target-13, 11 to 13 | 2,159,577 | 0 | 70,507, 71,985 |
| control-12, 8 to 12 | 188,832 | 20 (4 needed) | 14,999, 15,736 |
| target-15, 11 to 15 | 328,084 | 0 | 10,768, 10,936 |

* **Controls**: both passed. Exact verification: all 84 control solids pass both exact checks (V 40, genus 6 and V 60, genus 10). There was no line with 13 or 15 faces to check.
* **Prediction vs outcome**: controls pass (90 %), yes; at least 250,000 types to 15 (75 %), yes; a solid with 15 (6 %) or 13 faces (3 %), no.
* **The rate depends on the start** (seen afterwards): 6 of the 12 starting types gave all 64 hits to 10 faces, the other six none in about 49,000 types each. To 12 faces 7 of 12 gave hits. So "one starting solid that works" is the right unit, and some may never work.
* **Power for 15** (CONJECTURE: a start that works has the mean rate of control-12, 1 in 9,400): one such start among the 30 is found with probability 0.68, one of three with 0.97; at a tenth of the rate 0.11 and 0.29.
* **Power for 13**: above 0.99 at the mean rate of control-10, 0.55 at a tenth. **This number is weak**: every control solid adds 2n vertices (24 to 40), and from 11 to 13 faces this step is impossible by [parity](../../../../proofs/parity.md). The control shows that the program works, not how often a step with another number of vertices occurs; it never occurred in the 64 hits. For 15 faces the step of the rule is allowed.
* **What may be claimed**: the table, with its label and settings.
* **What may NOT be claimed**: that 13 or 15 faces do not exist, or that these 30 solids cannot grow. Not covered: other plates, changed thick cells, 15 faces without a half-turn, new sheets far from the direction of b, solids with 11 faces of other types.
* **Verdict**: LOW-YIELD@8.2 core-h. One thin plate to 13 faces is closed for planning, as registered. Two thin plates to 15 stay open and weaker.
* **Next step**: none by itself. The owner decides whether 15 faces get a night with more units; advice: leave it to the strategy review, after night 2 of [E-261225-01](../E-261225-01-beam-on-twelve-faces/PLAN.md#3-night-2-2026-12-26-prepared).
* **Rows updated**: STATUS 3ck and DR20, ROADMAP, H-261222-01, H-261223-02, I-261226-01, I-261225-02, experiment-log (2026-12-26).
