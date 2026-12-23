"""Planes with the rotation for the solutions of a neighbourhood formula, started from the planes of the near-miss.
usage: real_sym.py FILE LINE PREFIX SOLFILE OUTPREFIX [STARTS]      PREFIX.grp, PREFIX.fix from near_sat.py; SOLFILE = standard output of the formula program; every result still needs an exact check"""
import itertools, json, math, sys
import numpy as np
from scipy.optimize import minimize
w = open(sys.argv[1]).read().splitlines()[int(sys.argv[2])].split(); n = int(w[0]); F = np.array([[float(x) for x in p.split(',')] for p in w[1:n + 1]])
G = [list(map(int, l.split())) + [n] for l in open(sys.argv[3] + '.grp')]; m = len(G); starts = int(sys.argv[6]) if len(sys.argv) > 6 else 3
def rot(t): return np.array([[math.cos(t), -math.sin(t), 0, 0], [math.sin(t), math.cos(t), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]])
R = []
for g in G: R.append(min((rot(2 * math.pi * k / m) for k in range(m)), key=lambda r: np.abs(F @ r.T - F[g[:n]]).max()))
size = np.median([np.linalg.norm(np.linalg.solve(F[list(t), :3], -F[list(t), 3])) for t in itertools.combinations(range(n), 3) if abs(np.linalg.det(F[list(t), :3])) > 1e-6]); A = F * [1, 1, 1, 1 / size]; A /= np.linalg.norm(A, axis=1)[:, None]
gen = [i for i in range(n) if all(g[i] >= i for g in G)]; fix = [i for i in gen if m > 1 and all(g[i] == i for g in G)]      # planes across the axis
def spread(X):                       # generators -> all planes
    H = np.zeros((n, 4))
    for r, i in zip(X, gen):
        r = r * [0, 0, 1, 1] if i in fix else r
        for g, M in zip(G, R): H[g[i]] = M @ r
    return H
def gather(D):
    out = np.zeros((len(gen), 4))
    for k, i in enumerate(gen):
        if i in fix: out[k] = D[i] * [0, 0, 1, 1]
        else:
            for g, M in zip(G, R): out[k] += M.T @ D[g[i]]
    return out
rng = np.random.default_rng(1); done = 0; tried = 0
for line in open(sys.argv[4]):
    w = line.split()
    if w[0] == 'signs': names = [tuple(map(int, x.split(','))) for x in w[1:]]; continue
    full = dict(zip(names, [1 if c == '+' else -1 for c in w[2]]))
    for l in open(sys.argv[3] + '.fix'):
        *q, s = map(int, l.split()); q = tuple(q)
        if q == min(tuple(sorted(g[i] for i in q)) for g in G): full.setdefault(q, s)
    quads = sorted(full); sg = np.array([float(full[q]) for q in quads]); Q = np.array(quads)
    def f(x, tau):
        H = np.vstack([spread(x.reshape(-1, 4)), [0, 0, 0, 1]]); r = np.linalg.norm(H, axis=1, keepdims=True); U = H / r; M = U[Q]; C = np.empty_like(M)
        for i in range(4):
            for j in range(4):
                a = M[:, [a for a in range(4) if a != i]][:, :, [b for b in range(4) if b != j]]
                C[:, i, j] = (-1) ** (i + j) * (a[:, 0, 0] * (a[:, 1, 1] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 1]) - a[:, 0, 1] * (a[:, 1, 0] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 0]) + a[:, 0, 2] * (a[:, 1, 0] * a[:, 2, 1] - a[:, 1, 1] * a[:, 2, 0]))
        d = (M[:, 0] * C[:, 0]).sum(1) * sg; z = np.clip(-(d - tau) / tau, -50, 50); v = -1 / (1 + np.exp(-z)) / tau * sg
        D = np.zeros((n + 1, 4)); np.add.at(D, Q.ravel(), (C * v[:, None, None]).reshape(-1, 4)); D /= r; D -= (D * U).sum(1, keepdims=True) * U
        return np.logaddexp(0, z).sum(), gather(D[:n]).ravel(), d
    best = (999, None); tried += 1
    for trial in range(starts):
        x = (A[gen] + rng.normal(size=(len(gen), 4)) * (0 if trial == 0 else .01 * 1.3 ** trial)).ravel()
        for tau in (.01, .003, .001, .0003, .0001, .00003):
            x = minimize(lambda x: f(x, tau)[:2], x, jac=True, method='L-BFGS-B', options=dict(maxiter=300)).x; bad = int((f(x, tau)[2] <= 0).sum())
            if bad < best[0]: best = (bad, x.copy())
            if not bad: break
        if not best[0]: break
    print('solution', w[1], 'wrong signs', best[0], 'of', len(quads), flush=True)
    if not best[0]:
        done += 1; H = spread(best[1].reshape(-1, 4)) / [1, 1, 1, 1 / size]; H /= np.abs(H).max(axis=1, keepdims=True)
        json.dump({'planes': [[int(round(v * 10 ** 12)) for v in h] for h in H], 'cells': [int(v) for v in w[w.index('cells') + 1:]]}, open(sys.argv[5] + w[1] + '.json', 'w'))
print('realized', done, 'of', tried)
