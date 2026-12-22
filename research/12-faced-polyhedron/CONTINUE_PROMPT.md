# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-22, both solids published; pilot at 15 faces)

* Open `lab/2026-12-22` (from `main` after PR #20, not pushed). Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* Decided by the owner ([record](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22)): the spectrum problem as target, both solids public in the repository and the viewer, two nights on 15 to 20 faces, one on 9 to 11, the note postponed.
* **Item 1 is done**: both solids are live, the viewer lists our models first (rule in `witnesses/README.md`).
* **Item 2, 15 faces, is open**: [PLAN](experiments/E-261222-02-fifteen-faces-by-merging/PLAN.md) committed, the pilot (`bash run.sh pilot`, owner's yes given) sets the shares of night 1. Then write the night mode of `run.sh` and test start, status, stop.
* Nights: prepare them with `experiment-start` and `overnight-run-script`; the owner starts them with `overnight/launch.sh`. Prepare E-261222-02 and E-261222-03 in one session.
* Known limits: a clearly thicker 16-face solid needs another family; 19 and 20 faces look out of reach with the present settings.
* Verified on 2026-12-22 after the last code change: `verify_all.py --quick`. No need to repeat it before the PR.
* Not done: Codex cross-review, human review of the solids, `SPEC.md` and idea files (item 5), full `verify_all.py`.
* For the lead: may the unused share of 19 and 20 faces go to 15 and 16 (the plan assumes yes)? Are the credences of the review adopted?
