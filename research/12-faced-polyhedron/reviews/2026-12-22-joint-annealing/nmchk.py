"""Exact look at near-misses: genus and missing pairs.  usage: nmchk.py FILE..."""
import sys, itertools, collections
from fractions import Fraction as F
sys.path.insert(0, '../../code')
from ladder_exact import verify
from solid import boundary, links_of
def load(l, D=10**12):
    w = l.split(); n = int(w[0]); return [tuple(int(round(float(x)*D)) for x in p.split(',')) for p in w[1:n+1]], set(map(int, w[n+2:]))
if __name__ == '__main__':
    c = collections.Counter()
    for f in sys.argv[1:]:
        for l in open(f):
            H, cells = load(l); n = len(H)
            try: edges, faces = boundary(H, lambda p, s: sum(1 << i for i in range(n) if s[i] > 0) in cells)
            except Exception as e: c['ERR ' + str(e)[:50]] += 1; continue
            if any(len(x) != 1 for x in faces.values()): c['components'] += 1; continue
            L = links_of(faces); v = verify([list(map(F, h)) for h in H], L, require_all_pairs=False)
            miss = [p for p in itertools.combinations(range(n), 2) if p[1] not in L[p[0]]]
            c[(n, v['EMBEDDED'], v['V_E_F_chi'], 'missing', tuple(miss))] += 1
    for k, x in c.most_common(): print(x, k)
