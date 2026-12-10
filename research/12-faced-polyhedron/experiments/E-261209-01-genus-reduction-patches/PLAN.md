# E-261209-01: Genus reduction by connected patches on the P1/P2 arrangements

Pre-registration for week items 1 and 2 ([week plan](../../ROADMAP.md), [decision and evidence](../../reviews/strategy-review-2026-12-09-final.md)). Written before any compute of this experiment.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 1 R 2 (T + D = 4). J 2.
* **Question**: does one pure connected patch of 1-4 bounded cells (all added or all removed) on one of four genus-11 seeds give an embedded cubic all-pairs 12-face surface of genus at most 10?
* **Hypotheses moved**: H-261209-01. A verified hit supports it; a complete controlled miss settles only this finite family; a cap, checker error or failed control leaves it unresolved.
* **H1 / H0**: H1, some patch gives genus <= 10 with all 66 pairs. H0, none does. Neither is given a credence.
* **Why**: for cubic F=12, E = 30 + 6g (PROVED-1), so genus 11 -> 10 removes six net edge intervals. A connected closed-ball cell C changes the genus by chi(S cap C) - chi(C) (PROVED-1, review D:69), so an annular attachment can lower it by one.
* **Seeds**: the published P1 and P2 solids (fransys-code, commit 6f45447a02a507fc4e6eed9f16e15f21877fcb28, CC BY 4.0; SHA-256 of the original bytes pinned in the review) and their D2-invariant partners (P1 minus 8 cells, P2 plus 8 cells; the nesting recovered by the +-8-cell orbit scan).
* **Stage 1 (registration, prep session)**: store the pinned sources with attribution, convert once, register both all-pairs PASS records (64, 96, 12, -20) in `verify_all.py`. Planted selection of each parent in the repository's CP-SAT model (`best_solid`, E = 96, cells fixed): accepted at 4 and 5 edge runs per pair, rejected (INFEASIBLE) at 3. Inside-cell nesting (README line 40 direction) recorded with its open question.
* **Stage 2 (patches)**: on the four seeds, with the exact `pilot.arrangement`, inside cells by rational ray parity, enumerate every distinct facet-connected set of 1-4 bounded cells wholly added (outside cells) or wholly removed (inside cells), built by extending singletons with one adjacent same-side cell (PROVED-1, price.py). Each patch: `extract_links`, exact `ladder_exact.verify` with all pairs. Record chi(S cap C), chi(C), the predicted delta-g and the independent boundary recount for every valid patch.
* **Controls**: positive (must hold): each seed itself is all-pairs PASS; the 4 removals and 4 additions of D2-invariant neutral moves per arrangement give embedded all-pairs genus 11 with delta-g = 0 and prediction = recount. Negative: planted solid at 3 runs is rejected; on the eight-face genus-three controls (Mizhaev Theorem 1, CLAIMED, cubic 8-face genus 3 -> genus 2) the same enumerator gives zero all-pairs genus-2 hits. A failed control stops the run.
* **Pilot**: shard 0 on one seed before the full job; it must reproduce the 8 neutral moves and the 2,989-patch count of the P1 seed (review price.py, NUMERICAL).
* **Pilot gate**: the binding limit is the 10 min wall. Per-patch time about 0.01-0.015 s (NUMERICAL); the full job must project to <= 0.25 core-h, else stop and ask the lead.
* **Predictions** (planning, not credences): neutral moves reproduce delta-g = 0 for all eight (about 70%); at least one patch changes the genus but not to <= 10 (about 60%); a verified genus <= 10 hit (about 15%).
* **Grid**: patch size 1, 2, 3, 4 and sign (add or remove) per seed; one setting each, no free parameter. Totals are recorded per seed, sign and size.
* **Budget**: owner job permission pending (8 cores, <= 10 min wall, <= 0.25 core-h), laptop, 8 shards (`matrix.json`), split by patch. Stage 1 is a few seconds of CP-SAT.
* **Power statement**: covers only pure connected changes of <= 4 cells of these four selections. It does not cover other arrangements, mixed add-and-remove patches, larger patches, 8-plane deletions or the free-cell search.
* **Proofs**: none. No UNSAT claim is made; INFEASIBLE of the planted control at 3 runs is `UNSAT-SOLVER` and only a control.
* **Counter calibration**: no float diagnostic enters a verdict; all checks are exact rational (`ladder_exact`).
* **Scenario move**: none of S0 (A / B / C) credences; a hit improves the S1 genus bound only. Genus 6 would also need `--target S0`.
* **Outcomes**:
  * hit: candidate-check, `verify_candidate.py FILE --all-pairs` PASS, F = 12, all 66 multiplicities, cubic counts, E <= 90 (g = 6 also `--target S0`). Process one parent at a time; on a first-parent hit freeze the patch type and prediction before testing the other; a last-parent hit needs a fresh second case before claiming transfer.
  * complete controlled miss: this four-seed pure-patch search is parked and the pause resumes.
  * cap, missing shard or unexpected checker error: coverage unresolved, no negative statement.
  * failed control: stop, name the control.
* **Follow-up tree**: none without the lead. Eight-plane deletions, free-C2 (8, 4), S0 and O5 stay parked.
* **Stop rule**: failed control, cap, first verified hit, or exhaustion of the four seeds.
* **STATUS / ROADMAP changes**: hit -> new EXACT S1 witness and handover to the lead; miss -> row done and parked, genus-11 witnesses recorded (CLAIMED for the 175-type scope); failure -> row stays open with the failing control.

## Amendments

### 2026-12-09, stage 1 done (no plan change)
* Sources in `literature/fransys-face-neighborly-polyhedra/` (hashes match the pins), converted by `import_p1p2.py` into `witnesses/external_s1_g11/`. Both pass `verify_candidate.py --all-pairs`, (64, 96, 12, -20); `verify_all.py --quick` ALL PASS.
* `controls.py`: P1 (82 cells) and P2 (70 cells) accepted at 4 and 5 runs per pair, INFEASIBLE at 3 (UNSAT-SOLVER, control only). Wall under 1 s each.
* `nesting.py`: removing 8 inside cells of P1 gives a genus-11 all-pairs solid with face sizes 13/15/20 (P2 type), 338 scans; adding 8 cells to P2 gives 14/15/19 (P1 type), 253 scans. P2-type lies inside P1-type. The README line 40 question stays open.

### 2026-12-10, stage 2 done (two deviations)
* Code: `patches.py` (enumerator, Euler prediction, `gate`, `rv`); `nesting.py` split into `solid`, `setup`, `scan` with unchanged output (both JSON files reproduced byte for byte).
* The negative control uses the Roest-Vigh eight-face genus-3 solid (`code/control_rost_vigh.py` data), not Mizhaev's; it shows 0 genus-2 hits. The pilot ran both P1-arrangement seeds in one process, not shard 0 of the full job.
