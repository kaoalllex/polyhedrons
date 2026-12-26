# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-26: night 1 is read, night 2 and a run of one hour are ready)

* Open `lab/2026-12-25`. `main` holds everything up to PR #31; newer commits are local until the owner says push. `verify` runs on GitHub for a PR and for `main`, not for a push to a lab branch. The [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) is older than PR #30 (leave the release of 2026-11-01 as it is).
* **Night 1 is done**: valid control, no solid with 15 faces, no exclusion ([conclusion](experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md)).
* **Night 2 is ready**, started by the owner: `bash research/12-faced-polyhedron/overnight/launch.sh 1225-01 start 8` (7.6 h on 8 cores, [amendment 3](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#3-night-2-2026-12-26-prepared)). In the morning the same with `status`: at least 12 control walks with a solid in the row `night2-control`, then the walks per place; a line with 15 faces goes to `candidate-check`. After an empty night this form is parked.
* **Item 3 is done** ([page](reviews/2026-12-26-why-the-beam-fits/README.md)): the beam uses one sheet of each plate. Follow-up [E-261226-01](experiments/E-261226-01-thin-plates-with-four-sheets/PLAN.md) (13 and 15 faces) waits for the owner: `bash research/12-faced-polyhedron/overnight/launch.sh 1226-01 start 8`, 62 min on AC power, not at the same time as night 2. **Items 2 and 4 are done**: 2 stopped by its kill rule (control too expensive), 4 passed. After both runs only item 5 (Lean) is left of the week plan.
* **Before every hand-over of a long run**: `bash overnight/preflight.sh experiments/<ID>-<slug>` (skill `overnight-run-script`). It has passed for both runs above.
* **Only the settings of the [final checks](reviews/2026-12-25-final-checks/README.md)**: without `BURN` every walk begins at the same planes, and `EXC=12` loses the known solids. The 3,350 types with 12 faces are in `reviews/2026-12-25-blocks/state/s12.txt` on the laptop, outside git.
* Item 5 (Lean) comes after the nights.
* **Codex** (gpt-6-astra high) reads the one page [rotations](../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed (the owner starts it).
* **Low priority**: the scan with a threefold rotation and half-turns for 15 planes is about half done (state in the same folder `state/`).
* **Laptop**: at most seven cores while another session computes; agree on the load with it by message.
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is measured by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: the letter to fransys-code; checked proofs for the list with seven and eight faces; whether `PROTOCOL.md` §6 and §8b get the new core limits (they still say 10); the row "nine faces 0.28" of the credence table, older than the complete search.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md). The whole test suite runs on GitHub with every PR.
