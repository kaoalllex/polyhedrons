# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-26: items 1b (night 1), 2, 3 and 4, E-261226-01 and E-261226-02 are done; night 2 is stopped half-way)

* Open `lab/2026-12-25`. `main` holds everything up to PR #31; newer commits are local until the owner says push. `verify` runs on GitHub for a PR and for `main`, not for a push to a lab branch. The [release `state-2026-12-24`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-12-24) is older than PR #30 (leave the release of 2026-11-01 as it is).
* **Night 2 of [E-261225-01](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#3-night-2-2026-12-26-prepared) is stopped after 70 of 720 units**, nothing lost; the owner starts it again: `bash research/12-faced-polyhedron/overnight/launch.sh 1225-01 start 8`, about 6.9 h. First look: the same command with `status`. Valid with at least 12 walks with a solid in the row `night2-control`; then the walks per place in the row `night2`. Shards 8 and 9 (`ended rc=1`) are left from the first start of night 1. The manifests name the commit of night 1 (aa781132); night 2 runs on later ones, `beam.py` unchanged since 7b3e9733.
* **[E-261226-02](experiments/E-261226-02-missing-pairs-as-temperature/CONCLUSION.md) passed its gate**: walks led by the number of missing pairs find solids with 11 faces from random planes. Next: a plan for 15 faces with its own control. Two blind sessions looked at the solids beside it; their folders are in `~/src/my/fresh-look-15`, the reports are not in the repository yet.
* **Then** skill `experiment-conclude`. A solid with 15 faces (`SOLID WITH ...` in the status): `candidate-check` before anything else, strongest model. A control solid refused by the exact checks: first a fault of the checker, as in night 1. An empty night 2 parks the beam on 12 faces.
* **[E-261226-01](experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md) is concluded**: no solid with 13 or 15 faces, both controls valid. The way to 13 is closed for planning. **Owner decides** whether 15 gets a night with more units (advice: the strategy review decides).
* **What is new**: all known solids with 11 faces are one shape, the beam uses one sheet of each plate ([page](reviews/2026-12-26-why-the-beam-fits/README.md)). Item 2 was stopped by its kill rule, item 4 passed. After night 2 a strategy review is due.
* **Item 5 (Lean), first session done**: [definition, proof for 10 faces, tests](lean/README.md). Second session: open `lean/PairwiseAdjacentFaces/Definition.lean` **before** the README and `Tests.lean`, write down in plain words what it says, clause by clause, and only then compare with S1 in `SPEC.md`. A clause that reads differently: report it, do not repair it silently. Then the lead decides on the even rule in Lean.
* **Before every hand-over of a long run**: `bash overnight/preflight.sh experiments/<ID>-<slug>` (skill `overnight-run-script`). It has passed for night 2.
* **Only the settings of the [final checks](reviews/2026-12-25-final-checks/README.md)**: without `BURN` every walk begins at the same planes, and `EXC=12` loses the known solids. The 3,350 types with 12 faces are in `reviews/2026-12-25-blocks/state/s12.txt` on the laptop, outside git.
* **Codex** (gpt-6-astra high) reads the one page [rotations](../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed (the owner starts it).
* **Low priority**: the scan with a threefold rotation and half-turns for 15 planes is about half done (state in the same folder `state/`).
* **Laptop**: at most seven cores while another session computes; agree on the load with it by message.
* **README and viewer** (the owner's rules): only the essence; "this project" or "I" (the owner is the author), never "we"; the rating is measured by [`scale.py`](../../images/scale.py); a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Owner decides**: the letter to fransys-code; checked proofs for the list with seven and eight faces; whether `PROTOCOL.md` §6 and §8b get the new core limits (they still say 10); the row "nine faces 0.28" of the credence table, older than the complete search.
* **Not checked**: no human has read the texts in `/proofs`; Codex has read all of them except [rotations](../../proofs/rotations.md). The whole test suite runs on GitHub with every PR.
