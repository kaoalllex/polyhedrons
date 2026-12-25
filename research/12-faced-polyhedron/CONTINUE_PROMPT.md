# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-25, morning: strategy draft written, paused by the owner)

* Open `lab/2026-12-23`. Nothing is running. All commits since the evening of 2026-12-24 are local, not pushed; everything before is in `main` and in the [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) (leave the release of 2026-11-01 as it is).
* **Strategy cycle (item 16)**: step 1 is done, the [draft](reviews/strategy-review-2026-12-25.md); the owner said yes to O1 to O4 on 2026-12-25. O4 is done ([page](../../proofs/rotations.md)). Next is the cross-review (step 2) by a model that did not write the draft (it was Claude Opus 5.6): Codex gpt-6-astra high, or Claude Fable 5.2 high if the owner agrees. It also judges the planted errors.
  Then the final version (step 3), which alone changes `STRATEGY.md`, `ROADMAP.md` and `STATUS.md` (O1, the week plan, a ledger row for the lemma on rotations). Then the PLAN for the two nights. Push, PR and merge wait for the owner's yes.
* **Next search, may run beside the cycle** (owner, 2026-12-24: single runs of at most 50 minutes): 15 = 12 + 7 - 4, the last command of the [blocks page](reviews/2026-12-25-blocks/README.md#files); the first 1.2 core-hours reached about 15 % of the places, no solid. A hit prints `*** SOLID`; then the skill `candidate-check` before anyone calls it a result. A night needs a PLAN.
* **Loose ends**: the judge of the [planted errors](reviews/2026-12-25-planted-errors/README.md) stopped at a usage limit, its opinion is missing; the scan with a threefold rotation and half-turns for 15 planes is about half done (state in `reviews/2026-12-25-blocks/state/` on the laptop; low priority).
* **Laptop** (owner, 2026-12-24): at most half of the cores while another session computes, agree on the load with it by message; agreed on 2026-12-25: seven cores each.
* **Nine faces**: both programs, all 9,276,595 types, no solid (UNSAT-SOLVER, STATUS 3ci). No theorem, no human reader ([text](../../proofs/nine-faces.md), [REVIEW](experiments/E-261223-11-nine-planes-second-program/REVIEW.md)).
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is 100 points minus what is not perfect, measured on the page by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: who writes the cross-review, the letter to fransys-code, checked proofs for the list with seven and eight faces.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md), the parity text three times. The whole test suite runs on GitHub with every PR.
