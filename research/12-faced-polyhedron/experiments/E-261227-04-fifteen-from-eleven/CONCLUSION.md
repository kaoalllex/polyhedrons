# E-261227-04: conclusion

* **Result**: no solid with 15 pairwise adjacent faces in 60 core-hours of growth with a half-turn from the known solids with 11 and 12 faces (NUMERICAL). The same programs, given the same time and no hint, find solids with 16 faces: **18 solids, 13 face maps that were not known** (EXACT, [solids](results/solids/16-faces.json), in `verify_all.py`; V 112, E 168, 21 holes each).
* **Runs**: laptop, 6 to 8 cores, from the evening of 2026-12-27 to 06:58 of 2026-12-28, about 72 core-hours, stopped several times to change the program (eleven amendments in [PLAN.md](PLAN.md), each committed before its runs). At each of about six restarts up to eight units in flight were dropped; what they had found stays in the pools, but they are in no record.

| From | To | Core-hours | Solids | Fewest missing pair orbits |
|---|---|---|---|---|
| 7 and 8 faces | 11 | 0.5 | 7 | 0 |
| 8 | 12 | 2.6 | 39 (20 with 10 holes, 19 with 8) | 0 |
| 12, hint: solids that sit inside 16 | 16 | 5 | 4 | 0 |
| 12, the general list | 16 | 3.7 | 14 | 0 |
| 11 and 12, all amendments | 15 | 47 | **none** | 1 |
| 12, the solids that sit inside 16 | 15 | 3.6 | **none** | 2 |
| 12, the general list, exactly as for 16, once for each position of X | 15 | 9.7 | **none** | 1 (5 of 7 pairs on the side of X), 2 (3 of 7), 2 (1 of 7) |

* **Controls**: 11 faces passed (4 of 8 units with solids, all exact). 16 faces failed in the first plan (3 units), passed with the axis pattern, then also without any hint. So the size of 15 faces is within reach of the method.
* **What was learned** ([I-261228-01](../../ideas/I-261228-01-pattern-on-the-axis.md)): the edges on the axis of the half-turn and their ends are a short code; with a right code solids with 11, 12 and 16 faces come hundreds of times as fast (11 and 12 faces) and about fifteen times as fast (16). A wrong code shows after a dozen families: the same pairs are missing in all of them. X with 15 faces has more than one possible position; the nearest state, code 3546435 rrcrccr with 5 of 7 pairs on the side of X, has one missing orbit in 260 families, always X with the sixth pair.
* **Near misses**: those 260 families are only ten different solids, closed, embedded, 17 holes, 103 of 105 pairs adjacent (EXACT, [file](results/near/15-faces-103-of-105.json), in `verify_all.py`; not S1). The near miss of 2026-12-27 is an eleventh with the same numbers and another code, 2461354 crccrcr with 3 of 7; there X lacks the second pair. So in all eleven it is the face X that is short of one pair.
* **Prediction vs outcome**: control with 11 faces passes (95 %), yes. A solid with 16 faces (45 to 70 % in five amendments), yes, from the fifth amendment on. One missing orbit with 15 faces (75 %), yes, by a wall. From 11 to two missing orbits (70 %), yes; to one (35 %), no. Children among the first ten codes (80 %), one of them, yes; aimed mutations three times better than chance, no, by a factor of 80. A code with 15 faces that lacks different pairs at one missing orbit (50 %), no. A solid with 15 faces (4 to 15 %), no.
* **What may be claimed**: the table with its labels; that 16-face solids exist with 13 face maps outside the list of the known family. **What may NOT be claimed**: that solids with 15 faces do not exist, with or without a half-turn; that the new maps are a second family (whether walks connect them with the known one was not tried); that the list of codes with 12 or 16 faces is complete.
* **Hypotheses**: H-261222-01 (15 faces) weaker for solids with a half-turn, open. H-261222-02 (16 faces outside the known family) stronger, open until the walk is tried.
* **Verdict**: 15 faces **LOW-YIELD**@60 core-h, half-turn, grown from known solids with 11 and 12 faces, control with 16 faces valid; the axis code: **FOUNDATION** for every search with a half-turn.
* **Next step** (strategy review): a rule for the codes that are possible with 15 faces, on paper first; the last step from one missing orbit is not the place to spend nights.
* **Rows updated**: STATUS 3cr, ROADMAP items 21 and 22, both hypotheses, experiment-log (2026-12-28).
