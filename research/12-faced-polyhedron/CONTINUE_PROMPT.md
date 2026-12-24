# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-24, evening: nine faces done and written up; balanced planes give no night)

* Open `lab/2026-12-23` (published up to PR #25; the work goes on in the same branch). Order of work: this block, then the [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* **Nine faces: both programs went through all 9,276,595 arrangements, none carries a solid** (UNSAT-SOLVER, STATUS 3ci; [E-261223-10](experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md), [E-261223-11](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md)).
  At the owner's word (2026-12-24): the shared list and cells are checked by an independent program, the argument is in [`proofs/nine-faces.md`](../../proofs/nine-faces.md), both README files say "none found in a complete computer search". Not pushed. Nobody has read the new text yet, neither a person nor Codex.
* **Plan item "words" is closed, its gate failed** ([table](reviews/2026-12-24-balanced-planes/README.md#the-same-afternoon)): `archb.cpp` finds no solid with 12 faces from nothing in two runs of 300 s, and one exact search at 15 planes costs 173 ms and mostly stays undecided. No night with it.
  New fact: in every solid with 11 faces two planes are removable, the other ten are balanced and always have the same type. Proposal for 15 faces: [in two steps from the solids with 12](ideas/I-261224-03-fifteen-faces-in-two-steps.md); first its gate, 8 to 11 faces.
* **Next: the strategy review** (own session, strongest model). Start with the [survey of 2026-12-23](reviews/2026-12-23-fresh-look/SURVEY.md): critique of the whole project, news from outside, ideas in order. Its proposal: 15 faces with a half-turn before 13; park the ideas and hypotheses of the strict problem in one commit.
* **Tools of that evening** ([results and failures](reviews/2026-12-23-fresh-look/README.md)): repair plane, 11 faces in 10 core-seconds ([I-261223-17](ideas/I-261223-17-repair-plane.md)); growth plus annealing, 10, 12 and 14 faces without symmetry, nothing at 13 and 15; planes that carry two faces ([I-261223-18](ideas/I-261223-18-planes-instead-of-faces.md)); one table for all n, not built ([I-261223-19](ideas/I-261223-19-one-table-for-all-n.md)); **the best new lead: words on the core edges** ([I-261224-01](ideas/I-261224-01-words-on-the-core-edges.md)): all solids with 11 faces share one, all with 10 another.
  Older material: the core tetrahedron ([I-261223-16](ideas/I-261223-16-core-tetrahedron.md)), all solids on given planes up to eleven ([`on_planes.py`](reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid)), seeds ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)), few convex pieces ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md)).
* **Viewer** (ROADMAP 4c, done): the thicker solid with 16 faces and the compact one with 10 are on the live page since PR #25.
* **Owner decides**: the letter to fransys-code (item 6), checked proofs for the list with eight faces, the [pilot in Lean](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22) (item 6 of the plan, not now). 
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them, the parity text three times. `verify_all.py --quick` was not run after the entries of the solids with 14, 16 and 10 faces, only their own checks and the external checker.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream? The public map shows 21 experiments as `planned`, none of them in the present plan (18 belong to the S0 queue parked on 2026-11-03): relabel them?
