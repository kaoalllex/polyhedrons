# E-261222-02: 15 pairwise adjacent faces by merging, and new 16-face families

Pre-registration. Before this commit only the 8 to 7 face control ran, as a software test.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2 (T + D = 4), J 2, exploit.
* **Question**: does joint annealing from merged 16-face solids reach a closed polyhedron with 15 pairwise adjacent faces, and are there 16-face solids outside the known family of 112?
* **Hypotheses moved**: H-261222-01 (15 faces), H-261222-02 (a second 16-face family). Only a verified solid moves them.
* **H1 / H0**: such solids exist and lie within reach of this search / they do not.
* **Why**: merging took 12 to 11 faces at 2 hits in 2.6e9 steps against 3 in 4.1e10 from random starts. All 2688 start states at 15 come from one family of very thin solids, so new 16-face families are also new start states.
* **What is different from the smoke test of the review** (8 s, best energy 5.8): its pool kept states up to energy 3.3 only, so it stayed empty and every run began anew. Here the limit is 9.9 at 15 faces.
* **Method**: `an19.cpp` and `merge_seeds.py` of the review folder, unchanged, hashes in `summary.json`. Target S1, genus free. Energy per symmetry orbit: 1 per missing pair, 1.6 per extra face piece or hole, 1 per bad vertex; 0 is a solid. A **near-miss** is a run whose best energy is at most 1.6 (one orbit missing or one extra piece), NUMERICAL.

## Stage 1: pilot (at most 10 min wall, 8 cores, owner's permission of 2026-12-22)

Eight processes of 500 s, one core each, `nice -n 5`. After an engine stop the lane goes on with the next seed and the lost time is counted.

| Process | Starts | Setting |
|---|---|---|
| 15-merge-short | merged | T 0.25 to 0.35, 3e5 steps per run |
| 15-merge-hot | merged | T 0.35 to 0.5, 1e6 steps |
| 15-merge-cold | merged, ten times smaller kick | T 0.2 to 0.3, 1e6 steps |
| 15-random | random | cooling 0.5 to 0.35 in 3e6 steps, restarts at T 0.3 to 0.45, 1e6 steps |
| 15-two-lines | random, 8 + 7 planes near two lines, box 0.3 | as 15-random |
| 11-merge-a, -b | merged 12-face solids of this run | as 15-merge-short, pool limit 3.3 (the recorded setting) |
| 16-two-lines | random, box 0.3 | the setting of the known hit, new seed |

* **Positive control**: 8 to 7 faces by merging gives at least 100 solids in 5 s, and one of them passes `verify_candidate.py --all-pairs` and `verify_s1_cells.py`.
* **Negative control**: the same solid without one cell and a saved 11-face near-miss must both be rejected.
* **Live controls**: each 11-face process gives at least 250 near-misses per core-hour (random starts gave about 6,300). The 16-face process gives 1,000 to 4,000 (recorded: 2,000); outside that range the engine or the setting differs and the night waits for a diagnosis.
* **Failure of any control**: no night; diagnose first.

**Gate for night 1.** Let r be the largest near-miss rate per core-hour over the five settings at 15 faces.

| Outcome | Night 1, ten processes |
|---|---|
| r >= 250 | five on 15 at the best setting, four on 16, one on 11 |
| r < 250 | two on 15 at the best setting, seven on 16, one on 11 |

Why 250: the logs hold one hit per 11,700 near-misses at 11 faces (3 hits) and one per 5,600 at 16 faces near two lines (1 hit). With one hit per 10,000, five processes need 250 per core-hour for one expected hit in 8 h. A passed gate promises nothing: at 10 faces 79,000 near-misses gave no hit. With r = 0 at every setting the best setting is the one with the lowest best energy, then the larger number of runs there.

## Stage 2: two nights of 8 h, launched by the owner

