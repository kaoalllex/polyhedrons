"""Isomorphism classes of near-miss solids.  usage: nmclass.py FILE..."""
import sys, collections, itertools
from fractions import Fraction as F
from classify import canon
from nmchk import load
from solid import boundary, links_of
def solid(l):
    H, cells = load(l); n = len(H); edges, faces = boundary(H, lambda p, s: sum(1 << i for i in range(n) if s[i] > 0) in cells)
    if any(len(x) != 1 for x in faces.values()): return None
    return H, links_of(faces), cells
if __name__ == '__main__':
    c = collections.Counter(); rep = {}; tot = 0
    for f in sys.argv[1:]:
        for l in open(f):
            r = solid(l)
            if r is None: continue
            H, L, _ = r; k = canon(L); c[k] += 1; tot += 1; n = len(H)
            if k not in rep: rep[k] = (n, sum(len(x) for x in L.values())//2, [p for p in itertools.combinations(range(n), 2) if p[1] not in L[p[0]]], sorted(len(x) for x in L.values()))
    print(tot, 'solids', len(c), 'classes; multiplicities', collections.Counter(c.values()))
    for k, x in c.most_common(12): print(' ', x, 'n', rep[k][0], 'E', rep[k][1], 'genus', (rep[k][1]//3 - rep[k][0])//2 + 1, 'missing', len(rep[k][2]), rep[k][2], 'faces', rep[k][3])
