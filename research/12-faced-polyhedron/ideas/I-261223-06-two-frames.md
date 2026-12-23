---
id: I-261223-06
title: Two frames - every known solid with eight or more faces is 4 + 4 + r
date: 2026-12-23
status: open
origin: [E-261223-01, E-261222-04]
---

**Frame.** Take four face planes with outward vectors w1..w4 and the plane at infinity w5 = (0, 0, 0, 1), any four of the five independent. They have one relation c1 w1 + ... + c5 w5 = 0. Write any other
face plane as e = x1 c1 w1 + ... + x5 c5 w5; the five numbers x are fixed up to one common summand, so their order means something. The sign of det(e, wi, wj, wk) is given by the order of the two numbers
that are left out, so the order says how e lies relative to the ten points of the five planes. The four planes are a frame if all other face planes have the same order or exactly the reversed one.

**Observation** (exact signs, 62 solids tested with 8, 10, 11, 12, 14, 16, 18, 24 and 32 faces): every one has two frames without a common plane, so n = 4 + 4 + r; 46 have one such pair, the 16 older solids with
12 faces two. Szilassi's solid (7 faces) has no frame. In the even solids with one pair the other r planes have two types, half and half. In 17 of 18 solids with 11 faces (16 of them one family) the other three
planes have one and the same type.

**Use.** Keep the eight frame planes of a solid with 11 faces and add five planes instead of three: 13 faces. The frames fix 126 signs, every further plane 20 more, and the cells of the frame planes can be kept.
First program and runs: E-261223-02.
