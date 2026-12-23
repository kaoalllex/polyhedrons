# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-23 evening, nine faces: the night waits for its start)

* Open `lab/2026-12-23` (local, **nothing pushed**: owner, 2026-12-23, PR and merge only when this plan is used up and the strategy review is due). Order of work: this block, then the [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* **[E-261223-10](experiments/E-261223-10-all-arrangements-of-nine-planes/README.md), all 9,276,595 arrangements of nine planes**: the owner stopped it at 18:12 to free the laptop. Done: 860,000 (9.3 %) and all 16,621 that contain an eight-face solid, none; about 50 core-hours left. **The owner starts it again**: `launch.sh 1223-10 start 8` (6.5 h) or `start 4` (13 h).
  The launcher refuses a working tree with uncommitted changes, so commit before every pause.
* **When it is COMPLETE** (`python3 run_all.py check`): conclude it (`experiment-conclude`).
  * *Stopped with a solution*: `candidate-check` first. Signs and cells are in `results/*/results.jsonl`; `realize.py` of E-261223-09 makes integer planes from signs (it needs the signs with infinity too: `Extender::possible` in `arrangements.hpp` finds one). Tell the owner at once.
  * *None*: no solid with nine faces, one program, UNSAT-SOLVER level. Then the owner decides about a second night with the reviewer's independent program (`reviewer/check.cpp`, about 45 core-hours, needs a small reader for the binary list) and about a note.
* **Then the strategy review** (own session, strongest model). Material: the finite method ([I-261223-15](ideas/I-261223-15-search-made-for-one-arrangement.md)), now a tool for given planes: [`on_planes.py`](reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid); seeds ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)); few convex pieces ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md));
  **the core tetrahedron ([I-261223-16](ideas/I-261223-16-core-tetrahedron.md)), the best lead for 13 and 15 faces**. Open: 13, 15 and larger odd n; 12 faces with genus 7 to 9 or S0 (owner's question); **a pilot in Lean** (owner's question: the definition of the solid and "there is one with 10 faces", then the series for even n).
* **By day, minutes on one core** (ROADMAP 4c): 14 faces are in the viewer. Next 16 faces as (6, 2, 6, 2), 24 as (10, 2, 10, 2) or (8, 4, 8, 4), integers for the rounder solid with 10 faces.
* **Owner decides**: whether the [correction of the parity text](../../proofs/parity.md#correction) goes to `main` before the PR (the false Lemma 3 is public there), the letter to fransys-code (item 6), checked proofs for the list with eight faces. **On hold**: the night of E-261223-07.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them, the parity text three times. `verify_all.py --quick` was not run after the entry of the 14-face solid, only its own checks.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream?
