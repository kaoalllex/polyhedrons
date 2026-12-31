"""starts with a half-turn: bundles of a known solid get a pair of new sheets along the arc of the old ones, sides in turn, and so does the image: arcs.py SOLIDS OUT COUNT SEED GROUPS KEPT BUNDLES SPREAD
KEPT=1: the last plane is kept by the half-turn; BUNDLES: e.g. 0,2 one of these; 0+2 both, one pair each"""
import sys, collections, numpy as np
src, out, count, seed, groups, kept, which, spread = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), [[int(x) for x in g.split(',')] for g in sys.argv[5].split(';')], int(sys.argv[6]), sys.argv[7].split(','), float(sys.argv[8])
IMAGE, SHEETS = int(sys.argv[9]) if len(sys.argv) > 9 else 1, int(sys.argv[10]) if len(sys.argv) > 10 else 2      # 0: no images; 1: a single sheet
rng = np.random.default_rng(seed); L = [l for l in open(src).read().splitlines() if l.strip()]; cache = {}; T = np.array([-1, -1, 1, 1]); sides = collections.Counter()
def prepare(i):
    w = L[i].split(); n = int(w[0]); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); M = np.array([sum(np.sign(H[g[0]] @ H[j])*H[j]/np.linalg.norm(H[j]) for j in g) for g in groups])
    for _ in range(40):
        I = np.linalg.inv(M); N = []
        for k, g in enumerate(groups): X = np.array([H[j] @ I for j in g]); N.append((X/X[:, [k]]).mean(0))
        M = np.array(N) @ M
        if not np.isfinite(M).all() or abs(M).max() > 1e8 or abs(np.linalg.det(M)) < 1e-14: return None
    I = np.linalg.inv(M); B = []
    for k, g in enumerate(groups):
        X = np.array([H[j] @ I for j in g]); s = np.sign(X[:, k]); X = X/X[:, [k]]; d = np.linalg.svd(X - X.mean(0))[2][0]; o = np.argsort(X @ d); B.append((s[o], X[o])); sides[k, ''.join('+-'[int(x < 0)] for x in s[o])] += 1
    return n, H, [int(c) for c in w[w.index('cells')+1:]], B, M
if __name__ == '__main__':
    k = 0
    with open(out, 'w') as f:
        while k < count:
            i = int(rng.integers(len(L)))
            if i not in cache: cache[i] = prepare(i)
            if cache[i] is None: continue
            n, H, C, B, M = cache[i]; new = []
            for b in map(int, which[rng.integers(len(which))].split('+')):
                side, X = B[b]; m = len(side); at = int(rng.integers(m + 1))
                if 0 < at < m: u, v = np.sort(rng.random(2)); D = X[at] - X[at-1]; p, q = X[at-1] + u*D, X[at-1] + v*D; s1 = -side[at-1]*(1 if SHEETS == 2 or rng.random() < .5 else -1)
                else:
                    e, inner = (X[0], X[1]) if at == 0 else (X[-1], X[-2]); D = e - inner; u, v = np.exp(rng.normal(-.2, .7*spread, 2)); p, q = e + u*D, e + (u + v)*D; s1 = -(side[0] if at == 0 else side[-1])
                no = .15*spread*np.linalg.norm(D)
                for x, sg in ((p, s1), (q, -s1))[:SHEETS]: x = x + rng.normal(size=4)*no; x[b] = 1; h = sg*(x @ M); h /= abs(h).max(); new += [h, h*T] if IMAGE else [h]
            o = n - kept; A = np.vstack([H[:o], new, H[o:]]); j = len(new); k += 1; low = (1 << o) - 1; cells = [(c & low) | (c >> o) << (o + j) | u << o for c in C for u in range(1 << j)]
            f.write(' '.join(['60', str(k), '0'] + ['%.17g' % x for h in A for x in h] + list(map(str, cells))) + ' .\n')
    print('starts', k, 'usable', sum(v is not None for v in cache.values()), 'of', len(cache), 'sides along the bundles', dict(sides.most_common(8)))
