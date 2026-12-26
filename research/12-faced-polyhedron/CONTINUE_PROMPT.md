# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-26: items 1b (night 1), 2, 3 and 4 are done; two runs are with the owner)

* Open `lab/2026-12-25`. `main` holds everything up to PR #31; newer commits are local until the owner says push. `verify` runs on GitHub for a PR and for `main`, not for a push to a lab branch. The [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) is older than PR #30 (leave the release of 2026-11-01 as it is).
* **The owner starts two runs and then opens a new session.** First look: `bash research/12-faced-polyhedron/overnight/launch.sh 1226-01 1225-01 status`. A run that has not ended is only reported, a run that has not started stays with the owner.
  1. [E-261226-01](experiments/E-261226-01-thin-plates-with-four-sheets/PLAN.md), 13 and 15 faces from the solids with 11 faces, 62 min. Read `control PASSED` for both controls first, then the types per starting solid (about 70,000 to 13 faces, 11,000 to 15 expected), and state the power from these real numbers.
  2. [E-261225-01](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#3-night-2-2026-12-26-prepared), night 2, 7.6 h. Valid with at least 12 walks with a solid in the row `night2-control`; then the walks per place in the row `night2`.
* **Then**, for both, skill `experiment-conclude`. A solid with 13 or 15 faces (`SOLID WITH ...` in the status): `candidate-check` before anything else, strongest model. A control solid refused by the exact checks: first a fault of the checker, as in night 1. An empty night 2 parks the beam on 12 faces; empty E-261226-01 closes that way to 13 for planning, and the owner decides whether 15 gets a night with more units.
* **What is new**: all known solids with 11 faces are one shape, the beam uses one sheet of each plate ([page](reviews/2026-12-26-why-the-beam-fits/README.md)). Item 2 was stopped by its kill rule, item 4 passed. Of the week plan only item 5 (Lean) is left, so after both runs a strategy review is due.
* **Before every hand-over of a long run**: `bash overnight/preflight.sh experiments/<ID>-<slug>` (skill `overnight-run-script`). It has passed for both runs.
* **Only the settings of the [final checks](reviews/2026-12-25-final-checks/README.md)**: without `BURN` every walk begins at the same planes, and `EXC=12` loses the known solids. The 3,350 types with 12 faces are in `reviews/2026-12-25-blocks/state/s12.txt` on the laptop, outside git.
* **Codex** (gpt-6-astra high) reads the one page [rotations](../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed (the owner starts it).
* **Low priority**: the scan with a threefold rotation and half-turns for 15 planes is about half done (state in the same folder `state/`).
* **Laptop**: at most seven cores while another session computes; agree on the load with it by message.
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is measured by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: the letter to fransys-code; checked proofs for the list with seven and eight faces; whether `PROTOCOL.md` §6 and §8b get the new core limits (they still say 10); the row "nine faces 0.28" of the credence table, older than the complete search.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md). The whole test suite runs on GitHub with every PR.
