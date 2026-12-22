"""Move the planes of a symmetric solid (half-turn about z, or the three half-turns with D2) inside its realization space so that its smallest feature grows.
Feature = shortest edge, smallest distance between two disjoint edges, smallest vertex-to-face distance; all divided by the diameter.
usage: polish_sym.py IN.json OUT.json SECONDS [seed [D2]]     sequential linear programming with a trust region; the map never changes (exact check at the end)"""
import sys, json, time, itertools, numpy as np
from scipy.optimize import linprog
inp, out, T = sys.argv[1], sys.argv[2], float(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 0)
d = json.load(open(inp)); H0 = np.array(d['planes'], float); L = {int(k): v for k, v in d['links'].items()}; n = len(H0)
H0 /= np.linalg.norm(H0[:, :3], axis=1)[:, None]
G = [(-1, -1, 1, 1), (1, -1, -1, 1), (-1, 1, -1, 1)] if len(sys.argv) > 5 and sys.argv[5] == 'D2' else [(-1, -1, 1, 1)]
orb = []; seen = set()          # orbits: list of (plane, group element, sign); the first plane carries the parameters
for i in range(n):
    if i in seen: continue
    o = [(i, np.ones(4), 1)]; seen.add(i)
    for g in G:
        im = H0[i] * g; j = min(range(n), key=lambda k: min(np.abs(H0[k] - im).sum(), np.abs(H0[k] + im).sum())); s = 1 if np.abs(H0[j] - im).sum() < np.abs(H0[j] + im).sum() else -1
        if j not in seen: o.append((j, np.array(g, float), s)); seen.add(j)
    orb.append(o)
def planes(x):
    H = np.zeros((n, 4)); k = 0
    for o in orb:
        i = o[0][0]
        if len(o) == 1: H[i] = [0, 0, np.sign(H0[i, 2]), x[k]]; k += 1
        else:
            h = x[k:k+4] / np.linalg.norm(x[k:k+3]); k += 4
            for j, g, s in o: H[j] = s * h * g
    return H
x = np.concatenate([[H0[o[0][0], 3]] if len(o) == 1 else H0[o[0][0]] for o in orb])
vid = {}; F = []
for X in range(n):
    l = L[X]; F.append([vid.setdefault(tuple(sorted((X, l[i], l[(i+1) % len(l)]))), len(vid)) for i in range(len(l))])
tri = np.array(sorted(vid, key=vid.get)); ed = np.array(sorted({tuple(sorted((f[i], f[(i+1) % len(f)]))) for f in F for i in range(len(f))}))
ee = np.array([(a, b) for a in range(len(ed)) for b in range(a+1, len(ed)) if not set(ed[a]) & set(ed[b])]); vf = np.array([(v, X) for v in range(len(tri)) for X in range(n) if X not in tri[v]])
def verts(H): return np.linalg.solve(H[tri][:, :, :3], -H[tri][:, :, 3:])[:, :, 0]
def segseg(p1, q1, p2, q2):
    d1 = q1 - p1; d2 = q2 - p2; r = p1 - p2; a = (d1*d1).sum(1); e = (d2*d2).sum(1); f = (d2*r).sum(1); c = (d1*r).sum(1); b = (d1*d2).sum(1); den = a*e - b*b
    s = np.clip(np.where(den > 1e-14, (b*f - c*e) / np.where(den > 1e-14, den, 1), 0), 0, 1); t = (b*s + f) / e; t2 = np.clip(t, 0, 1); s = np.where(t2 != t, np.clip((b*t2 - c) / a, 0, 1), s)
    return np.linalg.norm(p1 + d1*s[:, None] - p2 - d2*t2[:, None], axis=1)
def feats(x):
    H = planes(x); V = verts(H); D = np.sqrt(((V[:, None] - V[None])**2).sum(2).max())
    q1 = np.linalg.norm(V[ed[:, 0]] - V[ed[:, 1]], axis=1); q2 = segseg(V[ed[ee[:, 0], 0]], V[ed[ee[:, 0], 1]], V[ed[ee[:, 1], 0]], V[ed[ee[:, 1], 1]])
    q3 = np.full(len(vf), 9.0 * D)
    for X in range(n):
        m = vf[:, 1] == X; p = V[vf[m, 0]]; h = H[X]; dist = p @ h[:3] + h[3]; a = np.argmax(np.abs(h[:3])); u, w = (a+1) % 3, (a+2) % 3; pr = p - dist[:, None] * h[:3]; Q = V[F[X]]; ins = np.zeros(len(p), bool)
        for i in range(len(Q)):
            A, B = Q[i-1], Q[i]; c = (A[w] > pr[:, w]) != (B[w] > pr[:, w])
            with np.errstate(divide='ignore', invalid='ignore'): ins ^= c & (pr[:, u] < (B[u] - A[u]) * (pr[:, w] - A[w]) / (B[w] - A[w]) + A[u])
        z = q3[m]; z[ins] = np.abs(dist[ins]); q3[m] = z
    return np.concatenate([q1, q2, q3]) / D
sys.path.insert(0, '../../code')
from fractions import Fraction as Fr
from ladder_exact import verify
def ok(x): v = verify([[Fr(float(c)).limit_denominator(10**14) for c in h] for h in planes(x)], L); return v['EMBEDDED']
def climb(x, t1):
    best = feats(x).min(); r = min(.02, 3 * best); it = 0
    while time.time() < t1 and r > min(1e-6, best * 1e-3):
        it += 1; q = feats(x); J = np.zeros((len(q), len(x))); h = min(1e-6, r * 1e-2)
        if it % 20 == 0: print('   it %d best %.3g r %.3g' % (it, best, r), flush=True)
        for k in range(len(x)): e = np.zeros(len(x)); e[k] = h; J[:, k] = (feats(x+e) - feats(x-e)) / (2*h)
        m = q < best * 4 + 6 * r; J = np.nan_to_num(np.clip(J, -1e4, 1e4))
        A = np.hstack([-J[m], np.ones((m.sum(), 1))]); res = linprog(np.r_[np.zeros(len(x)), -1], A_ub=A, b_ub=q[m], bounds=[(-r, r)] * len(x) + [(None, None)], method='highs')
        if res.status != 0: r *= .5; continue
        y = x + res.x[:-1]; b = feats(y).min()
        if b > best * (1 + 1e-6) and ok(y): x = y; best = b; r = min(r * 1.6, .1)
        else: r *= .5
    return x, best
t0 = time.time(); best = feats(x).min(); print('start', best, 'valid', ok(x)); x, best = climb(x, t0 + T); it = 0; print('first climb %.5f' % best, flush=True)
while time.time() - t0 < T:
    it += 1; y = x.copy(); s = 10 ** rng.uniform(-3, -1.2)
    for _ in range(60):
        z = x + s * rng.standard_normal(len(x)) * (rng.random(len(x)) < rng.choice([.2, .5, 1]))
        if ok(z): y = z; break
        s *= .8
    else: continue
    y, b = climb(y, t0 + T)
    if b > best * (1 + 1e-5): x, best = y, b; print('%4d s kick %d best %.5f' % (time.time() - t0, it, best), flush=True)
H = planes(x); print('final', best, 'iterations', it, 'valid', ok(x)); json.dump({'planes': H.tolist(), 'links': d['links'], 'feature': best}, open(out, 'w'))
