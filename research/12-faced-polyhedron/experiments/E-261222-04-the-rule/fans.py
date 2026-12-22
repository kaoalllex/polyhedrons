"""Fans: n = 4k planes near the four faces of a tetrahedron, group D2 (nested.py makes the planes).

Sheet i of a bundle is far from the sheets after it. The line where they cross has the values (A_i, -1, B_i) at the corners V1, V2, V3 of the
face. Fan: A and B fall, A/B and (A+1)/(B+1) grow. Then every line cuts off V2 and every two lines meet beyond the side V1V2.
Class of a fan: the sides on which its lines meet the line V1V3, from the farthest crossing to the nearest ("-": beyond V1), and the
orientation of every three lines.

usage: fans.py survey K SEED SECONDS STEPS RUNS DELTA       all classes evenly
       fans.py search K SEED SECONDS STEPS DELTA [BATCH]    neighbours of the best classes; table in search_K_SEED.json
Run in a folder with the tool `anf` (build.sh); solids are saved there as a9_D2_*.txt. Energies are floating point: a solid is a candidate until
it passes the exact checks, and a miss says nothing about a class."""
import sys, os, json, time, itertools, collections, subprocess
import numpy as np
from nested import V, planes, raw

def bundle(A, B, delta, eps=.2):
    u = []
    for i, (a, b) in enumerate(zip(A, B)): x = np.linalg.solve(V, [a, -1, b]); u.append(eps * delta**i * x / np.linalg.norm(x))
    return np.array(u + [np.zeros(3)])

def lines(A, B): return [(round(float(2/(a+1)), 4), round(float(2/(b+1)), 4)) for a, b in zip(A, B)]      # as in nested.py

class Fans:
    def __init__(self, k, seed, delta):
        self.k, self.q, self.delta, self.tag = k, k-1, delta, 'fans_%d_%d' % (k, seed); self.rng = np.random.default_rng(seed)
        self.tr = list(itertools.combinations(range(k-1), 3)); self.pool = collections.defaultdict(list)
    def draw(self, n=200000, keep=40):
        rng, q = self.rng, self.q; A = np.exp(np.sort(rng.uniform(.05, 3, (n, q)), axis=1)[:, ::-1]); m = rng.integers(0, q+1, n)
        r = np.exp(np.sort(rng.uniform(.005, .8, (n, q)) * np.where(np.arange(q)[None] < m[:, None], -1, 1), axis=1)); B = A/r; z = (A+1)/(B+1)
        ok = np.all(np.diff(B) < 0, axis=1) & np.all(np.diff(z) > 0, axis=1) & (B.min(1) > 1)
        for a, b in zip(A[ok], B[ok]):
            c = self.cls(a, b)
            if len(self.pool[c]) < keep: self.pool[c].append((a, b))
    def cls(self, A, B):
        c = (A+B)/(A-B)
        return ''.join('+' if c[i] > 0 else '-' for i in np.argsort(-abs(c))), ''.join('+' if (B[j]-B[i])*(A[l]-A[i]) - (A[j]-A[i])*(B[l]-B[i]) > 0 else '-' for i, j, l in self.tr)
    def energy(self, P, steps, runs):
        """lowest energy over `runs` cell annealings, for every fan of P"""
        f = self.tag + '.txt'
        with open(f, 'w') as o:
            for A, B in P: o.write(raw(planes(bundle(A, B, self.delta)), [(1 << 4*self.k) - 1]) + '\n')
        env = dict(os.environ, SOL=f, FIXP=str(runs), FIRST='1', RB='1', SG='-1', PD='.5', PR='0', MD='1', EM='30', ES='0', TRY='1000000', TD='1e-15', TV='1e-16', ZM='0')
        r = subprocess.run(['./anf', 'D2', ','.join('g'*self.k), '3600', str(self.rng.integers(1, 10**6)), '.8', '.4', str(steps), '1', '1', '1.6', '1.6', '1'], env=env, text=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE).stderr
        E = [99.]*len(P)
        for x in map(str.split, r.splitlines()):
            if x[:1] == ['T'] and x[2] != 'deg': E[int(x[1])] = abs(float(x[2]))
        return E
    def near(self, x, known):
        """a fan whose class differs from that of x in at most three signs, new if possible"""
        rng, q = self.rng, self.q; a, b = x; c0 = ''.join(self.cls(a, b)); out = None
        for _ in range(400):
            s = rng.choice([.02, .05, .12, .3]); A = np.exp(np.log(a) + rng.normal(0, s, q)*(rng.random(q) < .6)); r = np.log(a/b) + rng.normal(0, s*.5, q)*(rng.random(q) < .6); B = A/np.exp(r); z = (A+1)/(B+1)
            if np.all(np.diff(A) < 0) and np.all(np.diff(B) < 0) and np.all(np.diff(z) > 0) and np.all(np.diff(r) > 0) and B.min() > 1 and A.max() < 40:
                c = self.cls(A, B); d = sum(p != t for p, t in zip(''.join(c), c0))
                if 0 < d <= 3:
                    out = (A, B)
                    if c not in known: return out
        return out

