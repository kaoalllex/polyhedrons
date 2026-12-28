# E-261226-01: four sheets in the thin plates of the solids with 11 faces

Follow-up of item 3 of the [week plan](../../ROADMAP-archive.md#week-plan-15-faces-by-gluing-2026-12-25). Words, planes and measured rates: [why the beam fits](../../reviews/2026-12-26-why-the-beam-fits/README.md).
Before this commit, with other seeds: 4,387 types of planes to 15 faces without a solid (price runs), and the control rates of that page.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, exploit.
* **Question**: does a solid with 11 faces stay a solid when both thin plates (b, 0') and (d, 0) get two more sheets, as the rule goes from (2, 2, 2, 2) to (2, 2, 4, 4)?
* **Hypotheses moved**: H-261222-01 (15 faces). Only a verified solid moves it.
* **H1 / H0**: for at least one of the 30 known solids such sheets exist / for none.
* **What is different from [E-261223-05](../E-261223-05-growth-from-plates/CONCLUSION.md)** (closed for planning): that run took one solid and new sheets that lie like the old ones. Here all 30 solids, new sheets with lines of their own, a complete search of the thin layers in 0.07 s, and a blind control with a known rate.
* **Target**: SPEC S1 at n = 15, genus free, with a half-turn. Counter: a *solid* is an output of the search that passes both exact checks (`verify_candidate.py --all-pairs`, `verify_s1_cells.py`).
* **Method**: [`grow.cpp`](../../reviews/2026-12-26-why-the-beam-fits/grow.cpp) with `2 6`: two new sheets near 0', in the direction of b, every coordinate changed by a random factor exp(normal), distance 0.001 to 0.3 of the plate; their images near 0. All cells outside the thin layers keep their colour.

| Phase | Start | Units | Seeds |
|---|---|---|---|
| control | the eight inner planes of the 12 types, to 12 faces | 8 of 60 s | 1001 to 1008 |
| target | the 30 solids with 11 faces, to 15 faces | 72 of 300 s | 2001 to 2072 |

* **Positive control**: at least 4 types of planes with a solid with 12 faces in the 8 units (about 14 expected), and all of them pass both exact checks. Otherwise the run is not valid.
* **Negative control**: `run.sh test` before the start: 39 known solids are accepted, the same 39 without one cell are refused, and both programs run clean with `SAN=1`.
* **Predictions**: control passes (90 %); at least 250,000 types to 15 faces (75 %); a solid with 15 faces (6 %).
* **Budget**: 46 min wall on 8 cores, 6.2 core-hours, AC power, `caffeinate -dimsu`. Started with `overnight/launch.sh 1226-01 start 8` after a one-line permission of the owner.
* **Power** (CONJECTURE: the rate to 15 faces is the rate of the control, 4 in 54,541): about 11,000 types for each starting solid find a single one that works with probability 0.55, one of three with 0.91. At a tenth of this rate 0.08 and 0.22.
* **Not covered**: other plates, solids without a half-turn, thick cells that change, new sheets far from the direction of b.
* **Proofs**: none, no negative claim. **Counter calibration**: the only float decision is the sign of a determinant; every solid is checked exactly.
* **Scenario move**: none for S0 (A / B / C).
* **Outcomes**:
  * a solid with 15 faces passes both checks: no new unit starts; skill `candidate-check`, tell the owner;
  * a line with 15 faces that fails: looked at by hand, first as a fault of the checker;
  * no solid, valid control: no exclusion; the owner decides about a night with the same command and more units;
  * failed control: nothing is said about 15 faces.
* **Stop rule**: a verified solid or the 80 units. A unit without an end 10 min after its time is counted as lost.

## Amendments

### 1. The same step to 13 faces (2026-12-26, before the run)

* `grow.cpp` has a mode without the half-turn (`-DFREE`): only the thin plate (b, 0') gets two sheets, so 11 becomes 13 faces as 8 becomes 10 in the rule. It costs 3 ms per type of planes. Hypothesis: H-261223-02 (13 faces).
* **What is different from E-261223-05**: that run gave no solution for ten planes of four solids, with new sheets that lie like the old ones. Here all 30 solids and sheets with lines of their own.
* **Phases**, before the ones above: control-10, the eight inner planes to 10 faces, 8 units of 30 s, seeds 3001 to 3008; target-13, the 30 solids to 13 faces, 24 units of 300 s, seeds 4001 to 4024. The units of the plan are now called control-12 and target-15.
* **Control**: at least 20 types with a solid with 10 faces (about 65 expected from 8 in 71,568), all pass both exact checks.
* **Price runs before this commit**: 9,058 types to 13 faces at the thin plate and 12,522 at a thick one, no solid. The thick plates also failed in the controls inside 11 faces (0 of 76,149 to 10 faces), so they are left out.
* **Power** (CONJECTURE as above): about 70,000 types for each starting solid; one that works is found with probability above 0.99, at a tenth of the rate with 0.54.
* **Prediction**: a solid with 13 faces, 3 %. A step that adds 2n vertices, as in the rule, is impossible here by [parity](../../../../proofs/parity.md); another number of vertices is not excluded.
* **Outcomes**: a solid stops the run, `candidate-check`. None: no exclusion, but this way to 13 is then closed for planning.
* **Budget**: 62 min on 8 cores for all phases, 8.2 core-hours.
* **Start**: by the owner, alone or as a queue with night 2 of E-261225-01 (`launch.sh 1226-01 1225-01 start 8`, about 8.7 h). The queue was started and killed after 14 s as a test, no unit ended.
