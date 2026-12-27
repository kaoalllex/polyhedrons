# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-27, 03:50, night; the session ended at its usage limit while two runs were going)

* Branch `lab/2026-12-26`, local commits only, **nothing pushed since PR #32** (published, release `state-2026-12-26`, `verify` on `main` green). Push only at the owner's word.
* **Running, end by themselves**: [E-261227-02](experiments/E-261227-02-new-sheets-led-by-missing-pairs/PLAN.md) on 4 cores until about 05:45 (`launch.sh 1227-02 status`; a raw hit with 13 or 15 faces stops it: `candidate-check`), and the scan of [E-261227-01](experiments/E-261227-01-twelve-faces-three-half-turns/PLAN.md) on 4 threads until 04:44. Its output is in a temporary folder named in the local `TODO.md`: **copy it before a restart of the laptop**.
* **To conclude**: both, and [E-261226-05](experiments/E-261226-05-walks-in-the-hub/PLAN.md) (29 of 189 units, paused; amendment 2 was the last one; `launch.sh 1226-05 start 8` goes on). Then STATUS, ROADMAP items 8, 9, 17, 18, log, `trace.py`. Amendment 1 of E-261227-01 (15 faces with D3) has not been started.
* **Read so far, not in STATUS**: with three half-turns 757 of about 7.6 million types of 12 planes carry solids; of those looked at all have 11 holes and only the face maps of P1 and P2. The control with the 16 stored solids is still to be done.
* **Not finished, the best lead**: the solid with 12 faces and 8 holes grown by two sheets gives 14 planes with 90 of 91 pairs and **13 holes** (our solid with 14 faces has 15); by four sheets 16 planes and 19 holes (ours 21) with one orbit missing. No solid yet. Next: `grow.cpp` with `-DPLANES=14 -DNEW=2 -DHALF=0` on many types of planes of that solid. Such a search needs its own plan before a long run.
* **13 and 15 faces: none.** Closest is 15 faces with 101 of 105 pairs, exact ([page](reviews/2026-12-27-night/README.md)). Item 15: no exclusion of 7 holes by a list of maps, the same page.
* Trial programs and bases of this night: `overnight/work/night-2026-12-27`, outside git. The strategy review is due.
