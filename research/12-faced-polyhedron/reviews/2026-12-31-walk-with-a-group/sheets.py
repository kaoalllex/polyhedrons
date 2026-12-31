"""starts for the walk with the quarter turn: every bundle gets two more sheets, sides in turn, along the arc of the old sheets: sheets.py SOLIDS OUT COUNT SEED [SPREAD]"""
import sys, numpy as np
from heights import orders
from squeeze import planes, perm
src, out, count, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); spread = float(sys.argv[5]) if len(sys.argv) > 5 else 1.; rng = np.random.default_rng(seed); L = [] if src.endswith('.pkl') else open(src).read().splitlines(); cache = {}
if src.endswith('.pkl'): import pickle; R = pickle.load(open(src, 'rb')); L = R; cache = dict(enumerate(R))
w4 = [0, 2, 1, 3]
def act(k, h): a, b, d, c = h; return [np.array([a, b, d, c]), np.array([-a, -b, d, c]), np.array([-b, a, d, -c]), np.array([b, -a, d, -c])][k]
def prepare(i):
    w = L[i].split(); n = int(w[0]); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); r = orders(L[i])
    if r is None: return None
    t, B, side, X = r; P1 = planes(side, X, perm); order = [B[b][q] for q in range(n//4) for b in range(4)]; s = np.ones(n)
    for _ in range(300): M, *_ = np.linalg.lstsq(P1*s[:, None], H[order], rcond=None); s = ((P1 @ M)*H[order]).sum(1)/((P1 @ M)**2).sum(1)
    if abs((P1*s[:, None]) @ M - H[order]).max() > 1e-6 or not ((s > 0).all() or (s < 0).all()): return None
    if (s < 0).all(): M = -M
    d = np.linalg.svd(X - X.mean(0))[2][0]; o = np.argsort(X @ d); return n, H, w[w.index('cells')+1:], side[o], X[o], M
ELEMENTS = [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else range(4)      # 0,1: half-turn, 0: no symmetry
SHEETS = int(sys.argv[8]) if len(sys.argv) > 8 else 2
k = 0; SLOTS = [int(x) for x in sys.argv[6].split(',')]
with open(out, 'w') as f:
    while k < count:
        i = int(rng.integers(len(L)))
        if i not in cache: cache[i] = prepare(i)
        if cache[i] is None: continue
        n, H, C, side, X, M = cache[i]; m = len(side)
        if (side[1:] == side[:-1]).any(): continue
        at = int(rng.choice(SLOTS)); gap = np.linalg.norm(np.diff(X, axis=0), axis=1)
        if 0 < at < m: a, b = np.sort(rng.random(2)); D = X[at] - X[at-1]; p, q = X[at-1] + a*D, X[at-1] + b*D; s1 = -side[at-1]
        else:
            e, inner = (X[0], X[1]) if at == 0 else (X[-1], X[-2]); D = e - inner; u, v = np.exp(rng.normal(-.2, .7*spread, 2)); p, q = e + u*D, e + (u + v)*D; s1 = -(side[0] if at == 0 else side[-1])          # p next to the old sheet
        no = .15*spread*np.linalg.norm(D); p, q = p + rng.normal(size=3)*no, q + rng.normal(size=3)*no; new = []
        for x, sg in ((p, s1), (q, -s1))[:SHEETS]: h = sg*(np.concatenate([[1], x]) @ M); h /= abs(h).max(); new += [act(e, h) for e in ELEMENTS]
        A = np.vstack([H, new]); k += 1; low = 1 << n; ins = [int(c) for c in C]
        f.write(' '.join(['60', str(k), '0'] + ['%.17g' % x for h in A for x in h] + ([str(c | u*low) for c in ins for u in range(256)] if n + 8 <= 16 and True else ['-%d' % n] + C)) + ' .\n')
print('starts', k, 'usable solids', sum(v is not None for v in cache.values()), 'of', len(cache))
