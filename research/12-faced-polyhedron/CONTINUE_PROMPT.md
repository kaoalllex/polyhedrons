# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-27, night: a run on 8 cores, then the strategy review)

* **First thing in the morning**: `bash research/12-faced-polyhedron/overnight/launch.sh 1227-04 status` ([E-261227-04](experiments/E-261227-04-fifteen-from-eleven/PLAN.md), growth to 15 faces from 11 and from 12, about 8 hours on 8 cores). A line `*** HIT` goes to the skill `candidate-check` before anyone calls it a result. Then `experiment-conclude`: controls first, different maps by the number of missing orbits, hits.
* **Then the strategy review** (owner, 2026-12-27: both evening sessions are closed in the morning and one new session is opened, strongest model). Its material: the night above, the [page of the day with its evening](reviews/2026-12-27-day/README.md#evening-why-the-best-near-solids-lead-nowhere-and-a-faster-step), the page of the second evening session `reviews/2026-12-27-evening/README.md`, ideas I-261227-06 to -15.
* **Questions for the review**: (1) does the growth from 11 faces reach one or two missing orbits, and does the control with 16 faces find its solid; if both fail the method is too weak for this size. (2) 13 and 15 faces with an axis of order 3 to 7 by [one formula](ideas/I-261227-14-other-axes-in-one-formula.md): small enough to be decided for good. (3) Programs that evolve a rule (ROADMAP item 13): test on the even rule first, close if it is not found in one session. (4) Item 21, the even rule in Lean, approved, not started; Opus high / Codex gpt-6-astra high.
* **State**: every item of the week plan is done, stopped or handed on ([ROADMAP](ROADMAP.md), items 12, 13, 20 to 22; STATUS 3cq). No new odd number of faces. Near misses, EXACT: 15 faces with 103 of 105 pairs; 15 planes with all 105 pairs but two faces in two pieces; 12 faces with 6 holes and 62 of 66 pairs.
* **Published** on 2026-12-27: PR #33, #34, #35 and the release `state-2026-12-27`. Everything after `aa3e7381` is only local on `lab/2026-12-27`; a push, a PR or a merge needs a new word of the owner. The next week starts a new branch from `main`.
* **For the owner**: the old branch `lab/2026-12-25` may be deleted.
* **Owner's rules of the day**: no new Codex runs unless really needed; a separate Opus at max effort is welcome for blind sessions.
* Programs, states and logs of the day and the evening: `overnight/work/day-2026-12-27`, those of the night: `overnight/work/E-261227-04`, both outside git.
