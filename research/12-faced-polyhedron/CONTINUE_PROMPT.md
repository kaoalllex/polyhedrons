# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-26, night: week plan item 6 is done, the order of items 7 to 13 is new)

* Open `lab/2026-12-25`, nothing pushed since PR #31. **Push, PR, merge and release wait for the owner's word** (item 7); then `verify_all.py --quick` once before the push.
* **Next**: item 8 (12 faces with 7 holes) and item 9 (night for 15 and 13 faces), both [E-261226-04](experiments/E-261226-04-annealing-without-filters/PLAN.md). First read its second part (`bash research/12-faced-polyhedron/overnight/launch.sh 1226-04 status`; outcome in the PLAN, amendment 1, if already written there), then write amendment 2, commit it, 50 min by the session, the night by the owner.
* Any solid with 13 or 15 faces, or with 12 faces and 6 or 7 holes: `candidate-check` first, everything else stops.
* **The find of the day**: 12 faces, 8 holes, all 66 pairs ([witness](witnesses/README.md#s1-with-12-faces-genus-8-provenance-and-scope), [page](reviews/2026-12-26-judgement/README.md)). The shape on the site was chosen by the owner; the numbers (12, 8, 52, 78) are not new, all 66 pairs may be. Never call it the strict problem.
* **The hub** is a good place to search (13 solids against 1 without it), not an explanation.
* The owner lets the session use 8 cores by day. Longer runs than 50 min start with the owner: `launch.sh CODE start 8`. It refuses a tree with changed or new files.
* **Outside git**: raw solids in `overnight/work/E-261226-04`; `~/src/my/fresh-look-15`; the 3,350 types with 12 faces in `reviews/2026-12-25-blocks/state/s12.txt`. Two folders `E-261119-02-.../attempt_*` are untracked and not mine.
* **Gluing search** (item 12): only the settings of the [final checks](reviews/2026-12-25-final-checks/README.md), never without `BURN`, never `EXC=12`.
* **Owner decides**: publication; a paper; the letter to fransys-code; whether to tell the author of the page orchidpalms.com that the solid there has 60 of 66 pairs; the core limits in `PROTOCOL.md` §6 and §8b (they still say 10).
* **README and viewer**: only the essence, "this project" or "I", never "we"; show the owner variants of a shape before a commit ([`look.cpp`](reviews/2026-12-26-judgement/look.cpp) makes them).
* **Not checked**: no human has read `/proofs` or the Lean definition. `verify_all.py --quick` has not run since the changes of 2026-12-26, only the checks they touch.
