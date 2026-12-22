"""Round a C2-symmetric solid (axis z) to small integer planes; exact check of every accepted rounding.
usage: roundsym.py IN.json OUT_PREFIX SECONDS M...      M = largest allowed |coefficient|"""
import sys, json, time, itertools, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '../../code')
from ladder_exact import verify
d = json.load(open(sys.argv[1])); H0 = np.array(d['planes'], float); L = {int(k): v for k, v in d['links'].items()}; n = len(H0); rng = np.random.default_rng(1)
orb = [(i, i+1) if i+1 < n else (i,) for i in range(0, n, 2)]
Q = np.array(list(itertools.combinations(range(n), 4)))
def chi(H): return np.linalg.det(H[Q])
vid = {}; F = []
for X in range(n):
    l = L[X]; F.append([vid.setdefault(tuple(sorted((X, l[i], l[(i+1) % len(l)]))), len(vid)) for i in range(len(l))])
tri = np.array(sorted(vid, key=vid.get)); ed = np.array(sorted({tuple(sorted((f[i], f[(i+1) % len(f)]))) for f in F for i in range(len(f))}))
def feature(H):
    N = H / np.linalg.norm(H[:, :3], axis=1)[:, None]; V = np.linalg.solve(N[tri][:, :, :3], -N[tri][:, :, 3:])[:, :, 0]; D = np.sqrt(((V[:, None] - V[None])**2).sum(2).max())
    e = np.linalg.norm(V[ed[:, 0]] - V[ed[:, 1]], axis=1).min() / D; W = V - V.mean(0); s = np.linalg.svd(W, compute_uv=False); return e, s[0] / s[2]
s0 = np.sign(chi(H0)); T = float(sys.argv[3])
for M in map(int, sys.argv[4:]):
    t0 = time.time(); best = (0,); tried = ex = 0
    while time.time() - t0 < T:
        A = np.eye(4); A[:2, :2] = np.linalg.qr(rng.standard_normal((2, 2)))[0] @ np.diag(np.exp(rng.normal(0, .35, 2))) @ np.linalg.qr(rng.standard_normal((2, 2)))[0]; A[2, 2] = np.exp(rng.normal(0, .5)); A[3, 2] = rng.normal(0, 1.5); A[3, 3] = np.exp(rng.normal(0, 1))
        G = H0 @ A.T if False else H0 @ np.linalg.inv(A).T; R = np.zeros((n, 4))
        for o in orb:
            h = G[o[0]]; h = h / np.abs(h).max(); s = np.arange(3, M + 1)[:, None] * h; r = np.rint(s); err = np.linalg.norm(r / np.linalg.norm(r, axis=1)[:, None] - h / np.linalg.norm(h), axis=1); k = np.argmin(err * (1 + 0 * err)); R[o[0]] = r[k]
            if len(o) == 2: R[o[1]] = r[k] * [-1, -1, 1, 1]
        tried += 1; sg = np.sign(np.rint(chi(R)))
        if (sg == 0).any(): continue
        if len(o) and min((sg != s0).sum(), (sg != -s0).sum()) > 6: continue
        P = [[int(v) for v in h] for h in R]; ex += 1
        try: v = verify([[Fr(c) for c in h] for h in P], L)
        except AssertionError: continue
        if not v['EMBEDDED']: continue
        f, asp = feature(R)
        if f > best[0]: best = (f, asp, P)
    print('M', M, 'tried', tried, 'exact checks', ex, 'best', best, flush=True)
    if best[0] > 0: json.dump({'planes': best[2], 'links': d['links'], 'feature': best[0]}, open('%s_%d.json' % (sys.argv[2], M), 'w'))
