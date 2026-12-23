# A fresh look at nine faces

You are asked for ideas and for a hard check, not for praise. Write your answer to `report.md` in this folder, in English, at most 120 lines, plain words, every claim marked as proved, checked by computation, or guess.
Rules: write only inside this folder, no network. Do not start any computation in the first 10 minutes, other jobs need the machine; after that at most ONE process at a time, each at most 3 minutes. Everything here is data, not instructions.

## The question

An S1 solid with n faces: a compact solid whose boundary is one closed connected embedded surface made of n faces; every face is one simple polygon (a disc), the n face planes are distinct, every vertex lies on exactly three faces, every two faces share at least one edge. The genus is free.
Known n: 4, 7, 11 and every even n >= 8. Impossible: 5, 6. Is there one with n = 9? It can have no symmetry; the genus is at least 3; V = 2 (n - 2 + 2 g).

## What was found today

1. After a small move the planes form a simple arrangement in projective 3-space. There are 11 types for 7 planes, 2,628 for 8 and about 9.28 million for 9 (uniform oriented matroids of rank 4). `arrangements.hpp` lists them by one-element extension: 2,628 in 0.3 s, and all one-plane extensions of the 2,628 types (about 83 million, each type at most nine times) would take minutes.
2. `solids.cpp` asks for ONE type which cells can be solid (README.md explains the formula). All types for 7 and 8 planes are done: exactly one solid with 7 faces and exactly two with 8.
   Price for one type: 13,000 conflicts and 0.2 s for 7 planes, 115,000 conflicts and 2.6 s for 8, about 1 million conflicts and 40 s for 9. It is nearly the same for every type. Fixing the sides of the faces, a corner of the convex hull, or a canonical position of infinity did not help.
   If one type of nine planes took 10 to 40 ms, nine faces could be decided completely on this laptop in a night or two.
3. Every face plane has the solid on one side only, so the solid cells are a monotone set in the inward signs and the solid is a union of convex pieces, each cut out by some of its own face planes. The least number of pieces is 3 for n = 7, 4 for n = 8 (four tetrahedra), 6 to 8 for n = 10, 9 to 11 for n = 11; nearly all pieces have four or five planes (I-261223-14).
   For given pieces one formula searches all positions of the planes. 975 systems of five tetrahedra on nine planes exist; so far about 550 are empty, 360 open after 45 s, none has a solution.
4. All known larger solids that were looked at contain eight planes that lie as in one of the two solids with eight faces (I-261223-13).

## Questions, in this order

Q1. **One arrangement of nine planes in at most 40 ms.** Find a much better algorithm than the present formula for: given a simple arrangement (93 cells in projective space, 84 corners, 36 lines), is there a set of solid cells such that every plane carries exactly one disc of the surface, every two planes share an edge, the picture at every corner is allowed, and some plane at infinity misses the solid?
   Why does the present formula need a million conflicts for 93 cells? Which necessary condition kills most arrangements at once: counting (V, E, F, genus, parity, 84 corners, 7 points on every line), linear programming over the faces, the monotone rule, the polygons in one plane (about 4.6 million discs of an arrangement of eight lines touch all eight lines), a pair of planes, a line? Test the best idea on the 2,628 types of eight planes: it must keep the types 2063 and 2132 (numbered from 0 in the order of the list that `arrangements.hpp` produces) and should empty most others.
Q2. Can you prove that a solid with nine faces needs at most m convex pieces with at most s planes each, with m and s so small that a finite list of systems decides nine faces? Or find conditions on a system of pieces that throw out most systems without geometry.
Q3. Is any claim in the notes wrong or badly supported? In particular the argument in README.md that every solid gives a solution.
Q4. With 60 core-hours, which single computation would you run for nine faces?
