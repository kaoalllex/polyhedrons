#!/usr/bin/env python3
"""Controls that must exercise method A and method B: overlapping / touching tetrahedra, long coefficient moves,
and random simultaneous perturbations of all coefficients (margin)."""
import json, copy, random, time, sys
from fractions import Fraction as Fr
import exact_check as ec
from controls import CAND, VALID_ITEMS, verdict, show

TET_LINKS = {0: [1, 2, 3], 1: [0, 3, 2], 2: [0, 1, 3], 3: [0, 2, 1]}

def tet_planes(center, scale, twist):
    """4 planes around center; twist breaks parallelism between copies"""
    base = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    out = []
    for k, (a, b, c) in enumerate(base):
        n = (Fr(a) + twist[k][0], Fr(b) + twist[k][1], Fr(c) + twist[k][2])
        # plane n.(x - center) = scale  (outward offset)
        d = -(n[0]*center[0] + n[1]*center[1] + n[2]*center[2]) - scale
        out.append([n[0], n[1], n[2], d])
    return out

def two_tets(c2, tw2, scale2=Fr(1)):
    P = tet_planes((0, 0, 0), Fr(1), [(0, 0, 0)]*4) + tet_planes(c2, scale2, tw2)
    L = {k: v[:] for k, v in TET_LINKS.items()}
    L.update({k+4: [x+4 for x in v] for k, v in TET_LINKS.items()})
    return P, L

def main():
    tw = [(Fr(1, 7), Fr(-1, 11), Fr(1, 13)), (Fr(-1, 5), Fr(1, 9), Fr(1, 17)),
          (Fr(1, 19), Fr(1, 6), Fr(-1, 10)), (Fr(-1, 8), Fr(-1, 14), Fr(1, 12))]
    # (a) overlapping tetrahedra: faces cross (must be rejected by A and B; disconnected anyway)
    P, L = two_tets((Fr(3, 10), Fr(1, 5), Fr(1, 10)), tw)
    o, res = ec.run(P, L, do_B=True, do_margins=False, verbose=False)
    show('control 5: two overlapping tetrahedra (faces cross)', o, res)
    for ok, item, msg in o.log:
        if item in ('A', 'B') and ('winding' in msg or 'forbidden' in msg or 'chi(S)' in msg):
            print('   ', item, msg[:220])
    # (b) disjoint tetrahedra: A and B must pass, only connectivity fails
    P, L = two_tets((Fr(7), Fr(1, 5), Fr(1, 10)), tw)
    o, res = ec.run(P, L, do_B=True, do_margins=False, verbose=False)
    show('control 6: two disjoint tetrahedra (only "connected" may fail)', o, res)
    for ok, item, msg in o.log:
        if item in ('A', 'B') and ('winding' in msg or 'forbidden' in msg or 'chi(S)' in msg):
            print('   ', item, msg[:220])
    # (c) touching: second tetrahedron's vertex placed exactly in the interior of face 0 of the first
    ob = ec.Obj(*two_tets((Fr(0), Fr(0), Fr(0)), tw))
    P, L = two_tets((Fr(0), Fr(0), Fr(0)), tw)
    # corner of tet 2 opposite... take vertex V = meet(5,6,7) and translate tet 2 so V lands on a point inside face 0
    A0 = ob.meet(0, 1, 2); B0 = ob.meet(0, 2, 3); C0 = ob.meet(0, 1, 3)
    target = tuple((A0[i] + B0[i] + C0[i]) / 3 for i in range(3))
    # choose translation so that tet 2 lies outside tet 1: put it on the outer side of plane 0
    V = ob.meet(5, 6, 7)
    n0 = ob.P[0][0]
    # vertex V of tet2 must be its extreme point toward -n0 for tet 2 to sit outside; check sign afterwards
    shift = tuple(target[i] - V[i] for i in range(3))
    P2 = [list(p) for p in P]
    for k in range(4, 8):
        n = P2[k][:3]; P2[k][3] = P2[k][3] - (n[0]*shift[0] + n[1]*shift[1] + n[2]*shift[2])
    o, res = ec.run(P2, L, do_B=True, do_margins=False, verbose=False)
    show('control 7: tetrahedron vertex touching the interior of a face of another', o, res)
    for ok, item, msg in o.log:
        if item in ('A',) and 'forbidden' in msg:
            print('   ', item, msg[:220])

    # (d) long single-coefficient moves along directions that stayed valid within +-2
    cand = json.load(open(CAND)); P, L = cand['planes'], cand['links']
    dirs = [(0, 3, -1), (1, 3, -1), (4, 0, 1), (4, 3, -1), (5, 0, -1), (5, 3, -1), (8, 3, -1), (9, 3, -1),
            (10, 2, 1), (10, 2, -1), (10, 3, 1), (10, 3, -1)]
    for p, c, sgn in dirs:
        first = None
        for k in range(1, 81):
            Pq = [[Fr(x) for x in pl] for pl in P]; Pq[p][c] += sgn * Fr(k, 4)
            o, res = ec.run(Pq, L, do_B=False, do_margins=False, verbose=False)
            if verdict(res, need_B=False) != 'ACCEPT':
                failed = [kk for kk in VALID_ITEMS if kk in res and not res[kk]]
                first = (float(sgn * Fr(k, 4)), failed); break
        print(f'   long move plane {p} coef {c} dir {sgn:+d}: first failure {first}')
        if first and first[1][0] == 'A':
            Pq = [[Fr(x) for x in pl] for pl in P]; Pq[p][c] += Fr(int(first[0] * 4), 4)
            o, res = ec.run(Pq, L, do_B=True, do_margins=False, verbose=False)
            show(f'control 8: candidate with plane {p} coef {c} changed by {first[0]} (faces simple, crossing)', o, res)

if __name__ == '__main__':
    main()
