"""Round a D2-symmetric solid (planes 4j..4j+3 = images of plane 4j) to small integer planes; exact check of every accepted rounding.
The best of all valid roundings within the time is kept: largest min(shortest edge, vertex distance) / diameter among shapes that are not too flat.
usage: round_d2.py IN.json OUT_PREFIX SECONDS ASPECT SEED M...     M = largest allowed |coefficient|; run from this folder"""
import sys, json, time, itertools, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '../../code')
from ladder_exact import verify
d = json.load(open(sys.argv[1])); H0 = np.array(d['planes'], float); L = {int(k): v for k, v in d['links'].items()}; n = len(H0); ASP = float(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
H0 /= np.linalg.norm(H0, axis=1)[:, None]
G = np.array([(1, 1, 1, 1), (-1, -1, 1, 1), (1, -1, -1, 1), (-1, 1, -1, 1)], float); rel = []
for j in range(0, n, 4):
    for k in range(4):
        c = [(np.abs(H0[j+k] - s * g * H0[j]).sum(), s, tuple(g)) for g in G for s in (1, -1)]; m = min(c); assert m[0] < 1e-3, (j, k, m); rel.append((j, m[1] * np.array(m[2])))
Q = np.array(list(itertools.combinations(range(n), 4))); s0 = np.sign(np.linalg.det(H0[Q]))
used = {tuple(sorted((X, l[i], l[(i+1) % len(l)]))) for X, l in L.items() for i in range(len(l))}
rele = np.array([any(t in used for t in itertools.combinations(map(int, q), 3)) for q in Q])
T = float(sys.argv[3])
vid = {}; F = [[vid.setdefault(tuple(sorted((X, L[X][i], L[X][(i+1) % len(L[X])]))), len(vid)) for i in range(len(L[X]))] for X in range(n)]
tri = np.array(sorted(vid, key=vid.get)); ed = np.array(sorted({tuple(sorted((f[i], f[(i+1) % len(f)]))) for f in F for i in range(len(f))}))
def feature(R):
    N = R / np.linalg.norm(R[:, :3], axis=1)[:, None]; V = np.linalg.solve(N[tri][:, :, :3], -N[tri][:, :, 3:])[:, :, 0]; Dd = np.sqrt(((V[:, None] - V[None])**2).sum(2)); D = Dd.max(); np.fill_diagonal(Dd, 9e9)
    s = np.linalg.svd(V - V.mean(0), compute_uv=False); return min(np.linalg.norm(V[ed[:, 0]] - V[ed[:, 1]], axis=1).min(), Dd.min()) / D, s[2] / s[0]
for M in map(int, sys.argv[6:]):
    t0 = time.time(); best = None; bf = 0; tried = ex = 0; low = 10**9
    while time.time() - t0 < T:
        a = np.exp(rng.normal(0, .8, 4)); a[1] *= np.exp(-2 * rng.random()); R = np.zeros((n, 4))
        for j in range(0, n, 4):
            h = H0[j] * a; h /= np.abs(h).max(); s = np.arange(max(3, M // 4), M + 1)[:, None] * h; r = np.rint(s); err = np.linalg.norm(r / np.linalg.norm(r, axis=1)[:, None] - h / np.linalg.norm(h), axis=1); k = np.argmin(err); R[j] = r[k]
        for i, (j, g) in enumerate(rel): R[i] = R[j] * g
        tried += 1; sg = np.sign(np.rint(np.linalg.det(R[Q]))) * np.sign(np.prod(a)); bad = min(((sg != s0) & rele).sum(), ((sg != -s0) & rele).sum()); low = min(low, bad)
        if bad > 40: continue
        f, asp = feature(R)
        if asp < ASP or f <= bf: continue
        P = [[int(v) for v in h] for h in R]; ex += 1
        try: v = verify([[Fr(c) for c in h] for h in P], L)
        except (AssertionError, ValueError, ZeroDivisionError): continue
        if v['EMBEDDED'] and v['all_pairs_adjacent']: best, bf = P, f
    print('M', M, 'tried', tried, 'exact checks', ex, 'lowest sign changes', low, 'feature %.3g best' % bf, best and [best[j] for j in range(0, n, 4)], flush=True)
    if best: json.dump({'planes': best, 'links': d['links']}, open('%s_%d.json' % (sys.argv[2], M), 'w')); 
