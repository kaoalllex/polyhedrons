FIX FIRST — solids9.cpp:19 [checked by computation]

- [Checked by computation] I requested [99999,100001) from list9_first_100000.bin. Exit status was 0. It reported last=100001, arrangements=1,
  solutions=[], 40 controls, 0 wrong, 180 hits.
- [Proved] A short read breaks the loop and prints the requested end. A missing tail can pass as an empty result. Line 18 also ignores seek failure. A
  wrong range can have the right length. Line 17 only counts errors.
- [Proved] Require successful opens, seek and every read, 40 passing controls and exactly TO-FROM records. An external guard can check these and range
  contents. The runner was not supplied. Check the write and close at planes9.cpp:47 or verify the file against the generated keys. Before claiming none,
  require disjoint full coverage of [0,9276595) with no failed pieces.

## Can search.hpp lose an S1 solid?

- [Proved] Under the stated input and complete reads, all six rules preserve every S1 witness, up to opposite lift.
- [Proved] Three distinct incident planes must have independent normals. Otherwise all three edges lie on one line. The vertices vary continuously.
  Triangulate each simple face. Small moves keep its triangles oriented and its diagonals internal. Disjoint simplices stay apart by compactness, and
  incident ones keep their local order in the face, along each fold and on small vertex links. This preserves embedding. Avoid the finitely many
  determinant zero sets, including triples with infinity. Alternatively tilt infinity slightly. Compactness leaves a positive margin in the chosen lift, so
  the whole solid stays finite.
- [Proved] Lines 25–45 and arrangements.hpp:82–94 recover both lifts. Every pointed chamber has a corner. All sign choices at a triple occur locally.
  Conversely, if all sign choices on some coordinates occur with the rest fixed, their convex cone projects into every orthant, hence contains zero in
  projection by separation. This gives the common stratum. One-bit changes give the walls and the line cycles.
- [Proved] Rule 1. Each face has a constant inward side. In the sphere lift a generic shortest arc to a superset crosses only towards inward sides, so
  cannot first leave the solid. Lines 54–55 build UP largest first. Opposite cells reverse inclusion, giving DN. `solid` and `empty` at 69–70
  enforce these closures. Only `solid` also excludes antipodes. Both reject contradictions.
- [Proved] Rule 2. At 103, extend at most three good signs to a triple. At both opposite triple points there are incident cells satisfying those signs.
  Upward closure forces both points into the closed solid. `corner` at 74–78 marks the finite side, empties the opposite star, and intersects possible
  half-circle starts. Exactly H consecutive corners are positive on a generic line circle. Only corners in every remaining window are inferred. Marking
  before pushing prevents duplicates. A real infinity survives every step.
- [Proved] Rules 3–4. A lifted polygon interior is connected across segments by paths avoiding triple points. A genuine edge contains an open arrangement
  segment. Its four quarters have one solid or one empty. Lines 38–43,56,65 index both cases with the two correct incident regions, in both lifts.
- [Proved] In `prop` at 83–87 a solid lower or empty upper cell precludes a face. A forced wall has solid upper and empty lower. Dropped walls require
  equality, enforced at 98 and on later decisions at 84,87.
- [Proved] `good` and `flood` at 71–73,95–98 keep every component reaching each required pair unless forced walls pin one. Two viable pieces both survive while
  unpinned. `drop` erases only options using the discarded region. A new forced wall or changed option on another plane need not wake its flood. That delays pruning.
- [Proved] An option can be spurious while its walls are optional. At 107 two forced walls of one option fix three quarters. Closure fixes the fourth, so `done` implies a
  real edge for required pairs. At 91–92 the sole option forces the same assignments. Open pairs start `done` at 133, need no edge and cannot trigger ctz(0).
  Zero required options set dead before the singleton scan. A surviving unresolved option has an undecided relevant quarter, since known incompatible walls
  were dropped. Thus 113 cannot lose a hit.
- [Proved] Rule 5. Interior strata contribute the negative of the relative Euler sum with signs +,-,+,- from dimension 3 to 0. This is boundary Euler
  characteristic minus solid Euler characteristic, equal to 1-g by doubling. A stratum is interior exactly when its least incident cell is solid. Lines
  59–63 charge it once, including the reverse subset order at 61. Trivalence and Euler give E=21+6g. Then E>=36 forces g>=3, hence goal=-2.
- [Proved] Lines 83,86,90,105 count each decision once, including pending ones in the early bound. `sum+left` assumes all unknown negatives and no positives.
  Omitting a negative or taking a positive costs its magnitude. Negative slack rejects. A cost above slack forces the opposite decision. Earlier deductions
  in that pass cannot invalidate a forced choice from the old bound. A clash kills only an impossible branch.
