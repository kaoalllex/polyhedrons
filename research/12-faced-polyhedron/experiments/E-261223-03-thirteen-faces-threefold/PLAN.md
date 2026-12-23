# E-261223-03: 13 pairwise adjacent faces with a rotation by 120 degrees

Pre-registration, written before any run of this experiment.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4), J 2, explore.
* **Question**: does joint annealing of planes and cells from random starts reach a closed polyhedron with 13 pairwise adjacent faces (SPEC S1, genus free) that has a rotation by 120 degrees?
* **Hypotheses moved**: H-261223-02 (13 faces). Only a verified solid moves it up. A night without one lowers the credence a little and excludes nothing.
* **H1 / H0**: such solids exist within reach of this search / they do not.
* **Why 13**: solids are known for every even n >= 8 and for 7 and 11; 13 is the next odd number, and it decides whether 11 is an exception. Growing 13 from known solids by formulas failed (E-261223-02).
* **Why this symmetry**: 13 = 4 x 3 + 1, four free orbits and one plane across the axis, as many free planes as in the solids with 16 faces (four orbits of four). With a half-turn 13 needs six free pairs, and n = 1 (mod 4) with a half-turn is suspicious: some swapped pair must share an even
  number of edges (parity notes, Lemma 2), nine faces have no half-turn at all (FD14), and no solid with 10 or 14 faces and a half-turn is known.
* **Earlier runs of this class**: 2,459 annealing runs (1.6e9 steps, 0.39 core-hours, 726 near-misses, no solid) and two runs of the one-formula program, open after 12 min (E-261223-01). 11 and 16 faces needed 5,600 to 11,700 near-misses per solid, so this says nothing. Here: about a hundred times more annealing.
* **Method**: runner `night.py` of E-261222-02, engine `an19.cpp`, unchanged. Cooling 0.5 to 0.4 in 1e6 steps from random starts, restarts from good states at 0.35 to 0.48 in 3e5 steps. Energy and near-miss (best energy at most 1.6) as in E-261222-02. Units of 20 min, eight at a time: [night1.json](night1.json) is the pilot (2 blocks, seeds from 100000); the night is the same list with 24 blocks (`night2.json`, seeds from 200000), added after the pilot.

| Faces | Group and plane orbits | Processes of 8 | Purpose |
|---|---|---|---|
| 13 | C3, four free orbits and one plane across the axis | 5 | the question |
| 13 | C2, six swapped pairs and one plane across the axis | 1 | rate of near-misses in the suspicious class |
| 12 | C3, four free orbits | 1 | does a solid with a threefold rotation exist at all from eight faces on? None is known |
| 11 | C2, merged 12-face solids | 1 | live control |

* **Positive control**: the lane with 11 faces gave 28 verified solids in 8 core-hours in night 1; at least one here in the 40 min of the pilot (2.3 expected), at least 10 in the night. **Negative control**: the runner rejects a planted near-miss (test of E-261222-02).
* **No positive control for C3 itself**: we know no solid with eight or more faces and such a rotation. Instead the best near-misses with 13 faces and C3, rebuilt in exact arithmetic, must show exactly the defects that the engine counts, and planes that the rotation permutes (up to the rounding at 1e-12).
* **Counter calibration**: near-misses are no evidence: 79,000 of them at 10 faces with a half-turn came with no solid.
* **Pilot**: 40 min on 8 cores, in the session, through the launcher; it ends by itself.

## Decisions

* **After the pilot**: at least 500 near-misses per core-hour at 13 faces with C3 (recorded: 1,860) and a valid control: the night goes to the owner as it is. Below 500: diagnose or drop. A solid: stop, both exact checks, skill `candidate-check`, tell the owner at once.
* **After the night, no solid**: with at least 50,000 near-misses in the C3 lane this class is parked with the measured bound, never excluded. Fewer than 10 solids at 11 faces: the night is not valid.
* **A solid with 12 faces and C3**: a new family; family walk (40 s) and registration, and three times more weight for C3 at 13 and 15.
* **Engine stops above 20 % of the time of a setting**: that setting is not valid.
* **Predictions**: P1 the control passes in the pilot (0.9). P2 at least 500 near-misses per core-hour at 13 faces with C3 (0.9). P3 a solid with 13 faces in the pilot (0.03), in the night (0.08). P4 a solid with 12 faces and C3 in the night (0.1).
* **Power statement**: if solids are as frequent per near-miss as at 11 and 16 faces, the night gives about 6 to 13 of them at 13 faces and C3. Solids without this symmetry cannot be found.
* **Budget**: 5.3 core-hours in the session, 64 in one owner night, laptop on AC power. **Proofs**: none, no negative claim. **Scenario move**: none for S0 (A / B / C).
* **Follow-up tree**: a solid with 13 faces: 15 faces from merging and with C3 (five orbits). None: 13 faces without symmetry, merged from the 14-face solids of the rule, needs its own plan.
* **Stop rule**: a verified solid with 13 faces; units done; or the owner's `stop`. **STATUS / ROADMAP**: new STATUS section, row and week item updated.

## Amendments

