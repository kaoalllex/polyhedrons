"""Integer planes for a solution of odd.py, then both exact checks.
usage: planes.py K0,K1,K2,K3 SOLFILE OUTPREFIX [LINES]      LINES = numbers of the solutions, for example 1,2 (default: all); writes OUTPREFIX<number>.json for every solid
Sheet i of the bundle X is LX + eps u(X, i).  First the forms u are fitted in the limit eps -> 0, where the sign of a determinant depends on differences u(X, j) - u(X, i) only, then eps falls until all signs are exact."""
import itertools
import json
import os
import subprocess
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
sys.path[:0] = [HERE, os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing'), os.path.join(ROOT, 'code'), os.path.join(ROOT, 'verification')]
import odd  # noqa: E402
from tocand import solve  # noqa: E402
from verify_candidate import verify_file  # noqa: E402


def signs(K, names, text):
    """signs of all representatives: the unknowns of the solver and the five signs of the tetrahedron"""
    full = {tuple(map(int, r.split()[:4])): int(r.split()[4]) for r in odd.known(K, [0, 1, 2, 3])}
    full.update({t: 1 if c == '+' else -1 for t, c in zip(names, text)})
    return full


def fit(K, full, rng, starts=30):
    n, lead = sum(K), [sum(K[:x]) for x in range(4)]
    label = [x for x in range(4) for _ in range(K[x])] + [4]
    base = [np.eye(4)[x] for x in range(4)] + [np.ones(4)]
    sets = [t for t in full if len({label[i] for i in t}) < 4]
    C, B = np.zeros((len(sets), 4, 4)), np.zeros((len(sets), 4, n))
    for a, t in enumerate(sets):
        for r, i in enumerate(t):
            j = min(q for q in t if label[q] == label[i])         # the first sheet of the bundle in this set stands for LX, the others for differences
            if i == j:
                C[a, r] = base[label[i]]
            else:
                B[a, r, i], B[a, r, j] = 1, -1
    s = np.array([full[t] for t in sets], float)
    keep = np.array([[y != label[i] for y in range(4)] for i in range(n)], float)

    def f(x, tau):
        u = x.reshape(n, 4) * keep
        M = C + np.einsum('arp,py->ary', B, u)
        size = np.linalg.norm(M, axis=2, keepdims=True)
        N = M / size
        cof = np.empty_like(N)
        for i in range(4):
            for j in range(4):
                cof[:, i, j] = (-1) ** (i + j) * np.linalg.det(np.delete(np.delete(N, i, 1), j, 2))
        d = (N[:, 0] * cof[:, 0]).sum(1) * s
        z = np.clip((tau - d) / tau, -50, 50)
        w = (-s / tau / (1 + np.exp(-z)))[:, None, None] * cof / size
        w -= (w * N).sum(2, keepdims=True) * N
        return np.logaddexp(0, z).sum(), (np.einsum('ary,arp->py', w, B) * keep).ravel(), d

    best = (len(sets) + 1, None)
    for _ in range(starts):
        x = rng.normal(size=4 * n)
        for tau in (.1, .03, .01, .003, .001):
            x = minimize(lambda v: f(v, tau)[:2], x, jac=True, method='L-BFGS-B', options=dict(maxiter=400)).x
            d = f(x, tau)[2]
            if (d <= 0).sum() < best[0]:
                best = (int((d <= 0).sum()), x.copy())
            if best[0] == 0:
                return best[0], len(sets), best[1].reshape(n, 4) * keep, float(d.min())
    return best[0], len(sets), best[1].reshape(n, 4) * keep, None


def integers(K, full, u):
    """planes (a, b, c, d) with the exact signs of the class, or None"""
    n, lead = sum(K), [sum(K[:x]) for x in range(4)]
    label = [x for x in range(4) for _ in range(K[x])] + [4]
    first = lead + [n]
    u = np.array([v / np.abs(u[lead[label[i]]:lead[label[i]] + K[label[i]]]).max() for i, v in enumerate(u)])
    for inverse in (30, 100, 300, 1000, 10**4, 10**5, 10**6):
        scale = 10**12                                 # the fit may put two sheets very close to each other
        L = [[scale * inverse * (y == label[i]) + int(round(scale * u[i][y])) for y in range(4)] for i in range(n)]
        H = [tuple([sum(c[y] * odd.rule.CORNER[y][z] for y in range(4)) for z in range(3)] + [sum(c)]) for c in L]
        G = H + [(0, 0, 0, 1)]
        turn = 1 if odd.det([G[i] for i in lead]) > 0 else -1
        ok = True
        for t in itertools.combinations(range(n + 1), 4):
            l = [label[i] for i in t]
            r = tuple(sorted(i if l.count(label[i]) > 1 else first[label[i]] for i in t))
            d = odd.det([G[i] for i in t])
            if d == 0 or (turn if d > 0 else -turn) != full[r]:
                ok = False
                break
        if ok:
            return H, inverse
    return None


def main(sizes, path, out, lines=''):
    K = [int(x) for x in sizes.split(',')]
    L = open(path).read().splitlines()
    names = [tuple(map(int, x.split(','))) for x in L[0].split()[1:]]
    want = {int(x) for x in lines.split(',')} if lines else None
    rng, good = np.random.default_rng(1), 0
    for l in L[1:]:
        w = l.split()
        k = int(w[1])
        if want and k not in want:
            continue
        full = signs(K, names, w[2])
        bad, total, u, margin = fit(K, full, rng)
        if bad:
            print('solution %d: %d of %d signs wrong at best' % (k, bad, total), flush=True)
            continue
        z = integers(K, full, u)
        if not z:
            print('solution %d: fitted (margin %.4f), but no thin copy has all signs' % (k, margin), flush=True)
            continue
        cells = [int(x) for x in w[w.index('cells') + 1:]]
        r = solve(z[0], set(cells))
        f = '%s%d.json' % (out, k)
        if not r:
            print('solution %d: planes found, NOT a surface' % k, flush=True)
            continue
        json.dump({'planes': z[0], 'links': {str(i): list(v) for i, v in r[0].items()}, 'cells': cells}, open(f, 'w'))
        (rep,) = verify_file(f, target='all-pairs')
        c = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), f], capture_output=True, text=True)
        ok = bool(rep['PASS']) and c.returncode == 0
        good += ok
        print('solution %d: planes with 1/eps = %d, V E F chi %s, both exact checks %s' % (k, z[1], rep['V_E_F_chi'], 'PASSED' if ok else 'FAILED'), flush=True)
    print('solids', good)


if __name__ == '__main__':
    main(*sys.argv[1:])
