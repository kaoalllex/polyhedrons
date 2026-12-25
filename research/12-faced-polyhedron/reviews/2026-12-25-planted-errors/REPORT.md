> Full report of the session that planted the errors (2026-12-25), unchanged. Its first paragraph is answered in the [README](README.md): the control with 11 faces was made with a widened copy.

# Would the controls of the nine-plane searches notice a rule that is too strong?

**First, outside the nine-face claim: the unchanged program 1 fails one new control, at eleven planes.** `search.hpp` unchanged, compiled as `Search<11>` (only `MAXN` raised to 11 in a copy of `arrangements.hpp`), on the planes of the known 11-face solid (`witnesses/s1_11_genus8.json`, the `_polished` file alike), all 55 pairs required, goal -4: **0 sets**, 808,608 nodes. The same run with `uint32_t cand` instead of `uint16_t cand` (search.hpp:67) gives 4 sets of genus 8, all in orientation class 204, the witness among them.
Cause: `cand` holds the 2(N-2) window starts of a line, 18 at N = 11, and `s.cand[l] = (1u << 2 * H) - 1` (search.hpp:133) is cut to 16 (clang: "changes value from 262143 to 65535"); with starts 16 and 17 missing, `corner()` forces corners to the front that need not be there (the leaf of the wide run keeps a start below 16 on every line, so it is this over-forcing, not an empty start set).
Smallest case: N = 11 is the first size that fails, N = 9 needs 14 starts and N = 10 exactly 16 (no warning; the 10-face solid is found, 16 sets). So the nine-face search and its controls are untouched, but the 11-face positive control of E-261223-10 (PLAN: "found on their own planes ... with 15 more solutions"; CONCLUSION) is not reproducible from the committed `search.hpp` (0 sets; 4, not 16, with the wider field). Repair: `uint32_t cand` or `static_assert(2 * H <= 16)`.

## Summary

