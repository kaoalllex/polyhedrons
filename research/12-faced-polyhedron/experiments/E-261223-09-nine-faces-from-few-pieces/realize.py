"""Integer planes for a full list of signs of determinants (all sets of four of the n planes and infinity), then both exact checks.  No thin bundles are assumed."""
import itertools
import json
import os
import subprocess
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
sys.path[:0] = [os.path.join(ROOT, 'experiments', 'E-261223-04-odd-bundles'), os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing'), os.path.join(ROOT, 'code'), os.path.join(ROOT, 'verification')]
import odd  # noqa: E402
from tocand import solve  # noqa: E402
from verify_candidate import verify_file  # noqa: E402


def fit(n, signs, rng, starts=20):
    """planes (rows of n x 4, infinity is 0 0 0 1) with the least number of wrong signs"""
    sets = np.array(sorted(signs))
    s = np.array([signs[tuple(t)] for t in sets.tolist()], float)

    def f(x, tau):
        G = np.vstack([x.reshape(n, 4), [0, 0, 0, 1]])
        size = np.linalg.norm(G, axis=1, keepdims=True)
        M = (G / size)[sets]
        cof = np.empty_like(M)
        for i in range(4):
            for j in range(4):
                cof[:, i, j] = (-1) ** (i + j) * np.linalg.det(np.delete(np.delete(M, i, 1), j, 2))
        d = (M[:, 0] * cof[:, 0]).sum(1) * s
        z = np.clip((tau - d) / tau, -50, 50)
        w = (-s / tau / (1 + np.exp(-z)))[:, None, None] * cof
        w -= (w * M).sum(2, keepdims=True) * M
        g = np.zeros_like(G)
        np.add.at(g, sets.ravel(), w.reshape(-1, 4))
        return np.logaddexp(0, z).sum(), (g / size)[:n].ravel(), d

    best = (len(sets) + 1, None)
    for _ in range(starts):
        x = rng.normal(size=4 * n)
        for tau in (.1, .03, .01, .003, .001):
            x = minimize(lambda v: f(v, tau)[:2], x, jac=True, method='L-BFGS-B', options=dict(maxiter=500)).x
            bad = int((f(x, tau)[2] <= 0).sum())
            if bad < best[0]:
                best = (bad, x.copy())
            if not bad:
                return best
    return best


def solid(n, signs, cells, path, rng=None):
    """(number of wrong signs, None) or (0, (V E F chi, both exact checks passed))"""
    bad, x = fit(n, signs, rng or np.random.default_rng(1))
    if bad:
        return bad, None
    x = x.reshape(n, 4)
    H = [tuple(int(round(v * 10**9)) for v in h / np.abs(h).max()) for h in x]
    G = H + [(0, 0, 0, 1)]
    wrong = sum((odd.det([G[i] for i in t]) > 0) != (v > 0) for t, v in signs.items())
    if wrong:
        return wrong, None
    r = solve(H, set(cells))
    if not r:
        return 0, ('not a surface', False)
    json.dump({'planes': H, 'links': {str(i): list(v) for i, v in r[0].items()}, 'cells': cells}, open(path, 'w'))
    (rep,) = verify_file(path, target='all-pairs')
    c = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), path], capture_output=True, text=True)
    return 0, (rep['V_E_F_chi'], bool(rep['PASS']) and c.returncode == 0)


def solutions(sol, fix):
    """(number, signs, cells) for every solution in the solver's output; signs of the FIX file included"""
    given = {tuple(map(int, r.split()[:4])): int(r.split()[4]) for r in open(fix)}
    L = open(sol).read().splitlines()
    names = [tuple(map(int, x.split(','))) for x in L[0].split()[1:]]
    for l in L[1:]:
        w = l.split()
        if w and w[0] == 'solution':
            yield int(w[1]), {**given, **{t: 1 if c == '+' else -1 for t, c in zip(names, w[2])}}, [int(x) for x in w[w.index('cells') + 1:]]