def survey(k, seed, sec, steps, runs, delta):
    F = Fans(k, seed, delta); F.draw(); F.draw(); C = collections.defaultdict(list); t0 = time.time(); print('k', k, 'classes seen', len(F.pool), flush=True)
    while time.time() - t0 < sec:
        cs = sorted(F.pool); F.rng.shuffle(cs); Q = [(tuple(c), F.pool[tuple(c)].pop()) for c in cs[:40] if F.pool[tuple(c)]]
        if not Q: break
        for (c, x), e in zip(Q, F.energy([x for _, x in Q], steps, runs)): C[c].append((e, lines(*x)))
    print('plane sets', sum(map(len, C.values())), 'with a solid', sum(e < 1e-6 for v in C.values() for e, _ in v), 'classes tried', len(C))
    for c, v in sorted(C.items(), key=lambda x: (-sum(e < 1e-6 for e, _ in x[1]), min(x[1])[0])): v.sort(); print(' '.join(c), 'sets', len(v), 'solids', sum(e < 1e-6 for e, _ in v), 'lowest', ' '.join('%.1f' % e for e, _ in v[:4]), v[0][1])

def search(k, seed, sec, steps, delta, batch=16):
    F = Fans(k, seed, delta); F.draw(); rng = F.rng; R = {}; best = 99; n = 0; t0 = time.time()      # R: class -> [lowest energy, runs, fan]
    while time.time() - t0 < sec and best > 1e-6:
        top = sorted(R, key=lambda c: R[c][0] + .15*R[c][1])[:10]; Q = [R[c][2] for c in top[:max(1, batch//4)]]
        while top and len(Q) < batch - batch//5:
            y = F.near(R[top[min(rng.integers(0, len(top)), rng.integers(0, len(top)))]][2], R)
            if y is not None: Q.append(y)
        new = [c for c in F.pool if c not in R] or list(F.pool)
        while len(Q) < batch: Q.append(F.pool[new[rng.integers(0, len(new))]][0])
        for x, e in zip(Q, F.energy(Q, steps, 1)):
            n += 1; c = F.cls(*x); o = R.setdefault(c, [99., 0, x]); o[1] += 1
            if e < o[0]: o[0], o[2] = e, x
            if e < best - 1e-6: best = e; print('%4.0f s runs %d classes %d lowest %.1f  %s  %s' % (time.time()-t0, n, len(R), e, ' '.join(c), lines(*x)), flush=True)
    T = sorted(R.items(), key=lambda x: x[1][0]); json.dump([{'class': ' '.join(c), 'lowest': round(v[0], 1), 'runs': v[1], 'lines': lines(*v[2])} for c, v in T], open('search_%d_%d.json' % (k, seed), 'w'), indent=0)
    print('end %.0f s runs %d classes %d of at least %d, lowest %s' % (time.time()-t0, n, len(R), len(F.pool), ' | '.join('%s %.1f (%d)' % (' '.join(c), v[0], v[1]) for c, v in T[:6])))

if __name__ == '__main__':
    a = sys.argv[2:]
    if sys.argv[1] == 'survey': survey(int(a[0]), int(a[1]), float(a[2]), int(a[3]), int(a[4]), float(a[5]))
    else: search(int(a[0]), int(a[1]), float(a[2]), int(a[3]), float(a[4]), *map(int, a[5:6]))
