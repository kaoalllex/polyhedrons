# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-22, both solids published; two nights ready)

* Open `lab/2026-12-22` (from `main` after PR #20, not pushed). Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* Decided by the owner ([record](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22)): the spectrum problem as target, both solids public in the repository and the viewer, two nights on 15 to 20 faces, one on 9 to 11, the note postponed.
* **Item 1 is done**: both solids are live, the viewer lists our models first (rule in `witnesses/README.md`).
* **Viewer**: PR #21 (`viewer/2026-12-22`) opens the page on the 16-face solid, adds four solids by fransys-code and reworks the page. A further commit of that branch, the Holes mode (lights off, a loop of light through every hole), waits for the owner's word to be pushed. The owner decides on the merge. After it, while no night runs, merge `main` into this branch and run `trace.py` (both change `map/graph.*`).
* **Item 2**: [E-261222-02](experiments/E-261222-02-fifteen-faces-by-merging/README.md), pilot done, no near-miss at 15 faces. The owner starts night 1 (8 h, ten cores) with `bash research/12-faced-polyhedron/overnight/launch.sh 1222-02 start`. The morning steps are in its README.
* **Item 3**: [E-261222-03](experiments/E-261222-03-nine-to-eleven-faces/README.md) (9 to 11 faces) is ready too; the same command with `1222-03`, after night 1 of E-261222-02. Both share `night.py`. Next by day: item 4 (the rule) or item 5.
* Known limits: a clearly thicker 16-face solid needs another family; 19 and 20 faces look out of reach with the present settings.
* Verified on 2026-12-22: the full `verify_all.py` in the check of PR #20. Since then: documents, the new experiments and one more check, a comparison with the [checker of fransys-code](literature/fransys-eight-face-polyhedra/ATTRIBUTION.md) (passes).
* 5 and 6 faces are impossible: [note and search](reviews/2026-12-22-joint-annealing/notes_five_six.md) (PROVED-1), to be registered with item 5.
* Not done: Codex cross-review, human review of the solids, `SPEC.md`, idea files and the other news from fransys-code (item 5).
* For the lead: are the credences of the review adopted?
