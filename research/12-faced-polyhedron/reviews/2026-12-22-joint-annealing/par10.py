"""Which pairs are missing / even among the pairs swapped by the half-turn (planes 2j, 2j+1), in C2 near-misses and hits."""
import sys, itertools, collections
from classify import solid_of
for f in sys.argv[1:]:
    c = collections.Counter(); d = collections.Counter(); lim = 0
    for l in open(f):
        if l.startswith('#'): continue
        lim += 1
        if lim > 120: break
        try: r = solid_of(l)
        except Exception as e: c['err'] += 1; continue
        if r is None: c['comp'] += 1; continue
        L = r[1]; n = len(L); m = {p: L[p[0]].count(p[1]) for p in itertools.combinations(range(n), 2)}; sw = [(2*j, 2*j+1) for j in range(n//2)]
        miss = [p for p in m if m[p] == 0]; E = sum(m.values()); g = (E//3 - n + 2)//2
        c[('missing swapped', sum(p in sw for p in miss), 'missing other', sum(p not in sw for p in miss), 'genus', g)] += 1; d[tuple(sorted(m[p] for p in sw))] += 1
    print(f); [print('  ', x, k) for k, x in c.most_common(8)]; print('   swapped multiplicities', dict(d.most_common(12)))
