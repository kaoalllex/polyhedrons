# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-25, evening: the cross-review of the strategy draft is written; the final version is next)

* Open `lab/2026-12-25`, made from `main` after PR #30 (owner: the final version of the strategy and the work after it go here). Nothing is running. Everything before is in `main`; new commits are local until the owner says push. `verify` runs on GitHub for a PR and for `main`, not for a push to a lab branch. The [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) is older than PR #30 (leave the release of 2026-11-01 as it is).
* **Next: step 3 of the strategy cycle (item 16), the final version** by the rules of the skill `strategy-review`: judge the [cross-review](reviews/strategy-review-2026-12-25-cross.md) of the [draft](reviews/strategy-review-2026-12-25.md) point by point, agree it with the owner, then change `STRATEGY.md` (O1), `ROADMAP.md` (week plan) and `STATUS.md`. The owner said yes to O1 to O4. The reviewer was the model of the draft (Claude Opus 5.6) in a new session, so its weight lies on its runs.
* **What the cross-review changes**: the search for 15 faces must be repaired before a night (deep walks beside short ones, `EXC=12` loses nearly all known types with 12 faces, a control with exactly the settings of the night); first candidate is the even rule with 12 faces and a beam. The night for 15 (O2) needs its PLAN after that. Lean (O3) after the nights. Push, PR and merge wait for the owner's yes.
* **Into the week plan, by the owner's word**: Codex (gpt-6-astra high) reads the one page [rotations](../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed.
* **Not any more**: the search for 15 "beside it" with the old command of the blocks page; it belongs into the PLAN.
* **Low priority**: the scan with a threefold rotation and half-turns for 15 planes is about half done (state in `reviews/2026-12-25-blocks/state/` on the laptop, outside git).
* **Laptop**: at most half of the cores (seven) while another session computes; agree on the load with it by message.
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is measured by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: the letter to fransys-code, checked proofs for the list with seven and eight faces.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md). The whole test suite runs on GitHub with every PR.
