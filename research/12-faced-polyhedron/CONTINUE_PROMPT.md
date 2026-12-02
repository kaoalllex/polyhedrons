# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-02, lead review cycle done and applied; next target (8, 4))

* Branch `lab/2026-11-23`. The 2026-12-02 cycle (Codex draft, Claude cross-review and final, owner-approved) is applied:
  `STRATEGY.md` §1 and log, `ROADMAP.md` week plan (`reviews/strategy-review-2026-12-02-final.md` §2), STATUS, the
  literature row `mizhaev2026b`, H-261202-01, I-261202-01, I-261202-02. No run in flight.
* Next: the end-of-week PR of `lab/2026-11-23` and the branch `lab/2026-12-02` (owner's command; item 1 may run first on
  the current branch if the owner asks). Then week item 1, E-261202-01 (skill `experiment-start`): stage A = the
  genus-3 census equality (38 C4, 25 Klein-four classes) and the genus-4 lists of
  `reviews/strategy-review-2026-12-02-checks/` (112 + 201), then the plain formulas and arm B; one job <= 10 min on
  8 cores after a one-line permission. Item 2 (errata, OUTLINE) may share the session.
* Stage A reads E-261123-01 `results/census_8_3/admissible_8_3.json` (35 MB, git-ignored, hashed in `census.json`);
  keep it and the chunk 1-2 `results.jsonl` / `progress.jsonl`.
* For the lead: none. (The vertex-word refutation row got zero allocation, final review point 11.)
