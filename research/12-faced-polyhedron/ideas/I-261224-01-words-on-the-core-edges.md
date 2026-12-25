---
id: I-261224-01
title: Words on the core edges - all known solids with 8, with 10 and with 11 faces have one and the same order of planes on four edges
date: 2026-12-24
status: tried
origin: [I-261223-16, I-261223-17]
---

**One line**: the other planes cross the edges ac, ad, bc, bd of the [core tetrahedron](I-261223-16-core-tetrahedron.md) in some order. Written as four words, this order is the same for all solids with 10 faces we looked at, and the same for all with 11, whatever program found them.

**Seen** (orders in floating point, exploratory, [`words.py`](../reviews/2026-12-23-fresh-look/words.py); equal up to the names of the sheets and the symmetries of the core):

| Faces | Solids | Words |
|---|---|---|
| 8 | 5 | 1: D U D U on all four edges |
| 10 | 16: new annealer 11, rule 4, stored 1 | 1, alternating |
| 11 | 39: 29 of the old engines, 10 of the new programs | 1: D D U D U U, D U D U U D x, x U D D U D U, D U U D D U |
| 12 | 16 stored, P1 and P2 | 1: D D U U D D U U on two opposite edges, alternating on the other two |
| 12 | rule in 10 orders of the sizes, new annealer 5 | 4, alternating; the new solids have words of the rule |
| 14 | 2 | 2, alternating |
| 16 | 12 of 112 stored | 1, alternating |

So there are three kinds: alternating (the rule), blocks of two (P1, P2), and the word of 11 faces. On ac and bd the word of 11 is the word of P1 with one pair of sheets left out; without another pair and x it is the word of 8.

**Necessary so far, not sufficient** (exact search on random planes that keep the word, [`wordtest.py`](../reviews/2026-12-23-fresh-look/wordtest.py)): 311 of 400 arrangements of 8 planes with the word carry a solid, 0 of 400 when the planes move freely. With 10 planes 0 of 178, with 11 planes 0 of 24. From 10 planes on the order inside the core counts as well.
**Tried, failed**: as starts of the annealer, 8 faces + one pair + x and 12 faces - one pair + x give no solid with 11 faces in 50 and 36 core-seconds, so nothing follows for 15. With the right planes of a solid with 11 faces and random cells it finds nothing in 50 core-seconds either: it is weak at finding the cells.

**Done on 2026-12-24** ([results](../reviews/2026-12-24-balanced-planes/README.md)): (1) beyond the word the solids share *balance*, see [I-261224-02](I-261224-02-balanced-planes.md). (2) The exact search with the symmetry works for 11, 12 and 16 faces on their own planes. (3) Two pairs of sheets show only seven different words in all known solids with 11, 12 and 16 faces. All longer words made of these seven: 122 for 11 planes, of which only the known one carries a solid; 1,763 for 13 planes and the 2,008 for 15 planes that contain the word of 11: no solid, but only a short look at each (about 93 and 34 balanced types per word).

**Next**: the search of I-261224-02 instead of more words.
**What would kill it**: a solid with 10 or 11 faces and another word, or no common structure in (1).

2026-12-25: closed. The list of seven pair words was too short: the known solids show twelve, so the lists of 1,763 and 2,008 words were not complete. The words stay in use as a filter for every two pairs of sheets ([programs](../reviews/2026-12-24-words-for-fifteen/README.md)).
