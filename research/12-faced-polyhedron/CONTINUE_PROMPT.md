# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-24, 08:35: pause; nine faces, second program not finished; balanced planes found)

* Open `lab/2026-12-23` (published up to PR #25; the work goes on in the same branch). Order of work: this block, then the [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* **[E-261223-10](experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md) is concluded: none of the 9,276,595 arrangements of nine planes carries a solid with nine faces** (UNSAT-SOLVER, one program; STATUS 3ci).
* **[E-261223-11](experiments/E-261223-11-nine-planes-second-program/README.md), the same list with the independent program**: started by the owner on 2026-12-24 at 05:22 on six processes; 41 % at 08:29, no solution, all controls right, about 27 core-hours left. After a stop: `launch.sh 1223-11 start 6` (the launcher wants a clean tree, so commit before every pause).
* **When it is COMPLETE** (`python3 run_all.py check` in its folder): conclude it (`experiment-conclude`).
  * *None*: two programs agree. The owner decides about a written proof for `/proofs` and about the line for nine faces in the main README and in `/proofs/README.md` (both still say "open").
  * *A solution*: `candidate-check`, tell the owner at once, then find out why the first program missed it. Signs and cells are in `results/*/results.jsonl`; `realize.py` of E-261223-09 makes integer planes from signs (it needs the signs with infinity too: `Extender::possible` in `arrangements.hpp` finds one).
* **Meanwhile, plan item "words"** ([results and failures](reviews/2026-12-24-balanced-planes/README.md)): the planes of the known solids are balanced ([I-261224-02](ideas/I-261224-02-balanced-planes.md)); `archb.cpp` finds 11 faces from nothing in 58 s and 24 s on one core. Next step, on at most two cores while E-261223-11 runs: control on 12 faces (none yet in two runs of 110 s) and the price of the exact energy (`M=100000`) at 13 and 15 planes. If both are good: a ROADMAP row and a PLAN for a night on 13 and 15 faces with a half-turn.
* **Then the strategy review** (own session, strongest model). Start with the [survey of 2026-12-23](reviews/2026-12-23-fresh-look/SURVEY.md): critique of the whole project, news from outside, ideas in order. Its proposal: 15 faces with a half-turn before 13; park the ideas and hypotheses of the strict problem in one commit.
* **Tools of that evening** ([results and failures](reviews/2026-12-23-fresh-look/README.md)): repair plane, 11 faces in 10 core-seconds ([I-261223-17](ideas/I-261223-17-repair-plane.md)); growth plus annealing, 10, 12 and 14 faces without symmetry, nothing at 13 and 15; planes that carry two faces ([I-261223-18](ideas/I-261223-18-planes-instead-of-faces.md)); one table for all n, not built ([I-261223-19](ideas/I-261223-19-one-table-for-all-n.md)); **the best new lead: words on the core edges** ([I-261224-01](ideas/I-261224-01-words-on-the-core-edges.md)): all solids with 11 faces share one, all with 10 another.
  Older material: the core tetrahedron ([I-261223-16](ideas/I-261223-16-core-tetrahedron.md)), all solids on given planes up to eleven ([`on_planes.py`](reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid)), seeds ([I-261223-13](ideas/I-261223-13-seed-of-eight-planes.md)), few convex pieces ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md)).
* **Viewer** (ROADMAP 4c, done): the thicker solid with 16 faces and the compact one with 10 are on the live page since PR #25.
* **Owner decides**: the letter to fransys-code (item 6), checked proofs for the list with eight faces, the [pilot in Lean](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22) (item 6 of the plan, not now). 
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them, the parity text three times. `verify_all.py --quick` was not run after the entries of the solids with 14, 16 and 10 faces, only their own checks and the external checker.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream? The public map shows 21 experiments as `planned`, none of them in the present plan (18 belong to the S0 queue parked on 2026-11-03): relabel them?
