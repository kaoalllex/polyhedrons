"""starts with an odd number of faces: one sheet more in one bundle, its image under the half-turn, and one plane kept by the half-turn: odd.py PREPARED.pkl OUT COUNT SEED [SPREAD]"""
import sys, pickle, numpy as np
R = [r for r in pickle.load(open(sys.argv[1], 'rb')) if r is not None]; out, count, rng = sys.argv[2], int(sys.argv[3]), np.random.default_rng(int(sys.argv[4])); spread = float(sys.argv[5]) if len(sys.argv) > 5 else 1.
w4 = [0, 2, 1, 3]
def act(k, h): a, b, d, c = h; return [np.array([a, b, d, c]), np.array([-a, -b, d, c]), np.array([-b, a, d, -c]), np.array([b, -a, d, -c])][k]
with open(out, 'w') as f:
    for k in range(count):
        n, H, C, side, X, M = R[rng.integers(len(R))]; m = len(side); at = int(rng.integers(m + 1)); sc = np.linalg.norm(X[-1] - X[0])/(m - 1)
        if 0 < at < m: x = X[at-1] + rng.random()*(X[at] - X[at-1])
        else: e, inner = (X[0], X[1]) if at == 0 else (X[-1], X[-2]); x = e + np.exp(rng.normal(-.4, .8*spread))*(e - inner)
        x = x + rng.normal(size=3)*.2*spread*sc; sg = 1 if rng.random() < .5 else -1; h = sg*(np.concatenate([[1], x]) @ M); h /= abs(h).max(); e = int(rng.integers(4)); h = act(e, h)
        z = -H[:, 2]/H[:, 3]; lo, hi = np.quantile(z, [.05, .95]); q = rng.uniform(lo - .3*(hi - lo), hi + .3*(hi - lo)); s2 = 1 if rng.random() < .5 else -1; kept = s2*np.array([0, 0, -q, 1.]); kept /= abs(kept).max()
        A = np.vstack([H, h, act(1, h), kept]); f.write(' '.join(['60', str(k + 1), '0'] + ['%.17g' % x for r in A for x in r] + ['-%d' % n] + list(map(str, C))) + ' .\n')
print('starts', count, 'solids', len(R), 'planes', n + 3)
