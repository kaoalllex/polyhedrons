# Nine faces, second report

[Proved] Deductions below are from the revised text and source. I found no rule that loses a solid.
[Checked by computation, round 1] I reuse the recorded counts. I ran neither search nor the revised checker this round.

1. GAP — Fact 3, “Normal form” (old 3, partial). Why do nine fixed positions suffice?
   For n = 5 through 9 let f_i and g be the individual and global flips modulo two.
   The matrix of changes has rows acting by g + f_a + f_b + f_c + f_d. By “Counting” its kernel
   consists of constant f with g = 0. Thus the rank is n.
   Take the first n independent rows in lexicographic scan order, as Shape does. Setting these signs
   positive uniquely fixes the effect of the flips on the given string. This also proves the base case.
   For clarity, after fixing r the comparison is x(abri)x(abrj)x(abij). Flips of the remaining labels
   cancel, and flipping a or b reverses every comparison. Thus equivalent maps give corresponding orders.
   The symmetry count and e/2 are correct. In line 69 say “both values for each unforced sign”.
   Two equal terms force the third opposite. Relations with the new label in the fixed pair are tested last.

2. WORDING — §4, “every set” (old 1, substance repaired). Say “every surviving leaf reached on the main list”.
   Program 1 can reject a fully decided assignment in prop before output. Program 2 counts before horizon
   and stops that arrangement at its first pass. The two zeros justify the conclusion even with this stop.
   In run_all.py:76–87 include before_infinity in the checked tuple and sum over pieces. A repeated record
   now counts twice in this total alone. This does not affect the saved zeros.

3. WORDING — §4, rules (old 2 repaired). Lemma 5(b,c), both corner rows and the opposite lift agree.
   Explain 93 by stating that shared_check.cpp checks 186 cells per entry. In the connectivity row say
   “one component of possible walls contains all forced walls and reaches every other plane”.
   A different component reaching the other planes would not suffice.

4. WORDING — Replay (old 4, skipping fixed). Specify a clean Git checkout, move both results directories
   outside it, and wait for the first job to finish before launching the second. The launcher detaches
   and refuses unrelated changes. State that the counters need 64-bit long.

5. WORDING — §5 and REVIEW.md (old 5, false success fixed). The worker, length, padding and positive
   count checks close the reported hole. Describe the four specific injections. The linked log shows
   those and the good run, without the bad-input runs. Add their output or narrow the citation.
   “Wrong input” is too broad. atoi accepts “1x”, and SPOIL=copy, sign or drop assumes ≥4,000,001 entries.
   Parse the whole argument and guard the injection indices if claiming malformed input is handled.

6. WORDING — Scope and credit (old 7, 8 largely repaired). The labels and conditional conclusion are right.
   Replace “all ... types of arrangements” in the root row and “each way” in the introduction with
   “all abstract sign types in general position, before choosing infinity”. Mention the shared infinity
   test and checksum too. The former ran on controls only in these nine-plane runs.

7. WORDING — §5 and REVIEW.md (old 9, partial). The control and seed counts are clear. Add that the 928
   pieces include the 185.4-second pilot excluded from the 45.3 manifest core-hours. REVIEW.md fairly
   summarizes the objections. Qualify “all nine worked in” and say “the reviewer found no way to lose a solid”.

[Proved] Old 6 is repaired. The minimal dependence, boundary limit in Lemma 6 and doubling argument suffice.
ACCEPT AFTER THE REPAIRS
