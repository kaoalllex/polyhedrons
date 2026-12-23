# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-23 morning, every even n, nine faces without symmetry, a new tool for 13)

* Open `lab/2026-12-22` (pushed 2026-12-23; [PR #22](https://github.com/kaoalllex/polyhedrons/pull/22) into `main` is open). Nothing is running. Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22); items 1, 2, 4 and 5 are done, item 3 (E-261222-03) is cancelled (owner, 2026-12-23).
* **Done on 2026-12-23**: a solid for every even n >= 8 (FD13, [STATUS 3by](STATUS.md)); night 1 without 15 faces (3bz); nine faces have no symmetry (FD14, 3ca); growth over two frames, nothing at 9, 13, 15 (3cb); pilot at 13 faces with a rotation by 120 degrees (3cc).
* **Next session: [E-261223-03](experiments/E-261223-03-thirteen-faces-threefold/README.md), stage 3.** A runner that alternates annealing and formulas around its near-misses ([I-261223-07](ideas/I-261223-07-formulas-around-near-misses.md), `near.sh`, `near_sat.py`, `real_sym.py`): amendment, control with 11 faces from random starts, 10 min pilot,
  `night2.json`, then the owner's night (`launch.sh 1223-03 start 8`). Without the runner `start` does only the 1.4 core-hours left of the pilot.
* **Published at the owner's word (2026-12-23)**: 10 and 12 faces in the viewer, the proof texts in [`/proofs`](../../proofs/README.md), the main README with all findings. By day: polish 14 and 24 faces (ROADMAP 4c).
* **Owner decides**: merging PR #22 (only then the live page changes; afterwards open the two new models there); the letter to fransys-code (item 6, its draft predates the even series).
* **Not checked**: no human has read the texts in `/proofs`. The full `verify_all.py` runs in the PR (quick: ALL PASS on 2026-12-23 with the new viewer and proofs).
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` list old known n and the cancelled night and do not name `/proofs` (n now 4, 7, 11 and every even n >= 8; open 9 and odd n >= 13). The owner asked on 2026-12-23 about going back to 12 faces, genus 6: the even series gives genus 10 there and says nothing about S0;
  options are the encoding comparison E-261101-09 with arXiv:2612.22739 or 12 faces with genus 7 to 9 (lowest known 10). `lrat-check` of drat-trim accepts an empty clause without a conflict: report it upstream?
