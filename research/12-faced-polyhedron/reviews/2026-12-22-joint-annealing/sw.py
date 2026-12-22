"""Multiplicities of the pairs swapped by the three half-turns of D2 (planes 4j..4j+3), per orbit and axis, and of the other pair orbits."""
import sys, itertools, collections
from classify import solid_of
def half_turns(H):
    """for the four planes of an orbit: which half-turn (x, y, z) maps plane 0 to plane k"""
    out = {}
    for ax, s in (('x', (1, -1, -1)), ('y', (-1, 1, -1)), ('z', (-1, -1, 1))):
        q = tuple(a*b for a, b in zip(H[0][:3], s))
        for k in range(1, 4):
            if max(abs(a - b) for a, b in zip(q, H[k][:3])) < 1e6: out[ax] = k
    return out
c = collections.Counter(); T = int(sys.argv[2])
for t, l in enumerate(open(sys.argv[1])):
    if t >= T: break
    r = solid_of(l)
    if r is None: continue
    H, L = r; n = len(L); k = n // 4; rows = []
    for j in range(k):
        h = half_turns(H[4*j:4*j+4]); rows.append(tuple(L[4*j].count(4*j + h[a]) for a in 'xyz'))
    o = [tuple(sorted(L[4*a].count(4*b + i) for i in range(4))) for a in range(k) for b in range(a+1, k)]
    c[(tuple(sorted(rows)), tuple(sorted(o)))] += 1
for k, x in c.most_common(12): print(x, 'swapped (x,y,z) per orbit', k[0], 'other', k[1])
