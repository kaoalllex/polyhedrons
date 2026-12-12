# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-12, orientation pilot done)

* Open `lab/2026-12-12`. The week plan is complete, no job in flight, nothing pushed.
* [E-261212-01](experiments/E-261212-01-inward-orientations/CONCLUSION.md): controls passed, all eight cases UNSAT-SOLVER (planning only), no hit, 0.11 core-h. STATUS 3bs.
* Next is a lead review (skill `strategy-review`). The lab has no approved item and starts no run.
* For the lead: choose between reserve A (moved offsets), reserve B (other orientation orbits) and a pause; both reserves are in the [cross-review](reviews/strategy-review-2026-12-10-codex.md#two-creative-reserves-both-untested) and need a new decision.
* For the lead: the units took 2-149 s, so the 60 s cap proposed for reserve B would have cut two of these eight.
* For the lead: `STRATEGY.md` §1 and the focus paragraph of `CLAUDE.md` / `AGENTS.md` still describe the pilot as current.
* Owner actions at the end of the week: push, PR and merge on a green `verify`. No author contact approved.
* Verification: exact checks and controls of this run only. `verify_all.py` was not run, no shared code changed.
