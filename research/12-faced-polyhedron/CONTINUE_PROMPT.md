# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-22, paused by the owner; new target approved)

* Open `lab/2026-12-12` (not pushed). No job in flight. Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* Decided by the owner ([record](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22)): the spectrum problem as target, both solids public in the repository and the viewer, two nights on 15 to 20 faces, one on 9 to 11, the note postponed.
* **Start with item 1, publish.** The approval covers the push of this branch, the PR into `main`, the merge when `verify` is green and the new branch `lab/2026-12-22`. Then look at `#lab_s1_11_genus8` and `#lab_s1_16_genus21` on the live page.
* **Then item 2, 15 faces.** Merge two swapped faces of a 16-face solid: 2688 start states are ready, the run is not done. [Commands](reviews/2026-12-22-joint-annealing/README.md), [numbers](reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log). First the PLAN and the 10-minute pilot, then the nights.
* Nights: prepare them with `experiment-start` and `overnight-run-script`; the owner starts them with `overnight/launch.sh`. Prepare E-261222-02 and E-261222-03 in one session.
* Known limits: a clearly thicker 16-face solid needs another family; 19 and 20 faces look out of reach with the present settings.
* Verified on 2026-12-22 after the last code change: `verify_all.py --quick`. No need to repeat it before the PR.
* Not done: Codex cross-review, human review of the solids, `SPEC.md` and idea files (item 5), full `verify_all.py`.
* For the lead: may the unused share of 19 and 20 faces go to 15 and 16 (the plan assumes yes)? Are the credences of the review adopted?
