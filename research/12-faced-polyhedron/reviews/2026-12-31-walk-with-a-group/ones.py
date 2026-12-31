"""starts with a half-turn and a kept plane: one new sheet in each of the two bundles A, B and in their images: ones.py SOLIDS OUT COUNT SEED GROUPS|auto SPREAD MOST      sizes 1 2 1 2 x -> 2 3 2 3 x (7 to 11), 2 3 2 3 x -> 3 4 3 4 x (11 to 15)"""
import sys, collections, itertools, numpy as np
src, out, count, seed, gr, spread, most = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], float(sys.argv[6]), int(sys.argv[7])
rng = np.random.default_rng(seed); L = [l for l in open(src).read().splitlines() if l.strip()]; L = [L[i] for i in rng.permutation(len(L))[:most]]; T = np.array([-1, -1, 1, 1])
def frame(H, groups):
    M = np.array([sum(np.sign(H[g[0]] @ H[j])*H[j]/np.linalg.norm(H[j]) for j in g) for g in groups])
    for _ in range(40):
        if not np.isfinite(M).all() or abs(np.linalg.det(M)) < 1e-12: return None
        I = np.linalg.inv(M); M = np.array([(lambda X: (X/X[:, [k]]).mean(0))(np.array([H[j] @ I for j in g])) for k, g in enumerate(groups)]) @ M
        if abs(M).max() > 1e8: return None
    I = np.linalg.inv(M); B = []
    for k, g in enumerate(groups): X = np.array([H[j] @ I for j in g]); s = np.sign(X[:, k]); X = X/X[:, [k]]; B.append((s, X))
    return max(abs(np.delete(X, k, axis=1)).max() for k, (s, X) in enumerate(B)), B, M
def prepare(l):
    w = l.split(); n = int(w[0]); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); C = [int(c) for c in w[w.index('cells')+1:]]
    if gr != 'auto': r = frame(H, [[int(x) for x in g.split(',')] for g in gr.split(';')]); return r and (n, H, C, r[1], r[2])
    best = None
    for a in range(3):
        b, c = [2*i for i in range(3) if i != a]
        for e in (0, 1):
            r = frame(H, [[2*a], [2*a+1], [b, c+e], [b+1, c+1-e]])
            if r and (best is None or r[0] < best[0]): best = r
    return best and (n, H, C, best[1], best[2])
P = [p for p in map(prepare, L) if p]; print('usable', len(P), 'of', len(L))
with open(out, 'w') as f:
    for k in range(count):
        n, H, C, B, M = P[rng.integers(len(P))]; scale = max(np.linalg.norm(X[-1] - X[0]) for s, X in B); new = []
        for b in (0, 2):
            side, X = B[b]; m = len(side)
            if m > 1: i, j = rng.choice(m, 2, replace=False); x = X[i] + rng.uniform(-.8*spread, 1)*(X[j] - X[i])*(1 if rng.random() < .8 else 2); no = .25*np.linalg.norm(X[j] - X[i])
            else: x, no = X[0].copy(), .6*scale
            x = x + rng.normal(size=4)*no*spread; x[b] = 1; h = (1 if rng.random() < .5 else -1)*(x @ M); h /= abs(h).max(); new += [h, h*T]
        o = n - 1; A = np.vstack([H[:o], new, H[o:]]); low = (1 << o) - 1; f.write(' '.join(['60', str(k + 1), '0'] + ['%.17g' % x for h in A for x in h] + [str((c & low) | (c >> o) << (o + 4) | u << o) for c in C for u in range(16)]) + ' .\n')
