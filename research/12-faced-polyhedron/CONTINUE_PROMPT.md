# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-26, evening: a session with the highest effort takes over)

* **Read first: the [briefing](reviews/2026-12-26-for-the-next-session.md)**: finds of the day, ten points that may be wrong, ideas in order, two questions of the owner. Then week plan item 6: judge, look for errors, correct the order, show the owner; after that item 7 (the hub). Item 8 is the site of fransys-code.
* Open `lab/2026-12-25`. `main` holds everything up to PR #31; newer commits are local until the owner says push. The release `state-2026-12-24` is older than PR #30; leave that of 2026-11-01 as it is.
* **Night 2 of [E-261225-01](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#3-night-2-2026-12-26-prepared) runs on 6 cores** (owner, 18:19), end about 03:30 on 2026-12-27: `bash research/12-faced-polyhedron/overnight/launch.sh 1225-01 status`. Beside it at most two processes, and no change to `beam.py`, `glue.cpp`, `blocks.hpp`, `grp.hpp`. Valid with at least 12 walks with a solid in `night2-control`.
* **After its end** skill `experiment-conclude`: the walks per place in the row `night2`; the manifests name the commit of night 1 (aa781132), night 2 ran on later ones; shards 8 and 9 (`ended rc=1`) are left from the first start. `SOLID WITH ...`: `candidate-check` first. Empty: the beam on 12 faces is parked, and a strategy review is due.
* **Outside git**: the folders of the two fresh sessions in `~/src/my/fresh-look-15` (scripts in `a/work`); the 3,350 types with 12 faces in `reviews/2026-12-25-blocks/state/s12.txt`; patched headers for `hubwalk.cpp` in `overnight/work/E-261226-03`.
* **Gluing search**: only the settings of the [final checks](reviews/2026-12-25-final-checks/README.md), never without `BURN`, never `EXC=12`. Before a long run `overnight/preflight.sh`.
* **Lean** ([page](lean/README.md)): 10 and 11 faces proved; next would be the [even rule](lean/EVEN_RULE.md), for the strategy review.
* **Owner decides**: a paper; the letter to fransys-code; a night with more units for E-261226-01; checked proofs for the list with seven and eight faces; the core limits in `PROTOCOL.md` §6 and §8b (they still say 10); the old row "nine faces 0.28" of the credence table; when Codex reads [rotations](../../proofs/rotations.md).
* **README and viewer** (the owner's rules): only the essence; "this project" or "I", never "we"; a new solid follows the [rules of the witness list](witnesses/README.md#rules).
* **Not checked**: no human has read the texts in `/proofs`. The whole test suite runs on GitHub with every PR, not on the lab branch.
