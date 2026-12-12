# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-12, bounded orbit sweep approved)

* Open `lab/2026-12-12`. E-261212-01 and E-261212-02 are complete, no job in flight. The twelve tested cases and imported cut library are parked.
* Next, [E-261212-03](experiments/E-261212-03-orbit-sweep/README.md) only, [week plan](ROADMAP.md#week-plan-for-the-orbit-sweep-2026-12-12) stages 1 and 2. Use experiment-start. Commit PLAN, runner, matrix, allocation rule and input hashes before controls.
* Use the owner's one-line laptop permission if supplied, otherwise obtain it before compute. AC, `caffeinate -dimsu`, ≤8 cores, ≤10 min wall and ≤0.5 core-h combined including controls and checks.
* Confirm both complete inventories and all controls. The supplied allocation helper has synthetic tests only. Hash the eight lists of 28 before targets. Use the baseline with free cells, V≤60, all pairs and a fresh solver per case.
* Follow the per-shard reserve. A local timeout means UNKNOWN and continue. Distinguish NOT RUN after a shared stop. Stop on a model for candidate-check. Conclude with experiment-conclude and reconcile every ID.
* For the lead, assess unresolved cases or a verified hit. All 224 UNSAT-SOLVER outcomes would return reserve A for a decision. No retries, offset changes, automatic expansion, push or merge.
