# E-261223-11: all arrangements of nine planes, second program

Pre-registration. Seen before it: the first program ([E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/)) had done 45 % of the list without a solution; the reviewer's program on 1,024 random extensions and on 1,210 arrangements of the list, none.

* **ROADMAP row / scores**: T 2 D 1 F 2 G 1 R 2, J 0, consolidate. Runs only if E-261223-10 ends without a solid and the owner wants the second answer.
* **Question**: does an independent program find a solid with nine pairwise adjacent faces in the same list?
* **Hypotheses moved**: H-261123-01 (nine faces).
* **H1 / H0**: the second program keeps at least one arrangement / none.
* **What is independent**: the search, written by Codex for its review before it saw ours: other branching, other face test, other cell sets. **What is shared**: the list, and `arrangements.hpp` (signs, cells, extension by one plane for the test of infinity). A fault in the shared part would not be seen here;
  the number of cells is checked for every arrangement, and the length of the list is the published number of classes.
* **Units**: 928 pieces of 10,000 arrangements. Piece c goes to process c mod SHARDS.
* **Controls**: 5 of the 40 relaxed problems of E-261223-10 before every piece, the next five each time, each one in both ways (stop at the first solution, count all). A wrong number stops the process. Before this plan all 40 gave the right numbers (180 solutions), and the program kept exactly the two arrangements of eight planes with a solid.
* **Outcomes**: *none*: two programs agree that no solid with nine faces exists; still UNSAT-SOLVER, because no proof is checked and the argument is PROVED-1 at most. *A solution*: all processes stop, `candidate-check`, tell the owner; the first program has then missed it, which is a fault to find first. *Stopped early*: only the share that was done.
* **Predictions**: P1 all controls right (0.98). P2 same answer as the first program (0.99). P3 between 40 and 60 core-hours (0.8).
* **Power**: complete for the list. **Proofs**: none. **Scenario move**: none for S0.
* **Budget**: about 48 core-hours at 18.5 ms each: 6 h on 8 cores, 8 h on 6. **Stop rule**: a solution, or all pieces done.
* **Follow-up tree**: none planned. A note is the owner's decision.

## Amendments
