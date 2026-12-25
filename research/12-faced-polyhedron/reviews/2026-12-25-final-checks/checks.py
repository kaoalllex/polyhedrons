"""Checks behind the final version of the strategy of 2026-12-25; the tables are in README.md.  Run it in this folder; needs numpy.

    python3 checks.py start                      are the start planes of solids-8.txt cut out of known solids?
    python3 checks.py sample S12 DIR OUT         types with 12 faces by the solids with 8 faces they are glued from; writes the types glued with K1 or K2 and samples of 40
    python3 checks.py right PLACES11 OUT         (VERB lines of glue11 for the places that TEST found) the same places as "solid, pairs, flips"
    python3 checks.py places SOLIDS RIGHT DIR OUT   places where the beam lies on a part K1 or K2 as it does with 11 faces, as numbers for ONLY of glue.cpp
    python3 checks.py mix FILE LINE SEED STEPS   how far the planes of a solid move under the random start (BURN of glue.cpp)

DIR holds the binary solids8 of ../2026-12-25-blocks/solids.cpp, S12 is the file of the 3,350 types that walk.cpp makes (blocks page)."""
import collections, itertools, math, os, random, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '../2026-12-25-blocks'); sys.path.insert(0, B)
import structure as s


def start(s12):
    """planes up to a factor, seven digits"""
    def norm(p): v = np.array(p) / np.linalg.norm(p); return tuple(np.round(v * np.sign(v[np.argmax(np.abs(v))]), 7) + 0.)
    L = [{norm(p) for p in P} for _, P, _, _ in s.types(s12)]
    for i, (n, P, _, _) in enumerate(s.types(os.path.join(B, 'solids-8.txt'))): k = {norm(p) for p in P}; c = [len(k & m) for m in L]; print('K%d: %d of its 8 planes are planes of one known solid with 12 faces (type %d)' % (i + 1, max(c), c.index(max(c))))


def signs8(P, side): D = s.signs(P, side); return np.array([D[q] for q in s.Q4])
def ordered(P, side, n): o = [j for p in s.pairs(n) for j in p]; return [P[j] for j in o], sum((side >> j & 1) << k for k, j in enumerate(o))
def part(P, side, idx): return [P[i] for i in idx], sum((side >> i & 1) << j for j, i in enumerate(idx))


def sample(f, d, out):
    raw = {}
    for l in open(f): raw.setdefault(l.split('|')[0], l)
    raw = list(raw.values()); L = list(s.types(f)); known = {s.eight(*ordered(P, side, 8))[0]: 'K%d' % (i + 1) for i, (_, P, _, side) in enumerate(s.types(os.path.join(B, 'solids-8.txt')))}; T = collections.defaultdict(list)
    for t, ((n, P, _, side), r) in enumerate(zip(L, s.smaller(L, 8, d))):
        A = [(set(i), known.get(s.eight(*part(P, side, i))[0], 'new')) for i, _ in r]
        T[', '.join(sorted({a[1] + ' ' + b[1] if a[1] < b[1] else b[1] + ' ' + a[1] for a, b in itertools.combinations(A, 2) if len(a[0] | b[0]) == n and len(a[0] & b[0]) == 4})) or 'none'].append(t)
    for u, v in sorted(T.items(), key=lambda x: -len(x[1])): print('%5d types: %s' % (len(v), u))
    first = lambda u: 'K1' in u or 'K2' in u
    for name, v in (('k12', [t for u, w in T.items() if first(u) for t in w]), ('k34', [t for u, w in T.items() if u != 'none' and not first(u) for t in w])):
        open(os.path.join(out, 'types-%s.txt' % name), 'w').writelines(raw[t] for t in v); open(os.path.join(out, 'sample-%s.txt' % name), 'w').writelines(raw[t] for t in random.Random(12).sample(v, 40)); print(name, len(v), 'types')


def right(f, out):
    with open(out, 'w') as g:
        for l in open(f):
            m = re.search(r"place \d+: A (\d), B 0,((?: \d'?-\d)+)", l)
            if m: x = sorted(m[2].split()); g.write('%s %s %s %d %d\n' % (m[1], x[0][-1], x[1][-1], "'" in x[0], "'" in x[1]))


