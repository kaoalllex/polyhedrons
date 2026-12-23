"""Integer planes for a solution of the growth formula (one plane P of a known solid becomes the sheets P, P + 1, P + 2), then both exact checks.
usage: sheets.py SEED.json P FIXFILE SOLFILE OUT.json      SEED.json: planes and cells of the solid before; FIXFILE: the signs given to the solver; the solutions of SOLFILE are tried in their order
Sheet i is h(P) + eps u(i).  The forms u are fitted in the limit eps -> 0, where the free signs depend on differences of the u only; then eps falls until all signs are exact."""
import itertools
import json
import os
import subprocess
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
sys.path[:0] = [os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing'), os.path.join(ROOT, 'code'), os.path.join(ROOT, 'verification'), os.path.join(HERE, '..', 'E-261223-04-odd-bundles')]
from odd import det  # noqa: E402
from tocand import solve  # noqa: E402
from verify_candidate import verify_file  # noqa: E402


def main(seed, p, fixfile, solfile, out):
    d, p = json.load(open(seed)), int(p)
    old = [[int(round(float(x) * 10**12)) if isinstance(x, float) else int(x) for x in h] for h in d['planes']]
    n = len(old) + 2
    L = open(solfile).read().splitlines()
    names = [tuple(map(int, x.split(','))) for x in L[0].split()[1:]]
    sheets = (p, p + 1, p + 2)
    order = {tuple(map(int, r.split()[:4])): int(r.split()[4]) for r in open(fixfile)}
    order = {t: v for t, v in order.items() if sum(i in sheets for i in t) > 1}      # the names of the sheets
    for x in L[1:]:
        w = x.split()
        want = {**order, **{t: 1 if c == '+' else -1 for t, c in zip(names, w[2])}}
        if attempt(old, n, p, sheets, want, {int(x) for x in w[w.index('cells') + 1:]}, out, w[1]):
            return 0
    return 1


def attempt(old, n, p, sheets, want, cells, out, number):
    names = list(want)
    base = [h for i, h in enumerate(old) for _ in range(3 if i == p else 1)] + [[0, 0, 0, 1]]
    F = np.array(base, float)
    F /= np.linalg.norm(F, axis=1)[:, None]
    C, B = np.zeros((len(names), 4, 4)), np.zeros((len(names), 4, 3))
    for a, t in enumerate(names):
        inside = [i for i in t if i in sheets]
        assert len(inside) > 1, 'a determinant with one sheet should be known'
        for r, i in enumerate(t):
            if i in sheets and i != inside[0]:
                B[a, r, i - p], B[a, r, inside[0] - p] = 1, -1
            else:
                C[a, r] = F[i]
    s = np.array([want[t] for t in names], float)

    def f(x, tau):
        u = x.reshape(3, 4)
        M = C + np.einsum('arp,py->ary', B, u)
        size = np.linalg.norm(M, axis=2, keepdims=True)
        N = M / size
        cof = np.stack([np.stack([(-1) ** (i + j) * np.linalg.det(np.delete(np.delete(N, i, 1), j, 2)) for j in range(4)], 1) for i in range(4)], 1)
        q = (N[:, 0] * cof[:, 0]).sum(1) * s
        z = np.clip((tau - q) / tau, -50, 50)
        g = (-s / tau / (1 + np.exp(-z)))[:, None, None] * cof / size
        g -= (g * N).sum(2, keepdims=True) * N
        return np.logaddexp(0, z).sum(), np.einsum('ary,arp->py', g, B).ravel(), q

    rng, best = np.random.default_rng(1), (len(names) + 1, None)
    for _ in range(40):
        x = rng.normal(size=12)
        for tau in (.03, .01, .003, .001, .0003, .0001):
            x = minimize(lambda v: f(v, tau)[:2], x, jac=True, method='L-BFGS-B', options=dict(maxiter=300)).x
            bad = int((f(x, tau)[2] <= 0).sum())
            if bad < best[0]:
                best = (bad, x.copy())
            if not bad:
                break
        if not best[0]:
            break
    if best[0]:
        print('solution %s: %d of %d signs wrong at best, no planes found' % (number, best[0], len(names)), flush=True)
        return False
    u = best[1].reshape(3, 4)
    u = (u - u[2]) / np.abs(u - u[2]).max()
    size = float(np.linalg.norm(np.array(old[p], float)))
    known = {t: det([base[i] for i in t]) > 0 for t in itertools.combinations(range(n + 1), 4) if sum(i in sheets for i in t) < 2}
    for inverse in (10, 10**2, 10**3, 10**4, 10**5, 10**6, 10**7):
        k = 10**9
        H = [list(h) for h in base]
        for i in range(3):
            H[p + i] = [int(old[p][y]) * inverse * k + int(round(float(u[i][y]) * k)) * int(size) for y in range(4)]
        if all((det([H[i] for i in t]) > 0) == v for t, v in known.items()) and all((det([H[i] for i in t]) > 0) == (v > 0) for t, v in want.items()):
            break
    else:
        print('solution %s: fitted, but no thin copy has all signs' % number, flush=True)
        return False
    H = [tuple(h) for h in H[:n]]
    r = solve(H, cells)
    if not r:
        print('solution %s: planes with 1/eps = %d, NOT a surface' % (number, inverse), flush=True)
        return False
    json.dump({'planes': H, 'links': {str(i): list(v) for i, v in r[0].items()}, 'cells': sorted(cells)}, open(out, 'w'))
    (rep,) = verify_file(out, target='all-pairs')
    c = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), out], capture_output=True, text=True)
    ok = bool(rep['PASS']) and c.returncode == 0
    print('solution %s: %d faces, planes with 1/eps = %d, V E F chi %s, both exact checks %s' % (number, n, inverse, rep['V_E_F_chi'], 'PASSED' if ok else 'FAILED'), flush=True)
    return ok


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
