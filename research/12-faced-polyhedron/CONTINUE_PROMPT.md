# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-28, morning: the strategy review)

* **Now: the strategy review** (owner, 2026-12-28: in a session of its own, strongest model; skill `strategy-review`). Every item of the week plan is done, stopped or handed on; no search is running.
* **Beside it another session publishes the night** in the same checkout (viewer, README, witnesses, then the pull request and the release). Until it is done the review does not touch `index.html`, `README.md`, `images/`, `witnesses/` and `verification/`, does not switch the branch, does not push, and commits only its own files by name.
* **Its material**: [conclusion of the night](experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md), [the code on the axis](ideas/I-261228-01-pattern-on-the-axis.md), [the page of the second session](reviews/2026-12-27-evening/README.md) (its first section is a summary), [the page of the day](reviews/2026-12-27-day/README.md), STATUS 3cq and 3cr, ideas I-261227-06 to -15.
* **State**: the even rule is a theorem in Lean ([page](lean/EVEN_RULE.md)). A second kind of solids with 16 faces: 253 face maps (EXACT), none of the known family. No solid with 15 faces: 60 core-hours of growth with a half-turn (the same procedure needs 4 for 16 faces), none with a fivefold axis on nearly all types (NUMERICAL). Eleven near misses with 103 of 105 pairs (EXACT), all short of one pair at the face on the axis.
* **Questions for the review**
  1. Which codes on the axis are possible? Why can X not reach the sixth pair in 3546435 rrcrccr (5 of 7 pairs on its side) nor the second in 2461354 crccrcr (3 of 7)? On paper first. A rule would steer the search or close 15 faces with a half-turn code by code.
  2. 15 faces with a threefold axis alone, or without symmetry: there is no smaller solid with that axis to grow from. Is it worth a week, or is 15 parked?
  3. Is the number of missing pairs the right guide? The second session measured with 11 faces that it is a poor one and that the number of edges tells more.
  4. 12 faces with 7 or 6 holes, the first question of this project: growth from 8 faces gives 39 solids in 2.6 core-hours, 19 with 8 holes and 20 with 10. A growth led by few edges was not tried.
  5. The new solids with 16 faces ([walk.py](experiments/E-261227-04-fifteen-from-eleven/walk.py), H-261222-02 supported) have one half-turn and codes that are not the same from both ends. Is there a second rule behind them, one that also gives odd numbers? Are they better starts for 15?
  6. ROADMAP item 13 (programs that evolve a rule): a small genetic search over codes failed tonight, 0.3 % of 922 mutants came to three missing orbits against 8 % of codes met by growth. Close it or give it another object.
  7. Where is the next factor of speed? Solids with 11 faces a core-minute: 0.2 on the evening of 2026-12-27, 2 with the rule of the axis, 187 with the code on the axis (PLAN of E-261227-04, amendments 2 and 4). The program itself became eight times as fast (amendments 1 and 3: signs as bit masks, one search instead of one for each number of missing pairs) with the same answers. So mathematics gave far more than programming. With 15 faces speed is not what is missing: 60 core-hours end at the same walls. Untried: a better guide (3), a rule for codes (1), codes for a threefold axis.
* **For the owner**: a push, a pull request, a release for the Lean theorem and the 16-face solids; whether they go to the main README and to the viewer; the old branch `lab/2026-12-25` may be deleted. Everything after `aa3e7381` is only local on `lab/2026-12-27`; a new week starts a new branch from `main`.
* **Owner's rules of these days**: save tokens; Codex only when really needed; at most 10 cores for all sessions together.
* Programs, states and logs outside git: `overnight/work/E-261227-04` (growth), `overnight/work/lean-verify` (checks of the theorem), `overnight/work/day-2026-12-27` and `overnight/work/evening-2026-12-27`.
