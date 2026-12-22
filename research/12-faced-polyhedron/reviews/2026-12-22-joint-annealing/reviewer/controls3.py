#!/usr/bin/env python3
"""Candidate-derived crossing control: the candidate plus a small tetrahedron piercing face 0
(and, as a neutral twin, the same tetrahedron far away)."""
import json
from fractions import Fraction as Fr
import exact_check as ec
from controls import CAND, show
from controls2 import tet_planes, TET_LINKS
cand = json.load(open(CAND)); P, L = cand['planes'], cand['links']
o, res = ec.run(P, L, do_B=False, do_margins=False, verbose=False)
a, b, c = o.tris[0][0]
cen = tuple((o.cpts[0][a][i] + o.cpts[0][b][i] + o.cpts[0][c][i]) / 3 for i in range(3))
tw = [(Fr(1, 7), Fr(-1, 11), Fr(1, 13)), (Fr(-1, 5), Fr(1, 9), Fr(1, 17)),
      (Fr(1, 19), Fr(1, 6), Fr(-1, 10)), (Fr(-1, 8), Fr(-1, 14), Fr(1, 12))]
for name, center in (('control 9: candidate + small tetrahedron centred on face 0 (must be rejected by A and B)', cen),
                     ('neutral control 10: candidate + the same tetrahedron at x+1000 (A and B must pass)',
                      (cen[0] + 1000, cen[1], cen[2]))):
    T = tet_planes(center, Fr(1, 100), tw)
    P2 = [list(map(Fr, pl)) for pl in P] + T
    L2 = {int(k): v[:] for k, v in L.items()}
    L2.update({k + 11: [x + 11 for x in v] for k, v in TET_LINKS.items()})
    o2, r2 = ec.run(P2, L2, do_B=True, do_margins=False, verbose=False)
    show(name, o2, r2)
    for ok, item, msg in o2.log:
        if item in ('A', 'B') and ('winding' in msg or 'forbidden' in msg or 'chi(S)' in msg):
            print('   ', item, msg[:200])
