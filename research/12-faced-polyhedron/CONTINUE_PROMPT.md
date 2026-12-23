# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-23 evening, nine faces as a finite question)

* Open `lab/2026-12-23` (local, **nothing pushed**: owner, 2026-12-23, PR and merge only when this plan is used up and the strategy review is due). Order of work: this block, then the [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* **Tonight, started by the owner**: [E-261223-10](experiments/E-261223-10-all-arrangements-of-nine-planes/README.md), all 9,276,595 arrangements of nine planes, 22 ms each, about 57 core-hours on 8 cores. Finished by day: 220,000 arrangements and all 16,621 that contain an eight-face solid, none. `launch.sh 1223-10 status`; a stop loses at most 4 min.
* **First thing next session: conclude it** (`experiment-conclude`). First `python3 run_all.py check` in its folder: it must say COMPLETE.
  * *Stopped with a solution*: `candidate-check` first. Signs and cells are in `results/*/results.jsonl`; `realize.py` of E-261223-09 makes integer planes from signs (it needs the signs with infinity too: `Extender::possible` in `arrangements.hpp` finds one). Tell the owner at once.
  * *None*: no solid with nine faces, one program, UNSAT-SOLVER level. Then the owner decides about a second night with the reviewer's independent program (`reviewer/check.cpp`, 17 to 18 ms each, about 45 core-hours, needs a small reader for the binary list) and about a note.
* **Then the strategy review** (own session, strongest model). Material: the finite method ([I-261223-15](ideas/I-261223-15-search-made-for-one-arrangement.md)): for given planes all solids in 0.2 s (10 faces), 4 s (11), probably about a minute (12); 16 different face maps on the same ten planes; seeds ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)); few convex pieces ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md)); **the core tetrahedron ([I-261223-16](ideas/I-261223-16-core-tetrahedron.md)), the best lead for 13 and 15 faces**. Open: 13, 15 and larger odd n; 12 faces with genus 7 to 9 or S0 (owner's question).
* **By day, small** (owner, 2026-12-23: yes, polish them): 14 and 24 faces for the viewer (ROADMAP 4c). `rule.py 4,4,4,2 OUT.json` gives planes and cells, `tocand.solve(planes, cells)` the face lists, then `shape_io.py`, `shape`; also look among the 16 solids on the ten planes for a rounder one.
* **On hold**: the night of E-261223-07 (E-261223-10 answers the same question). **Owner decides**: the letter to fransys-code (item 6), checked proofs for the list with eight faces.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read the even series in three rounds, the texts on parity and on five and six faces once, and the [search for nine faces](experiments/E-261223-10-all-arrangements-of-nine-planes/reviewer/search-review.md).
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream?