- [Proved] Lines 102–114 copy state, reset shared `qi` and `qo` lengths, `planes` and `dead` on entry, and try both values. Parents never reuse scratch after descent. Each
  queue gets at most 186 entries per call, even on failure. The choice scores only change order. Line 112 reports only complete assignments.
- [Proved] At nine planes 58 regions and 56 options fit 64 bits, 14 starts fit 16, 36 lines fit signed bytes. The 186 cell and 168 corner indices fit 16
  bits. Absolute weight sums are <=186+522+504+168=1380. A chamber has <=9 facets, <=21 edges and <=14 vertices, so individual weights fit VM=30.
- [Proved] Rule 6. At 134 opposite lifts complement sigma. Exactly one has its last bit clear. If idx[sg] exists so does its opposite, the all-good cell.
  Every point sees it by Rule 1, forcing genus zero. A sphere cannot contain the required K5 of any control either, since the face adjacency graph embeds
  on the surface.
- [Proved] Lines 118–132 count the two disc lifts, reject a majority pattern with six incident edge rays and ask for an infinity extension with the actual
  corner signs. A true vertex has only three rays and its local pattern is monotone in inward signs. The actual infinity supplies those signs.
  At a triple the sign at 130 is the determinant sign corrected for the chosen lift. The driver at 20 emits even failed leaves.

## Does the list cover every type?

- [Proved] Delete plane nine. On each old line slide its crossing next to an old one without crossing another. arrangements.hpp:38–43 tries both sides and
  signs there, with sorting parity. Lines 48–77 intersect patterns, force only unanimous bits, restore both trails and branch both ways modulo the new
  sign. Any relabelling or side choice on the deletion carries over to the extension.
- [Proved] These line tests also suffice for uniform rank four. They give the three-term sign relations with an old fixed pair. For a fixed pair containing
  the new plane, contract its old mate on those six elements and dualize. In rank two the known relations through the new element order the other four
  transitively after reorientation, giving the missing relation. This uses the uniform chirotope criterion.
- [Proved] planes9.cpp:12–22 sums symmetric neighbour data on opposite-cell pairs. Names merely permute them, side changes flip fixed bits and a mirror
  swaps lifts. Collisions only enlarge ties, fully permuted at 37. At 28–31 multiplying the three pair equations fixes t, then f0=1 fixes f1,f2. The first
  two triple equations fix f3*f4 and thus g, then every remaining side. Thus normalization is unique even for mirrors. The sets at 43–45 compare all 126
  bits under locks, so unequal types cannot merge.
- [Proved] Thus given the stated complete generator count, 9,276,595 is correct for these classes. The larger 9,276,601 cannot count the same objects once
  each. The count alone would not prove coverage. I did not recount nine or inspect the other paper.

## Independent checks

- [Checked by computation] Regeneration from four with exact keys gave 1,1,11,2628 types and matched both text lists exactly. All 100,000 supplied keys
  were strictly increasing and canonical.
- [Checked by computation] Text hits were 3 and 2063,2132. Random renaming, side flips and mirrors preserved all 40 canonical keys and per-control counts.
  Each required graph contains K5.
- [Checked by computation] For list7 index 3 I tested all 2^20 bounded subsets without pruning, requiring pairs 01,12,23,34,45,56,60, consistent inward
  sides and one cycle of odd-quarter segments per plane. Bounded masks were 44 46 78 79 94 95 98 100 102 108 110 111 114 116 118 122 124 125 126 127.
- [Checked by computation] In that chart, `one` at goal 1 over all 64 orientations matched all 27 sets. `all` at goal 0 matched all six positive-genus
  sets. At goal 1 `all` still returned six, losing 21 relaxed spheres at 134.

## Two notes

- [Proved] parity.md:13–15 has a gap. Require pairwise adjacency. Two fixed parallel faces can have even e=0. A box rotated about the line through opposite
  face centres illustrates the gap. A fixed face cannot contain the axis in its plane because the turn would reverse its inward side.
- [Proved] five-and-six-faces.md ACCEPT for distinct-plane S1. The smaller class counts were checked above. The colour hash cannot split
  equivalent inputs. A chamber reaches generic infinity exactly when both infinity signs occur. Both sides of a disc link are connected. Testing at the
  last incident decision loses nothing. Flat joins recover each simple face.
- [Checked by computation] Reproduced 60 and 22,792 unions and maxima 9 and 12 with n faces. I skipped the separate Szilassi control in planes56.py.
