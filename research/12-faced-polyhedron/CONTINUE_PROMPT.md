# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-27, 08:00, morning after the night)

* Branch `lab/2026-12-26`, local commits only, **nothing pushed since PR #32**. Push, PR and merge only at the owner's word. The public README and the site then change in one point: the first solid with 8 faces is of April 2020 (Mizhaev), not 2026.
* **No new odd number of faces.** Done in the night: week items 8, 9, 10, 14 (sources), 15 (price), 16 to 19; results in STATUS 3cp, small trials in the [page of the night](reviews/2026-12-27-night/README.md). Nothing is running.
* **Next**: the strategy review, which is due (separate session, strongest model). Its main question: 13 faces look impossible with a half-turn (CONJECTURE) and no solid with 7, 9, 10 or 12 faces has a threefold axis; 15 faces have resisted five kinds of search. What is the next idea for odd n? Items 12 and 13 wait for it.
* **For the owner**: publish or not; the rating and the shaping advice of `research.md`; the old branch `lab/2026-12-25` may be deleted.
* **For the lead**: (1) prove that a half-turn needs n = 0 or 3 (mod 4) faces ([I-261222-03](ideas/I-261222-03-second-parity-invariant.md), with what fails at 10 faces); topology alone cannot. (2) The walks with 13 planes and a threefold axis failed their control with 11 faces (none in 45 core-minutes): is `rot.cpp` weaker than the walk of E-261226-02, or was it chance?
* Trial programs and logs of the night: `overnight/work/night-2026-12-27`, outside git. The states of the scans (3 GB) are in `overnight/work/E-261227-01` and `-03`.
