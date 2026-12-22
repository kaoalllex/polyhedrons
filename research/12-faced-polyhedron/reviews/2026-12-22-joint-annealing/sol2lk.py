"""solution lines -> .lk files (one per solid with one disk per plane); prints missing pairs.  usage: sol2lk.py PREFIX FILE..."""
import sys, itertools, numpy as np
from classify import solid_of, canon
seen = {}; k = 0
for f in sys.argv[2:]:
    for l in open(f):
        try: r = solid_of(l)
        except Exception as e: continue
        if r is None: continue
        H, L = r; c = canon(L)
        if c in seen: continue
        n = len(H); miss = [p for p in itertools.combinations(range(n), 2) if p[1] not in L[p[0]]]; E = sum(map(len, L.values())) // 2; g = (E - 3*n) // 6 + 1
        h = np.array(H, float); h /= np.linalg.norm(h[:, :3], axis=1)[:, None]; o = [str(n)] + [' '.join('%.17g' % x for x in v) for v in h]
        for X in range(n):
            a = L[X]; m = len(a); o.append(str(m))
            for i in range(m): t = [X, a[i], a[(i+1) % m]]; p = np.linalg.solve(h[t, :3], -h[t, 3]); o.append('%d %.17g %.17g %.17g' % (a[i], *p))
        fn = '%s_%d.lk' % (sys.argv[1], k); open(fn, 'w').write('\n'.join(o) + '\n'); seen[c] = k; print(fn, 'n', n, 'E', E, 'genus', g, 'missing', len(miss), miss[:6], flush=True); k += 1
