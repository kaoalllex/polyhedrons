# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-23 evening, nine faces: the night waits for its start)

* Open `lab/2026-12-23` (published on 2026-12-23 at the owner's word, PR into `main`; the work goes on in the same branch). Order of work: this block, then the [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* **[E-261223-10](experiments/E-261223-10-all-arrangements-of-nine-planes/README.md), all 9,276,595 arrangements of nine planes**: the owner stopped it at 18:12 to free the laptop. Done: 860,000 (9.3 %) and all 16,621 that contain an eight-face solid, none; about 50 core-hours left. **The owner starts it again**: `launch.sh 1223-10 start 8` (6.5 h) or `start 4` (13 h).
  The launcher refuses a working tree with uncommitted changes, so commit before every pause.
* **Late evening of 2026-12-23** (session cut off by the usage limit). The owner restarted E-261223-10 with 10 processes; at 22:35 it was at 49.6 %, no solution. New: **[I-261223-17](ideas/I-261223-17-repair-plane.md), the repair plane**: 11 faces = near-solid with 10 faces + one plane, about 400 times faster than before; next step 14 + 1 = 15 with a half-turn, 12 + 1 = 13 without. First make `fa.cpp` faster.
  The second program for nine faces is ready: [E-261223-11](experiments/E-261223-11-nine-planes-second-program/README.md), `launch.sh 1223-11 start 8`, 48 core-hours, only at the owner's word. A thicker solid with 16 faces waits for registration ([README](reviews/2026-12-23-fresh-look/README.md)). `on_planes.py` can miss solids with 11 or more planes (same README).
  Not done: 10 rounder faces (integers), 24 faces, the written survey of outside work.
* **When it is COMPLETE** (`python3 run_all.py check`): conclude it (`experiment-conclude`).
  * *Stopped with a solution*: `candidate-check` first. Signs and cells are in `results/*/results.jsonl`; `realize.py` of E-261223-09 makes integer planes from signs (it needs the signs with infinity too: `Extender::possible` in `arrangements.hpp` finds one). Tell the owner at once.
  * *None*: no solid with nine faces, one program, UNSAT-SOLVER level. Then the owner decides about a second night with the reviewer's independent program (`reviewer/check.cpp`, about 45 core-hours, needs a small reader for the binary list) and about a note.
* **Then the strategy review** (own session, strongest model). Material: the finite method ([I-261223-15](ideas/I-261223-15-search-made-for-one-arrangement.md)), now a tool for given planes: [`on_planes.py`](reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid); seeds ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)); few convex pieces ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md));
  **the core tetrahedron ([I-261223-16](ideas/I-261223-16-core-tetrahedron.md)), the best lead for 13 and 15 faces**. Open: 13, 15 and larger odd n; 12 faces with genus 7 to 9 or S0 (owner's question); the [pilot in Lean](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22) is item 6 of the plan, not now (owner).
* **By day, minutes on one core** (ROADMAP 4c): 14 faces are in the viewer. Next 16 faces as (6, 2, 6, 2), 24 as (10, 2, 10, 2) or (8, 4, 8, 4), integers for the rounder solid with 10 faces.
* **Owner decides**: the letter to fransys-code (item 6), checked proofs for the list with eight faces. **On hold**: the night of E-261223-07.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them, the parity text three times. `verify_all.py --quick` was not run after the entry of the 14-face solid, only its own checks.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream? The public map shows 21 experiments as `planned`, none of them in the present plan (18 belong to the S0 queue parked on 2026-11-03): relabel them?
