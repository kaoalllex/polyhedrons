# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-11-23, week item 1 done; week plan 2026-11-23, items 4 and 2 next)

* Branch `lab/2026-11-23`. Week plan: `ROADMAP.md` "Week plan" (`reviews/strategy-review-2026-11-23-final.md` §2). No run
  in flight.
* Done: item 1, E-261123-01 (STATUS 3bo): full cubic (8, 3) census, 42122 admissible classes; plain pass leaves only
  the two known maps SAT, so the tree's full-coverage branch applies (no non-equivelar (9, 4) laptop run, I-261123-03
  tried; item 3 only on the owner's O4). Step 0 fixtures in `experiments/E-261123-01-full-8-3-classification/fixtures/`.
* Done: item 4 (ledger fixes; H-261123-01 holds the nine-face links).
* Next: item 2, E-261123-02 (P3 with guarded label breaking; I-261123-01):
  PLAN first (skill `experiment-start`). E-261123-01 chunk 1-2 `results.jsonl` / `progress.jsonl` (~48 MB) and
  `results/census_8_3/admissible_8_3.json` (35 MB) are git-ignored, hashed in `units.json` / `census.json`; keep them.
* Review session checks (not ledger evidence): `reviews/strategy-review-2026-11-23-checks/` (K1 census split, K2 timing).
* For the lead: none.
