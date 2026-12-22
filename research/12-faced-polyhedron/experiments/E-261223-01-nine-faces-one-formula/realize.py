"""Integer planes for the solutions of onesat.  usage: realize.py GROUP N FILE OUTPREFIX SECONDS [SEED]    FILE = standard output of onesat.  Needs numpy and scipy.
Minimizes a smooth penalty for wrong signs of the determinants (L-BFGS, random starts), rounds to nine digits; the solid is then checked by witnesses/verify_s1_cells.py, exactly."""
import sys, json, time, itertools
import numpy as np
from scipy.optimize import minimize
group, N, T = sys.argv[1], int(sys.argv[2]), float(sys.argv[5]); rng = np.random.default_rng(int(sys.argv[6]) if len(sys.argv) > 6 else 1); order = {'1': 1, 'C2': 2, 'C3': 3}[group]
G = [[i // order * order + (i + k) % order if i < N // order * order else i for i in range(N + 1)] for k in range(order)]
def fit(quads, sg):
    Q = np.array(quads); t0 = time.time(); best = None
    def f(x, tau):
        H = np.vstack([x.reshape(N, 4), [0, 0, 0, 1]]); r = np.linalg.norm(H, axis=1, keepdims=True); U = H / r; M = U[Q]; C = np.empty_like(M)
        for i in range(4):
            for j in range(4):
                A = M[:, [a for a in range(4) if a != i]][:, :, [b for b in range(4) if b != j]]
                C[:, i, j] = (-1) ** (i + j) * np.linalg.det(A)
        d = (M[:, 0] * C[:, 0]).sum(1) * sg; z = np.clip(-(d - tau) / tau, -50, 50); w = -1 / (1 + np.exp(-z)) / tau * sg
        D = np.zeros((N + 1, 4)); np.add.at(D, Q.ravel(), (C * w[:, None, None]).reshape(-1, 4)); D /= r; D -= (D * U).sum(1, keepdims=True) * U
        return np.logaddexp(0, z).sum(), D[:N].ravel(), d
    while time.time() - t0 < T:
        x = rng.normal(size=4 * N)
        for tau in (.1, .03, .01, .003, .001):
            x = minimize(lambda x: f(x, tau)[:2], x, jac=True, method='L-BFGS-B', options=dict(maxiter=300)).x; d = f(x, tau)[2]; bad = int((d <= 0).sum())
            if best is None or bad < best[0]: best = (bad, x.copy())
            if not bad: return best
    return best
for line in open(sys.argv[3]):
    w = line.split()
    if w[0] == 'signs': names = [tuple(map(int, x.split(','))) for x in w[1:]]; continue
    full = {}
    for q, c in zip(names, w[2]):               # one determinant of every orbit is listed; those that are not reached are forced zeros
        for g in G:
            z = [g[i] for i in q]; s = (1 if c == '+' else -1) * (-1) ** sum(z[i] > z[j] for i, j in itertools.combinations(range(4), 2)); assert full.setdefault(tuple(sorted(z)), s) == s
    quads = sorted(full); bad, x = fit(quads, np.array([float(full[q]) for q in quads])); print('solution', w[1], 'wrong signs', bad, 'of', len(quads), flush=True)
    if not bad:
        H = x.reshape(N, 4); H /= np.abs(H).max(axis=1, keepdims=True); json.dump({'planes': [[int(round(v * 10 ** 9)) for v in h] for h in H], 'cells': [int(v) for v in w[w.index('cells') + 1:]]}, open(f'{sys.argv[4]}{w[1]}.json', 'w'))