1. 50 mutants, 29 of program 1 (`search.hpp`) and 21 of program 2 (`second.cpp`), each one plausible slip that makes one rule a little too strong, built and run on C1 (7 planes), C2 (8 planes) and C3 (the 40 relaxed problems), after both unchanged programs reproduced the recorded answers (arrangement 3; 2063 and 2132; 40 of 40 problems, 180 solutions).
2. C1-C3 catch 44. Of the 6 survivors, 3 are HOLES that really lose solutions lying exactly on the Euler bound (P1-18, P2-02, P2-04) and 3 are EQUIVALENT for the search that ran (P1-22 is weaker, not stronger; P1-25 and P2-17 skip orientation class 0, which is star-shaped, hence skipped anyway, in all 9,276,595 entries of the list).
3. Common cause: no control is tight for the Euler bound at nine planes. C3 runs at goal 1 while its 180 solutions have Euler sums 0, -1, -2, and program 2's goal for nine planes is never used by any control; six more slips of the bound are caught by one solid only, Szilassi's (C1).
4. New controls, passed by both unchanged programs: C4 (the 40 problems at each program's own goal -2, 21 genus-3 solutions on the bound), C5 (goals 0 and -1, 159 solutions on the bound), C6 (80 renamed and turned copies). C4 and C5 together catch all 3 holes and the 5 bound slips that only C1 caught (the sixth, P1-23, changes only the goal for seven planes); C6 catches the orientation slips.
5. For the claim: the mutants are hypothetical, the code that ran passes C4-C6 and the two programs agree, so "no nine-face solid" stays UNSAT-SOLVER. But until now no control tested the bound at genus 3, where a nine-face solid would first appear; that part rested on the argument (PROVED-1) and on the second program alone.

## Table

C1/C2: known solids lost (`lost both` = 2063 and 2132); C3: problems with a wrong count. Lines of the committed files. All results: computed, deterministic (not part of `verify_all.py`).

| Mutant | Rule | Line | Slip (too strong) | C1 | C2 | C3 | Verdict |
|---|---|---|---|---|---|---|---|
| P1-01 | R1 | search:55 | down-set stored under c instead of its opposite c^1 | crash | crash | timeout | caught by C1+C2+C3 |
| P1-02 | R2 | search:103 | cells with 4 positive planes also forced empty | lost 3 | lost both | 14 wrong | caught by C1+C2+C3 |
| P1-03 | R3 | search:45 | front half-circle of H-1 corners instead of H | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-04 | R3 | search:77 | position of a front corner taken on its first line for all three lines | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-05 | R3 | search:77 | corner forced front if it is in SOME remaining window, not in all | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-06 | R5 | search:73 | flood does not continue from newly reached walls | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-07 | R5 | search:97 | only the first good component of a face kept | ok | ok | 31 wrong | caught by C3 |
| P1-08 | R5 | search:72 | reach test forgets the last plane | lost 3 | lost both | 33 wrong | caught by C1+C2+C3 |
| P1-09 | R5 | search:96 | forced walls must be connected through forced walls only | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-10 | R4 | search:84 | wall forced as soon as its lower cell is not known solid | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-11 | R4 | search:98 | dropped wall: upper cell emptied when the lower is merely not solid | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-12 | R6 | search:71 | pair dead with one option left instead of none | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-13 | R6 | search:56 | reflex edges not allowed (convex only) | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-14 | R6 | search:56 | edges only on the first half of each line circle | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-15 | R6 | search:56 | inner side of the second plane read from the first | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-16 | R7 | search:91 | only-one rule fires with two options left | lost 3 | lost both | 38 wrong | caught by C1+C2+C3 |
| P1-17 | R8 | search:90 | Euler bound: prune at equality | lost 3 | ok | ok | caught by C1 |
| P1-18 | R8 | search:90 | Euler forcing: negative cells of weight exactly -slack forced solid | ok | ok | ok | **HOLE** (C4, C5 catch) |
| P1-19 | R8 | search:90 | Euler forcing: positive cells with w = slack forced empty | lost 3 | ok | ok | caught by C1 |
| P1-20 | R8 | search:105 | early Euler bound in go(): prune at equality | lost 3 | ok | ok | caught by C1 |
| P1-21 | R8 | search:61 | corner charges only for half of the corners ("both lifts counted twice") | ok | ok | 5 wrong | caught by C3 |
| P1-22 | R8 | search:61 | corner charged to a wrong cell (two planes swapped) | ok | ok | ok | EQUIVALENT, weaker |
| P1-23 | R8 | search:51 | GOAL rounded up once too often | lost 3 | ok | ok | caught by C1 |
| P1-24 | R9 | search:134 | last orientation class skipped | ok | ok | 1 wrong | caught by C3 |
| P1-25 | R9 | search:134 | first orientation class (no plane turned) skipped | ok | ok | ok | EQUIVALENT on the list (C6 catches) |
| P1-26 | R10 | search:114 | second branch repeats the first value | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-27 | R11 | search:127 | final test: one corner orientation never tried | lost 3 | lost 2063 | 38 wrong | caught by C1+C2+C3 |
| P1-28 | R12 | search:39 | wall adjacency of the first plane one-way only | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P1-29 | R12 | search:38 | options not linked to the walls of the second plane | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-01 | Q2 | second:234 | cells with 4 positive planes also excluded | lost 3 | lost both | 14 wrong | caught by C1+C2+C3 |
| P2-02 | Q4 | second:26 | goal for nine planes one lower | ok | ok | ok | **HOLE** (C4 catches) |
| P2-03 | Q4 | second:187 | search(): bound prunes at equality | lost 3 | ok | ok | caught by C1 |
| P2-04 | Q4 | second:199 | search(): bound after a rejection prunes at equality | ok | ok | ok | **HOLE** (C5 catches) |
| P2-05 | Q4 | second:179 | finish(): positive cells forbidden below the goal too | ok | lost both | 32 wrong | caught by C2+C3 |
| P2-06 | Q4 | second:175 | solve(): selection allowed only strictly below the goal | lost 3 | ok | ok | caught by C1 |
| P2-07 | Q4 | second:210 | weights without the corner charges | ok | ok | 19 wrong | caught by C3 |
| P2-08 | Q4 | second:189 | last negative cell never branched in search() | lost 3 | lost both | ok | caught by C1+C2 |
| P2-09 | Q5 | second:143 | forbidden corner declared once the two-plus cells are decided | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-10 | Q6 | second:76 | wall adjacency: the previous wall never compared | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-11 | Q6 | second:80 | reached planes recorded on one wall of a pair only | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-12 | Q6 | second:107 | only the first component of possible walls tried | ok | ok | 30 wrong | caught by C3 |
| P2-13 | Q6 | second:110 | complement of the forced walls must be connected at every node | ok | lost both | 30 wrong | caught by C2+C3 |
| P2-14 | Q7 | second:150,163 | edge looked for on half of each line circle | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-15 | Q7 | second:153 | reflex edges not allowed (mixed quarters must be empty) | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-16 | Q8 | second:206 | last orientation class skipped | ok | ok | 1 wrong | caught by C3 |
| P2-17 | Q8 | second:206 | first orientation class skipped | ok | ok | ok | EQUIVALENT on the list (C6 catches) |
| P2-18 | Q3 | second:238 | corners of a cone: copy-paste sign on turned planes | lost 3 | lost 2063,2132 +71 | 40 wrong (+1) | caught by C1+C2+C3 |
| P2-19 | Q1 | second:242 | down-set of a rejected cell with inverted sides | lost 3 | crash | crash | caught by C1+C2+C3 |
| P2-20 | Q9 | second:131 | test for infinity: fourth plane read from the consumed z | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |
| P2-21 | Q10 | second:175 | branch: rejection tried only when selection is over the goal | lost 3 | lost both | 40 wrong | caught by C1+C2+C3 |

Rules, program 1: R1 closure, opposite of a solid cell empty; R2 three positive planes or fewer; R3 front corners, windows of H corners; R4 walls dropped, forced, equal cells; R5 one connected face reaching all planes; R6 a possible edge for every pair; R7 the only possibility left; R8 Euler sum; R9 orientations skipped; R10 branching; R11 final test (controls only); R12 tables of walls and options.
Program 2: Q1 closure; Q2 three positive planes or fewer; Q3 opposite corners (`block`); Q4 Euler sum; Q5 forbidden corner; Q6 connected faces, final complement; Q7 a possible edge for every pair; Q8 orientations skipped; Q9 test for infinity (controls only); Q10 branching.

## Survivors

* **P1-18, HOLE.** `NEG[slack]` forces a negative cell solid when leaving it empty would bring the bound exactly to the goal, so only solutions on the bound are lost. C3 never reaches the bound, C2's solids lie one below it (-2 < -1), and on Szilassi's path the case does not arise. It loses 3 of the 21 genus-3 solutions of C4 (problem 3: 3 of 4, problem 26: 2 of 4) and solutions in 26 of the 80 lines of C5.
* **P2-02, HOLE.** C3 takes the goal from the file and C1/C2 use the constants for 7 and 8 planes, so `n==9?-3` is invisible. At its own goal it loses all 21 genus-3 solutions of C4: exactly the genus (g >= 3) at which a nine-face solid would first appear.
* **P2-04, HOLE.** After a rejection it prunes when `e+left` equals the goal. That loses a solution S only if no blocked negative cell is still counted in `left`, every remaining negative cell lies in S and S has no positive-weight cell outside `in`; rare, so C4 passes, but real: in C5 it loses 9 solutions on the bound in 5 lines (goal 0: problems 4, 12; goal -1: problems 1, 12, 30).
* **P1-22, EQUIVALENT (weaker).** Where the swap matters the corner is charged to the cell m with P(m) = P(l) + {q, r} instead of the lowest cell l. For every up-set S (Lemma 4) [l in S] <= [m in S], so the computed sum is at most the Euler characteristic and every cut stays valid (PROVED-1). C4/C5 report extra sets of higher Euler sum, never a lost one.
* **P1-25 and P2-17, EQUIVALENT on the list.** All 9,276,595 entries contain the all-negative cell (computed with the cells of `arrangements.hpp`, which `shared_check` checked against Gordan's theorem), so class 0 is star-shaped and both programs skip it anyway (Lemma 6). On an arrangement without that cell the slip loses solids, and C6 catches both (41 of 80 lines). Class 255 is live in 4,379,243 entries; skipping it (P1-24, P2-16) was caught by problem 16 of C3 alone, C6 catches P1-24 in 41 lines (P2-16 not run on C6).

## New controls (both unchanged programs pass all three)

* **C4, own goal.** The 40 problems of `controls.txt` (same `open`) at the goal each program sets for nine planes (`GOAL` of `Search<9>`, `goal` of `Test::make`); wanted 4, 8, 4, 4, 1 at problems 3, 21, 23, 26, 30, else 0. Needs a small driver per program (`P1C3 own`, `C4P2` in the script), since both production drivers take the goal from the file. Catches P2-02, P1-18, P1-17, P1-19, P1-20, P2-06. 4 s and 45 s.
* **C5, tight goals.** The same problems with goal 0 and with goal -1 written into the file (80 lines, 255 solutions, 105 + 54 of them on the bound); `solids9` and `second` run it as they are. Catches P2-04, P1-18, P1-17, P1-19, P1-20, P2-03, P2-06, P1-24. 6 s and 50 s.
* **C6, renamed and turned copies.** Each problem twice, planes renamed i -> 8 - i and turned so that its first solution lies in class 0, then in class 255 (80 lines, 360 solutions); existing drivers. Catches P1-24, P1-25, P2-17. 7.5 s and 74 s.
* The wanted counts come from the Euler sums of program 1's 180 solutions; program 2 reproduces every count on its own. The controls test the binary, not the piece, so once per binary (or a fifth per piece, as program 2 does with C3) is enough.

## Run, not run

* Run (shared laptop, `nice -n 19`, one process at a time): all 50 mutants on C1-C3; C4-C6 on both unchanged programs, the 6 survivors and P1-17, P1-19, P1-20, P1-23, P1-24, P2-03, P2-06; the star-shaped check of classes 0 and 255 on the whole list; the 10- and 11-face witnesses with program 1.
* Not run: any mutant on the list itself; C4-C6 on the other 37 mutants (all caught by C1-C3); mutants of the shared parts (list, cells, `Extender`), of the drivers and runners; combinations of slips; slips that make a rule weaker. Program 2 cannot be built for 10 or 11 planes (fixed 186-cell bit sets). No human has checked the equivalence arguments.
* `run_mutants.py REPO WORK [--only ...] [--new]` rebuilds every row and the C4-C6 columns; results are cached in `WORK/<mutant>/result.json`.
