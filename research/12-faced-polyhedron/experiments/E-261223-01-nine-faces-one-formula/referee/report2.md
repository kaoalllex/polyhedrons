Round 2, SOUNDNESS.md unless named. No lost solid found. The intended assignment works.
Round 1 findings, including remaining repairs
1. Repaired at 5-7,13-14 (filling, finite affine action), with a new error at 13.
“A face is the part of P in its plane” is false in general. Other faces may cut that
plane H elsewhere. Use “X = closure_H(interior_H(P intersect H)).” Other planes
contribute only finitely many lines. Faces and hence vertices are permuted. A power
fixes an affine basis. Average the inner product after centering at the fixed centroid.
2. Repaired criterion in PLAN 40-41 and evaluate.py:178-195. The original control failed.
Partly repaired certification, certify.sh:6-26. Fresh builds clear overrides, require
zero solutions, solver exit 20, explicit verification and RESULT OK for nine faces.
At 14 an existing CNF skips compilation and generation. A stale .err can pass 15.
Use a fresh directory or authenticate the CNF, names, run parameters and source together.
At 11-12,23-26 pipelines mask errors. A missing bad proof gave cake_lpr “no such file”
and exit 0, accepted by 25. Require successful commands AND explicit “Checking failed”
for both controls, check pipeline statuses and hashes before deletion. At 24 say “first
1999 lines and a shortened final step” for long proofs. This changes more than one hint.
References partly repaired. REVIEW exists. Line 11 still lacks CONCLUSION.md. Line 123
should cite results/run2/*.log. REVIEW:21,32 claims completed reruns prematurely.
At inspection the logs did not establish both acceptances and tests. Mark pending.
3. Connectivity repaired at evaluate.py:95-102. My disjoint example now fails correctly.
Adjacency partly repaired at 191-193. Expected pairs come from the clauses being tested.
Deleting the missing pair (0,3) disjunction in memory gave zero errors for both groups.
Require exactly one positive disjunction per independently enumerated pair orbit and
compare all failed p indices to those for absent representatives. Original clauses matched.
Counts repaired at 118-119. “One sampled cell set per determinant assignment” is clearer.
4. Partly repaired at 63-78. Signs, active on absent regions, edge parity and the infinity
direction are correct. Add “variable 1 is true, s=1 means above, region masks omit p.”
67 needs “an odd permutation stabilizing the same four-set”. For forced.py C2,
[0124]=11814 and [0135]=-11814 despite odd sorting of the image (1,0,3,5).
69 needs “a signed equality literal or constant”. 74 needs “complement off u.on only”.
78 is false as a blanket statement. Say “Cells and regions share orbit representatives.
Transport point masks back and octant bits forward with reindexing. Infinity variables
are built per sorted pair. Reversing the pair reverses u.” C2 swaps 0,1 and sends mask
148 to 104 in that example. The two variables differ (onesat.cpp:166-173,184-189).
5. Repaired at 23-45,49-59,93-99,103-114,123 and L0(i). No mirror case missing.
58-59 say “h_p+h_Rp, h8 and h9 have only z,d components. Four zeros for C2, none
for C3.” At 89 replace “define” by “enforce edge implies odd parity” (cpp:215).
90 means local quadrants. At 94 choose a transverse polygonal path. At 99 y applies
only to face cuts. Both cuts use all outside flips. C3 signs and shifts agree with cpp.
C2 turn first by height, orient, sort, then swap later names. This preserves minus/plus
at 199 and gives positive at 200, A2, A3 and A0 implies A1 at 201. Heights cannot tie.
REVIEW and PLAN
REVIEW:13-14,27 and PLAN:40 reflect my tests. §1 was a separate session. At 20-21 distinguish
clarifications from gaps. I did not classify the 28/49 by cause. Old logs give totals
only. New tests change sampling and report the first fault. Say “failed the old control”.
REVIEW:31 example reproduced. Even CNF (1) with either “2 0 0” or “2 0 1 0” gave VERIFIED.
cake_lpr rejected both. lrat-check.c:129-164 accepts a completed positive hint prefix
without conflict or RAT hints when intro[pivot^1]=0 (empty pivot 0). Invalid hints can
still fail. Both accepted a genuine unit contradiction. PLAN:37-39 correctly drops run 1.
Local partial CNFs, three trials each, gave RESULT OK (11/8 solids). No full replay.