def places(f, r, d, out):
    R = [tuple(map(int, l.split())) for l in open(r)]; K = [signs8(*ordered(P, side, 8)) for _, P, _, side in s.types(os.path.join(B, 'solids-8.txt'))]; L = list(s.types(f)); m = L[0][0] // 2; order = list(itertools.permutations(range(m), 2)); idx = []; per = collections.Counter()
    for t, ((n, P, _, side), small) in enumerate(zip(L, s.smaller(L, 8, d))):
        got = set()
        for ix, _ in small:
            W = signs8(*part(P, side, ix))[s.PI] ^ s.PS; pr = [s.pairs(n).index((ix[2 * j], ix[2 * j + 1])) for j in range(4)]       # row k: the part read in the order ORD[k]
            for o, w in zip(s.ORD, W):
                for a, p0, p1, f0, f1 in R:
                    if np.array_equal(w, K[a]) or np.array_equal(w, ~K[a]): x, y = o[2 * p0 + f0], o[2 * p1 + f1]; got.add(4 * order.index((pr[x // 2], pr[y // 2])) + (x & 1) + 2 * (y & 1))
        per[len(got)] += 1; idx += sorted(4 * len(order) * t + g for g in got)
    open(out, 'w').write('\n'.join(map(str, idx)) + '\n'); print(len(L), 'types,', len(idx), 'of', 4 * len(order) * len(L), 'places; places per type:', dict(per))


def mix(f, line, seed, steps):
    """cross-ratios of determinants do not change under projective maps, so their change shows how far the solid has moved"""
    n, P, _, side = list(s.types(f))[line]; A = np.array(ordered(P, side, n)[0], float); A /= np.linalg.norm(A, axis=1)[:, None]; q4 = np.array(list(itertools.combinations(range(n), 4))); ix = {tuple(q): i for i, q in enumerate(q4.tolist())}; R = random.Random(seed); X = []
    for _ in range(400): i, j, a, b, c, d = R.sample(range(n), 6); X.append([ix[tuple(sorted(t))] for t in ((i, a, c, d), (j, b, c, d), (i, b, c, d), (j, a, c, d))])
    X = np.array(X); near = [np.where((q4 // 2 == p).any(1))[0] for p in range(n // 2)]; pos = np.linalg.det(A[q4]) > 0
    def inv(A): l = np.log(np.abs(np.linalg.det(A[q4]))); return l[X[:, 0]] + l[X[:, 1]] - l[X[:, 2]] - l[X[:, 3]]
    first, acc, out = inv(A), 0, []
    for k in range(1, steps + 1):
        z = .3 * math.exp(math.log(.002) + R.random() * math.log(500.)); p = R.randrange(n // 2); v = A[2 * p].copy()
        if R.random() < .4: v[R.randrange(4)] += z * R.gauss(0, 1)
        else: v += z * np.array([R.gauss(0, 1) for _ in range(4)])
        C = A.copy(); C[2 * p] = v / np.linalg.norm(v); C[2 * p + 1] = C[2 * p][[2, 3, 0, 1]]
        if ((np.linalg.det(C[q4[near[p]]]) > 0) == pos[near[p]]).all(): A = C; acc += 1
        if k in (100, 300, 1000, 3000, 10000, 30000, 100000, 300000): out.append('%d: %.2f' % (k, np.sqrt(np.mean((inv(A) - first) ** 2))))
    print('%s line %d seed %d: %.0f %% accepted; mean change after steps %s' % (os.path.basename(f), line, seed, 100 * acc / steps, ', '.join(out)))


if __name__ == '__main__':
    a = sys.argv; {'start': lambda: start(a[2] if len(a) > 2 else os.path.join(B, 'state/s12.txt')), 'sample': lambda: sample(*a[2:5]), 'right': lambda: right(*a[2:4]), 'places': lambda: places(*a[2:6]), 'mix': lambda: mix(a[2], int(a[3]), int(a[4]), int(a[5]))}[a[1]]()
