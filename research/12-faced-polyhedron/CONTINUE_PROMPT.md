# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-25, night: item 1a is done, night 1 is ready)

* Open `lab/2026-12-25`. `main` holds everything up to PR #31; newer commits are local until the owner says push. `verify` runs on GitHub for a PR and for `main`, not for a push to a lab branch. The [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) is older than PR #30 (leave the release of 2026-11-01 as it is).
* **Item 1a is done**: control passed, no solid with 15 faces over the solid of the even rule ([amendment 1](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces)).
* **Next: item 1b, night 1**, started by the owner: `bash research/12-faced-polyhedron/overnight/launch.sh 1225-01 start 10` (13 rounds, amendment 2). In the morning run the same with `status`. First read the control inside the night (at least one walk with a solid for each control unit, 13 in all), then the walks per place; a line with a solid with 15 faces goes to `candidate-check`. If the night has not run, by day items 3, 2, 4.
* **Only the settings of the [final checks](reviews/2026-12-25-final-checks/README.md)**: without `BURN` every walk begins at the same planes, and `EXC=12` loses the known solids. The 3,350 types with 12 faces are in `reviews/2026-12-25-blocks/state/s12.txt` on the laptop, outside git.
* **Night 2** needs a valid control inside night 1, an amendment and the owner. Item 5 (Lean) comes after the nights.
* **Codex** (gpt-6-astra high) reads the one page [rotations](../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed (the owner starts it).
* **Low priority**: the scan with a threefold rotation and half-turns for 15 planes is about half done (state in the same folder `state/`).
* **Laptop**: at most seven cores while another session computes; agree on the load with it by message.
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is measured by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: the letter to fransys-code; checked proofs for the list with seven and eight faces; whether `PROTOCOL.md` §6 and §8b get the new core limits (they still say 10); the row "nine faces 0.28" of the credence table, older than the complete search.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md). The whole test suite runs on GitHub with every PR.
