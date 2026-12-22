# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-22, search paused by the owner, draft lead review waiting)

* Open `lab/2026-12-12` (not pushed). No job in flight.
* New: polyhedra with 11 and with 16 pairwise adjacent faces, genus 8 and 21 (`witnesses/s1_11_genus8.json`, `witnesses/s1_16_genus21.json`, EXACT, S1 only). No human has reviewed them.
* [Draft review](reviews/strategy-review-2026-12-22.md), step 1 of the cycle. The owner decides O1 (target), O2 (publication), O3 (nights). Then Codex cross-review and the final version.
* Until the owner approves, `STRATEGY.md`, `ROADMAP.md` and `STATUS.md` still describe the old target. Do not start its next items.
* First item if approved: the note on both solids, from [this draft](reviews/2026-12-22-joint-annealing/note-draft-11-faces.md) (11 faces only so far).
* Research thread to resume: [structure near two pencils](reviews/2026-12-22-joint-annealing/two-pencils/NOTES.md), "Next tests". The 16-face solid is not described yet.
* Verified: `verify_all.py --quick` on 2026-12-22 (39 checks) after the last code change; the 16-face check again after its final coordinates. No need to repeat.
* Tools and the meaning of every file: [README](reviews/2026-12-22-joint-annealing/README.md).
* For the lead: the preprint arXiv:2612.22739v1 on the strict 12-face problem is not yet in the ledgers (review, week plan item 5).
* No push, merge, letter or publication without a decision.
