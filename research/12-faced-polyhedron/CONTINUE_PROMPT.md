# Prompt to continue this research in a new session

The standing rules are in the root `AGENTS.md` (Codex) and `CLAUDE.md` (Claude Code).
The `session-handover` skill updates the handover block below.

---

Continue the 12-face research in `research/12-faced-polyhedron/`.

Use the handover below and follow `PROTOCOL.md` §8 to choose and carry out the current stage.

## Hand-over (2026-12-22 evening, a solid with 24 faces and a rule)

* Open `lab/2026-12-22` (local commits, not pushed). Order of work: [week plan](ROADMAP.md#week-plan-for-new-face-counts-2026-12-22).
* **New: a closed polyhedron with 24 pairwise adjacent faces, genus 55** (S1, EXACT, [STATUS 3bx](STATUS.md)), and one [rule](experiments/E-261222-04-the-rule/README.md#the-rule) for 8, 16 and 24 faces. Not published, not in the viewer.
* **Running**: night 1 of [E-261222-02](experiments/E-261222-02-fifteen-faces-by-merging/README.md), started by the owner 2026-12-22 16:27, eight processes, 80 core-hours. `launch.sh 1222-02 status`; the morning steps are in its README. Its `results/` are not committed yet.
* **Item 4, session 2**: write the cells of the three solids as one pattern in k ([sections](experiments/E-261222-04-the-rule/results/sections.txt)) and prove it for every even k (H-261222-05). Or 32 faces: `cells.cpp` and `cells.py` there work up to 64 planes; a first look (two plane sets, 5 annealings, 5 core-minutes) had no hit, lowest energy 7.4.
* **Item 3**: [E-261222-03](experiments/E-261222-03-nine-to-eleven-faces/README.md) (9 to 11 faces) is ready, `launch.sh 1222-03 start 8`, after night 1. Item 5 (ledgers) is done.
* **Item 4b** (owner, 2026-12-22): polish the 24-face solid, then its page in the viewer (README of E-261222-04, Next, 3); publish after the owner's yes; `witnesses.json` has no entry for it yet.
* Item 6 (letter to fransys-code) waits for the owner's yes; its draft does not mention 24 faces.
* Checked: the new entry of `verify_all.py` alone and the external checker on the 24-face solid. The full `verify_all.py` was not run after the change; it runs in the PR.
* For the lead: STRATEGY §1, `CLAUDE.md` and `AGENTS.md` still list 4, 7, 8, 11, 12 and 16 as the known n. Should the rule (n = 8m, a proof) become the focus? E-261101-08 can close. Are the credences of the review adopted?