1. 2026-12-23, 08:06, while the pilot runs and before its first record (due 08:21): **a stricter rule for the night.** [energies.py](energies.py) tabulates the best energies of all recorded runs. The number of near-misses up to 1.6 predicts little: the half-turn and the
   rotation by 120 degrees at nine faces, both excluded by now (FD14), have 17,427 and 6,770 of them. States at energy 1.0 (one orbit of missing pairs or of bad vertices, all else right) say more. Every class with a symmetry that gave solids shows them (except the three half-turns at 8 faces,
   where every run ends in a solid), with one solid per 1,000 (11 faces, merged) to 8,000 (16 faces) such states. Those two excluded classes never show them, nor does C3 at 10, 12 and 13 faces so far. They are no proof of a solid: D3 at nine faces (excluded) has 1,430, C2 at ten faces 30,186.
   * New rule: a night is proposed only for a class with 13 faces that shows energy 1.0 in the pilot. With none, the night would give fewer than 0.04 solids at the best known rate (95 % bound), so none is proposed.
   * Prediction P5: energy 1.0 appears in the lane C3 (0.25), in the lane C2 (0.3).
2. 2026-12-23, 08:25, first block read (11 faces: 2 solids; 13 faces with C3: 60 runs reach energy 1.0, two near-misses are clean: closed, embedded, genus 11, 75 of 78 pairs adjacent, exact). **Stage 2, formulas around near-misses** (exploratory, 2 cores, 15 min):
   keep the signs of all determinants of four planes except the K orbits closest to zero, leave all cells free, keep the rotation, and ask the formula program (`anygroup.cpp` of E-261223-01) for a solid. Control: near-misses with 11 faces from the live lane, same K.
   * Predictions: P6 the control turns at least one of 20 near-misses into a solid (0.5). P7 a solid from the two near-misses with 13 faces (0.05). An UNSAT holds for one near-miss and one K only.
3. 2026-12-23, 08:31, **control of stage 2 passed** (P6 yes): with K = 60 one of 16 near-misses with 11 faces has solutions (20 s each on one core), 108 of them; most become planes, and the first 12 of these pass the exact check (11 faces, genus 8, all 55 pairs).
   So the second block of the pilot is stopped after half of its time, its records count, and the eight cores go to stage 2: all saved states with 13 faces and C3 (energy up to 3.3), K = 60, at most 60 s each, until 08:41. A solid: both exact checks, then `candidate-check`.
4. 2026-12-23, 11:00, **stage 3: annealing and formulas in turn** ([alternate.py](alternate.py), units in [night3.json](night3.json), started by `launch.sh` as before). One turn: the engine starts from new random planes with an empty pool, runs for a fixed time and saves the best state of the second
   half of every run with energy at most 1.6 (new option `EVERY` of `an19.cpp`; without it the engine does the same as before). Every such state gets one formula with K free orbits; solutions become planes (`real_sym.py`, repaired for solids without rotation) and pass both exact checks.
   This is the fourth amendment; the limit of two is exceeded because the owner's hand-over names this stage as the next step.
   * **Sizing** (exploratory, not a control; [log](results/stage3-sizing.log)): on the same 140 states with 8 faces and no symmetry K = 8, 16, 24, 32 solve 1, 1, 5, 12, for 0.1 to 2.3 s each. At 11 faces from merged starts K = 24 solves 4 of 1,024 states (0.9 s each), K = 40 none of 300 (3.7 s each). So many formulas with small K beat a few with K = 60; K = 32 at 13 faces is a guess between.
   * **Review before the run**: Codex, gpt-6.3-astra, effort high ([report](reviewer/report.md)). Taken over: the unit of the statistics is a turn, not a state; at 11 faces the pilot can show only a very large gain; a rung with frequent solids is needed.
   * **Run**, 8 processes for 25 min, 3.3 core-hours, new seeds from 300000:

| Faces | Symmetry | K | Turn | Processes | Purpose |
|---|---|---|---|---|---|
| 8 | none | 32 | 15 s | 1 | control with frequent solids |
| 10 | none | 32 | 120 s | 1 | solids exist (FD13); a random search without symmetry was never tried here, with a half-turn 91,641 annealing runs gave none |
| 11 | half-turn | 24 | 60 s | 3 | control; annealing alone: 3 solids in 333 core-minutes |
| 13 | 120 degrees | 32 | 480 s | 3 | the question |

   * **Control passes** if at 8 faces at least 8 turns give a solid by formula, and these turns are at least three times as frequent per core-minute of formulas as turns with a solid from annealing per core-minute of annealing. Negative control: every solution goes through both exact checks; a planted
     state that needs K = 22 stays unsolved at K = 21 (done). At 11 faces four independent turns in 75 core-minutes would show a gain over annealing alone at the 5 % level (exact test); fewer decide nothing.
   * **Decision**: control passed and at least five states per core-minute at 13 faces: `night4.json` goes to the owner. Control failed: no night with this program. A new solid with 13 faces: stop, `candidate-check`, tell the owner at once.
   * **Predictions**: P8 control passed (0.9). P9 a solid by formula at 11 faces (0.6), at 10 faces (0.15), at 13 faces (0.02). An unsolved state says nothing about 13 faces.
