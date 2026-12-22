# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-22, both solids published; two nights ready)

* Open `lab/2026-12-22` (contains `main` after PR #21, not pushed). Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* Decided by the owner ([record](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22)): the spectrum problem as target, both solids public in the repository and the viewer, two nights on 15 to 20 faces, one on 9 to 11, the note postponed.
* **Item 1 is done**: both solids are live, the viewer lists our models first (rule in `witnesses/README.md`).
* **Viewer**: done, PR #21 is merged and live. The page opens on the 16-face solid, shows four solids by fransys-code and has a Holes mode (lights off, a loop of light through every hole).
* **Item 2**: [E-261222-02](experiments/E-261222-02-fifteen-faces-by-merging/README.md), pilot done, no near-miss at 15 faces. The owner starts night 1 (8 h, ten cores) with `bash research/12-faced-polyhedron/overnight/launch.sh 1222-02 start`. The morning steps are in its README.
* **Item 3**: [E-261222-03](experiments/E-261222-03-nine-to-eleven-faces/README.md) (9 to 11 faces) is ready too; the same command with `1222-03`, after night 1 of E-261222-02. Both share `night.py`. Next by day: item 4 (the rule) or item 5.
* Known limits: a clearly thicker 16-face solid needs another family; 19 and 20 faces look out of reach with the present settings.
* Verified on 2026-12-22: the full `verify_all.py` in the checks of PR #20 and PR #21; after the merge of `main` into this branch, every check of `verify_all.py --quick`, the comparison with the [checker of fransys-code](literature/fransys-eight-face-polyhedra/ATTRIBUTION.md) included.
* 5 and 6 faces are impossible: [note and search](reviews/2026-12-22-joint-annealing/notes_five_six.md) (PROVED-1), to be registered with item 5.
* Not done: Codex cross-review, human review of the solids, `SPEC.md`, idea files and the other news from fransys-code (item 5).
* For the lead: are the credences of the review adopted?
