# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-24, night: release `state-2026-12-24`)

* Open `lab/2026-12-23`; it is merged into `main`. Nothing is running. The [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) is the state of this evening. The one of 2026-11-01 keeps the certificates and old files: leave it as it is.
* **Next: the strategy review** (own session, strongest model, with the owner). Start with the [survey of 2026-12-23](reviews/2026-12-23-fresh-look/SURVEY.md): critique of the whole project, news from outside, ideas in order. Its proposal: 15 faces with a half-turn before 13; park the ideas and hypotheses of the strict problem in one commit.
* **Newest lead for 15 faces**: [in two steps from the solids with 12](ideas/I-261224-03-fifteen-faces-in-two-steps.md); first its gate, 8 to 11 faces. Behind it: in every solid with 11 faces two planes are removable, the other ten are balanced and always have the same type. No night with the balanced search: its control at 12 faces failed ([table](reviews/2026-12-24-balanced-planes/README.md#the-same-afternoon)).
* **Other leads and tools** ([results and failures](reviews/2026-12-23-fresh-look/README.md)): [repair plane](ideas/I-261223-17-repair-plane.md) (11 faces in 10 core-seconds), [words on the core edges](ideas/I-261224-01-words-on-the-core-edges.md), [planes that carry two faces](ideas/I-261223-18-planes-instead-of-faces.md), [one table for all n](ideas/I-261223-19-one-table-for-all-n.md) (not built), [core tetrahedron](ideas/I-261223-16-core-tetrahedron.md), [seeds](ideas/I-261223-13-seed-of-eight-planes.md), [few convex pieces](ideas/I-261223-14-few-convex-pieces.md), all solids on given planes up to eleven ([`on_planes.py`](reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid)).
* **Nine faces**: both programs, all 9,276,595 types, no solid (UNSAT-SOLVER, STATUS 3ci). No theorem, no human reader ([text](../../proofs/nine-faces.md), [REVIEW](experiments/E-261223-11-nine-planes-second-program/REVIEW.md)).
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is 100 points minus what is not perfect, measured on the page by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: the letter to fransys-code, checked proofs for the list with seven and eight faces, the [pilot in Lean](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22) (item 6 of the plan, not now).
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them, the parity text three times. The whole test suite runs on GitHub with every PR and was green each time.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream? The public map shows 21 experiments as `planned`, none of them in the present plan (18 belong to the S0 queue parked on 2026-11-03): relabel them?