* **Night 1**: shares by the gate. 16 faces: `D2 g,g,g,g` near two lines, boxes 0.3 and 0.1, both schedules of batch 11. 11 faces: merged starts, the live control. Units, resume and stop in the night mode of `run.sh`, added by an amendment.
* **Night 2**: merged starts from every 16-face family known by then. If night 1 gives no second family and r < 250, there is no second night on 15 without the owner.
* **Morning**: exact check of every hit, walk of 40 s from each 16-face hit, comparison of its face maps with the 112.

## Decisions

* **Hit at 15 or a new 16-face map**: exact check, then the skill `candidate-check` before anyone calls it a result. The search goes on, since more hits show families.
* **No hit at 11 in a night** (expected about 40): the night is invalid. **No hit at 16 in two nights**: withdraw the rate of one hit per 2.8 core-hours.
* **No 15 after two nights**: park the direct search for 15 with the measured bound on steps and near-misses. Never an exclusion.
* **Engine stops above 20% of the time of a process**: that process is invalid.
* **Predictions**: r >= 250 (15%), else the smaller share; some run at 15 ends at 2.6 or lower (50%); the best merged setting ends lower than both other starts at 15 (60%), which decides the starts of the night; at least one 11-face hit in the pilot (75%); a 15-face solid in two nights (6%).
* **Power statement**: five processes make about 1.1e11 steps at 15 faces in 8 h. If 16 to 15 is harder than 12 to 11 by the factor between the rates at 16 and 12 faces (about 2,800), one hit costs 3.7e12 steps, so two nights find one with about 6%. This rests on three hits and may be wrong by more than ten times. At 16 faces seven processes expect about 20 hits at the recorded rate, which rests on one hit.
* **Grid**: three merged settings and three kinds of start at 15; the night uses the best.
* **Budget**: pilot at most 1.4 core-hours; nights 2 x 80 core-hours; laptop on AC, `caffeinate -dimsu`.
* **Proofs**: none, no negative claim. **Counter calibration**: the near-miss counter is checked on 11 and 16 faces, where hits exist, and on 10 faces, where many near-misses gave none.
* **Scenario move**: none for S0 (A / B / C).
* **Follow-up tree**: new 16-face family: walk, shape limit, merged starts for 15. Hit at 15: walk, shape limit, registration.
* **Stop rule**: failed control, or the time caps. **STATUS / ROADMAP**: new STATUS section, row and week item updated.

## Amendments

### 1. Pilot result and night 1 (2026-12-22, before the night)

* **Pilot** (b3a1d81c, 533 s wall, 1.19 core-hours, [table](results/pilot/pilot.log)): all controls as expected. Live controls inside their ranges: about 11,000 near-misses per core-hour at 11 faces, 1,385 at 16. No engine stop. One 11-face solid, a known map, passes both exact checks.
* **15 faces**: no near-miss in 1.55e9 steps (NUMERICAL). Merged starts end at energy 2.6 (194 of 926 runs at the short setting), random starts at 3.2.
* **Gate**: r = 0, so night 1 runs seven processes on 16, two on 15 (setting 15-merge-short) and one on 11.
* **Predictions**: r >= 250 (15%) no; 2.6 or lower at 15 (50%) yes; merged below both other starts (60%) yes; a hit at 11 (75%) yes.
* **Power at 15 for night 1**: 3.2e10 steps, about 1% by the estimate above. The night is for new 16-face families.
* **Night 1** ([units](night1.json), [runner](night.py)): 240 units of 20 min, ten at a time, 80 core-hours, seeds from 100000. The four settings at 16 faces rotate, 14 core-hours each. Starts at 11 come from the 79 twelve-face solids of the pilot.
* **Hits**: both exact checks at once, then comparison with the 112 and 10 [known face maps](known_maps.json). A new map is saved in `results/solids/`.
* **Stop and restart**: `stop` ends the engines within seconds and records what they did; the next `start` runs only the time that is left. `kill` repeats the units in flight and loses no solid.
* **Invalid night**: no solid at 11 (about 35 expected: 3 hits in 4.4e9 merged steps so far). Engine stops above 20% of the time of a setting: that setting only.
