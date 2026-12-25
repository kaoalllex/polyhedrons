# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-25, morning: the owner answered the four questions of the strategy draft; the cross-review is next)

* Open `lab/2026-12-23`. Nothing is running. All commits since the evening of 2026-12-24 are local, not pushed; everything before is in `main` and in the [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) (leave the release of 2026-11-01 as it is).
* **Next: step 2 of the strategy cycle (item 16), the cross-review** of the [draft](reviews/strategy-review-2026-12-25.md), by the rules of the skill `strategy-review`, in `reviews/strategy-review-2026-12-25-cross.md`. The owner said yes to O1 to O4. The draft is by Claude Opus 5.6, so another model reviews it: Claude Fable 5.2 high (proposed; if the owner starts such a session for it, that is the yes) or Codex gpt-6-astra high.
  Read with it: [rotations](../../proofs/rotations.md) (O4, done, FD15), the reports [a](reviews/2026-12-25-blocks/reviewer/fresh-a.md) and [b](reviews/2026-12-25-blocks/reviewer/fresh-b.md), and the [planted errors](reviews/2026-12-25-planted-errors/REPORT.md); their own judge stopped at a usage limit, so judge them too.
* **Then step 3**, the final version, which changes `STRATEGY.md`, `ROADMAP.md` and `STATUS.md` (O1, the week plan), and the PLAN for the two nights for 15 faces (O2). Lean (O3) after the nights. Push, PR and merge wait for the owner's yes.
* **Beside it, at the owner's word "continue the search for 15"** (single runs of at most 50 minutes): 15 = 12 + 7 - 4, the last command of the [blocks page](reviews/2026-12-25-blocks/README.md#files), with `state/s12.txt` as the list and new seeds (1 and 61 to 65 are used); 1.2 core-hours so far, about 15 % of the places, no solid. A hit prints `*** SOLID`; then the skill `candidate-check` before anyone calls it a result.
* **Low priority**: the scan with a threefold rotation and half-turns for 15 planes is about half done (state in `reviews/2026-12-25-blocks/state/` on the laptop, outside git).
* **Laptop**: at most half of the cores (seven) while another session computes; agree on the load with it by message.
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is measured by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: who writes the cross-review, the letter to fransys-code, checked proofs for the list with seven and eight faces.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md). The whole test suite runs on GitHub with every PR.
