# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-23 midday, the empty place for nine faces)

* Open `lab/2026-12-23` (local, not pushed). Nothing is running. Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22); items 1, 2, 4 and 5 are done, item 3 is cancelled.
* **Done on 2026-12-23 after the morning**: 13 faces with a rotation by 120 degrees, no solid and no night ([STATUS 3cc](STATUS.md)); nine faces as 3 + 2 + 2 + 2 near a tetrahedron, none (3cd); growth from 11 faces to 13 or 15, none (3ce). All negative answers are UNSAT-SOLVER for single cases.
* **Next: [E-261223-06](experiments/E-261223-06-nine-between-eight-and-ten/README.md)**, pre-registered (002c94b9), runner tested, **waits for the owner's permission**: 48 units, at most 21 core-hours, expected far less, at most 8 cores by day (`launch.sh 1223-06 start 7`, then `status`, `stop`).
  It stops by itself at a solution with nine faces; then `candidate-check` first. Its follow-up tree is in the PLAN.
* **Strategy review is due** (own session, strongest model), best with the result of E-261223-06. Material: the pattern of outer and inner sheets ([I-261223-09](ideas/I-261223-09-nine-faces-between-eight-and-ten.md)) and the [Codex review](experiments/E-261223-03-thirteen-faces-threefold/reviewer/report.md): (6, 1, 1, 1) with a solid inside is the whole question of nine faces.
* **By day**: polish 14 and 24 faces for the viewer (ROADMAP 4c). **Owner decides**: the letter to fransys-code (item 6, its draft predates the even series).
* **Not checked**: no human has read the texts in `/proofs`. No proofs were made for today's negative answers.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). The owner asked about 12 faces, genus 6: the even series says nothing about S0; options are E-261101-09 with arXiv:2612.22739 or 12 faces
  with genus 7 to 9 (lowest known 10). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream?
