"""What the known solids with a half-turn have in common.  Files: lines "n plane ... | infinity | cells | side" in core coordinates (planes a b c d, pairs of sheets, x last for an odd number).

    python3 structure.py complexes FILE        neighbourly complexes behind the planes, points off balance
    python3 structure.py blocks FILE           eight-plane blocks (tetrahedron and four caps): pattern, pairs of planes in no block
    python3 structure.py inner FILE K DIR      half-turn symmetric subsets of K planes that carry a solid with K faces and the same inner sides
    python3 structure.py unions FILE DIR       two such solids with 7 or 8 faces that cover all planes: how many planes are common, and which kind
    python3 structure.py plain DIR FILE.json ...   the same for registered solids (integer planes, cells), all subsets of planes, no symmetry used
    python3 structure.py cells FILE K DIR      which cells are solid, by (cell in the smaller solid, number of the other planes with the cell on their inner side)
    python3 structure.py replace FILE DIR      every pair of planes replaced by one plane that the half-turn keeps: solids with n - 1 faces

DIR holds the binaries solids7, solids8, ... of solids.cpp (cc.sh DIR/solids7 solids.cpp 7).  Orders are floating point; every set of planes is taken once.
A cell and its opposite in projective space are two lifts; a solid is a set of lifts, and a change of all signs gives the same solid."""
import collections, itertools, json, math, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../2026-12-24-words-for-fifteen'))
from common import cells


def name(i, n): return 'abcd'[i] if i < 4 else 'x' if n % 2 and i == n - 1 else '%d%s' % ((i - 4) // 2, "'" * (i % 2))
def pairs(n): return [(0, 2), (1, 3)] + [(i, i + 1) for i in range(4, n - 1, 2)]


def types(f, every=False):
    """number of planes, planes, solid cells, side (bit: solid on the negative side); one solid for every set of planes"""
    seen = set()
    for l in open(f):
        a = l.split('|'); w = a[0].split()
        if a[0] in seen and not every: continue
        seen.add(a[0]); n = int(w[0]); yield n, [tuple(map(float, x.split(','))) for x in w[1:1 + n]], set(map(int, a[2].split())), int(a[3].split()[0])


def signs(P, side):
    """signs of all determinants of four planes, turned inwards"""
    Q = np.array(P, float); Q /= np.abs(Q).max(1)[:, None]; Q[[i for i in range(len(P)) if side >> i & 1]] *= -1
    q4 = list(itertools.combinations(range(len(P)), 4)); return dict(zip(q4, np.linalg.det(Q[np.array(q4)]) > 0))


def fivesets(D, n):
    """five planes whose inner normals have a positive relation"""
    return [frozenset(z) for z in itertools.combinations(range(n), 5) if len({D[z[:i] + z[i + 1:]] != (i % 2 == 1) for i in range(5)}) == 1]


def offbalance(D, n):
    """points of three planes where the numbers of other planes on the inner side are not as equal as possible"""
    bad, low = 0, (n - 4) // 2 if n % 2 == 0 else (n - 3) // 2
    for t in itertools.combinations(range(n), 3):
        k = 0
        for q in range(n):
            if q not in t: z = tuple(sorted(t + (q,))); k += D[z] != ((3 - z.index(q)) % 2 == 1)
        bad += k not in ((low, low + 1) if n % 2 == 0 else (low,))
    return bad


def complexes(f):
    C, O = collections.Counter(), collections.defaultdict(collections.Counter)
    for n, P, _, side in types(f):
        D = signs(P, side); F = fivesets(D, n); M = np.zeros((n, n), int)
        for z in F: M[np.ix_(sorted(z), sorted(z))] += 1
        key = (n, len(F), tuple(sorted(tuple(sorted(r)) for r in M.tolist()))); C[key] += 1; O[key][offbalance(D, n)] += 1
    print(sum(C.values()), 'types,', len(C), 'complexes (told apart by the numbers of five-sets through two planes)')
    for k, c in C.most_common(): print('  %5d types with %d planes: %d five-sets; points off balance: %s' % (c, k[0], k[1], dict(sorted(O[k].items()))))


def blocks(f):
    T = collections.Counter()
    for n, P, _, side in types(f):
        F = fivesets(signs(P, side), n); K = []
        for s in itertools.combinations(range(n), 8):
            G = [z for z in F if z <= set(s)]; c = collections.Counter(i for z in G for i in z)
            if len(G) != 12 or sorted(c.values()) != [6] * 4 + [9] * 4: continue
            caps = {i for i in s if c[i] == 9}
            if all(len(z & caps) == 3 for z in G): K.append((s, tuple(sorted(caps)), tuple(i for i in s if i not in caps)))
        cover = {p for s, _, _ in K for p in itertools.combinations(s, 2)}; T[n, n * (n - 1) // 2 - len(cover), len(K), tuple('%s | %s' % (' '.join(name(i, n) for i in t), ' '.join(name(i, n) for i in c)) for _, c, t in K[:9])] += 1
    for (n, o, m, k), c in T.most_common(): print('%d types with %d planes: %d blocks, %d pairs of planes in no block; tetrahedron | caps: %s' % (c, n, m, o, ' ;  '.join(k)))


def lifts(P): f = (1 << len(P)) - 1; A = cells(P); return A | {f ^ c for c in A}


def sides(C, A, n):
    """planes with the solid on the negative side; None if a plane has no face or two sides"""
    g = 0
    for p in range(n):
        s = {c >> p & 1 for c in C if c ^ 1 << p in A and c ^ 1 << p not in C}
        if len(s) != 1: return None
        g |= (s == {0}) << p
    return g


def run(binary, problems):
    out = subprocess.run([binary], input=''.join(problems), capture_output=True, text=True, check=True).stdout.splitlines(); res, cur = [], []
    for l in out:
        if l[0] == 'S': cur.append(set(map(int, l.split()[2:])))
        else: res.append(cur); cur = []
    return res


def problem(P, k): return ' '.join(','.join(repr(x) for x in p) for p in P) + ' | ' + ' '.join(map(str, [i ^ 1 for i in range(k // 2 * 2)] + [k - 1] * (k % 2))) + '\n'


def smaller(L, k, d):
    """for every type the solids on k of its planes with the same inner sides: (planes, cells)"""
    prob, ids, res = [], [], [[] for _ in L]; f = (1 << k) - 1
    for t, (n, P, _, side) in enumerate(L):
        for s in itertools.combinations(range(len(pairs(n))), k // 2): idx = [i for j in s for i in pairs(n)[j]] + [n - 1] * (k % 2); prob.append(problem([P[i] for i in idx], k)); ids.append((t, idx))
    for (t, idx), sol in zip(ids, run(os.path.join(d, 'solids%d' % k), prob)):
        n, P, _, side = L[t]; w = sum((side >> i & 1) << j for j, i in enumerate(idx))
        for X in sol:
            g = sides(X, lifts([P[i] for i in idx]), k)
            if g == f ^ w: X, g = {f ^ c for c in X}, w
            if g == w: res[t].append((idx, X)); break
    return res


def inner_solids(f, k, d):
    L = list(types(f)); T = collections.Counter(tuple(' '.join(name(i, L[t][0]) for i in idx) for idx, _ in r) for t, r in enumerate(smaller(L, k, d)))
    print(len(L), 'types'); [print('  %4d types: %s' % (c, ' ;  '.join(p) or 'none')) for p, c in T.most_common()]


Q4 = list(itertools.combinations(range(8), 4)); ORD = [[2 * p[i // 2] + (i & 1 ^ fl >> i // 2 & 1) for i in range(8)] for p in itertools.permutations(range(4)) for fl in range(16)]
PI = np.array([[Q4.index(tuple(sorted(o[i] for i in q))) for q in Q4] for o in ORD]); PS = np.array([[sum(o[q[i]] > o[q[j]] for i in range(4) for j in range(i + 1, 4)) % 2 for q in Q4] for o in ORD], bool)


def eight(P, side):
    """eight planes in pairs of the half-turn: a name that does not depend on the order, and the planes of the tetrahedron of the block"""
    D = signs(P, side); s = np.array([D[q] for q in Q4])[PI] ^ PS; c = collections.Counter(i for z in fivesets(D, 8) for i in z)
    return min(map(bytes, np.packbits(np.vstack([s, ~s]), axis=1))), {i for i in range(8) if c[i] == 6}


def unions(f, d):
    known = {}
    for i, (n, P, _, side) in enumerate(types(os.path.join(HERE, 'solids-8.txt'))): o = [j for p in pairs(8) for j in p]; known[eight([P[j] for j in o], sum((side >> j & 1) << k for k, j in enumerate(o)))[0]] = 'K%d' % (i + 1)
    L = list(types(f)); small = {k: smaller(L, k, d) for k in ((7, 8) if L[0][0] % 2 else (8,))}; T = collections.Counter()
    for t, (n, P, _, side) in enumerate(L):
        A = []
        for k, r in small.items():
            for idx, _ in r[t]:
                if k == 7: A.append((set(idx), '7', set()))
                else: key, tet = eight([P[i] for i in idx], sum((side >> i & 1) << j for j, i in enumerate(idx))); A.append((set(idx), known.get(key, 'new'), {idx[i] for i in tet}))
        U = ['%s over %s' % (' and '.join(sorted([a[1], b[1]])), '/'.join(sorted(''.join(sorted('T' if i in x[2] else 'C' for i in a[0] & b[0])) for x in (a, b) if x[1] != '7'))) for a, b in itertools.combinations(A, 2) if len(a[0] | b[0]) == n and len(a[0] & b[0]) == 4]
        T[tuple(sorted(collections.Counter(U).items()))] += 1
    print(len(L), 'types.  Pairs of inner solids that share four planes and cover all; the four planes: T in the tetrahedron of the block, C caps')
    for u, c in T.most_common(): print('  %5d types: %s' % (c, ', '.join(k if m == 1 else '%d times %s' % (m, k) for k, m in u) or 'none'))


def plain(d, files):
    for f in files:
        J = json.load(open(f)); n = len(J['planes']); P = [tuple(float(x) / max(map(abs, p)) for x in p) for p in J['planes']]; A = lifts(P); C = set(J['cells']); side = sides(C, A, n); got = {}
        for k in (7, 8):
            subs = list(itertools.combinations(range(n), k)); g1, other, full = [], 0, (1 << k) - 1
            for s, sol in zip(subs, run(os.path.join(d, 'solids%d' % k), [problem([P[i] for i in s], 0).split('|')[0] + '\n' for s in subs])):
                w = sum((side >> i & 1) << j for j, i in enumerate(s))
                if any(sides(X, lifts([P[i] for i in s]), k) in (w, full ^ w) for X in sol): g1.append(set(s))
                else: other += bool(sol)
            got[k] = g1, other
        T = collections.Counter('%d and %d over %d' % (len(a), len(b), len(a & b)) for a, b in itertools.combinations(got[7][0] + got[8][0], 2) if len(a | b) == n)
        print('%s: %d solids with 7 faces on the same sides (%d on others), %d with 8 (%d); pairs that cover all planes: %s' % (os.path.basename(f), len(got[7][0]), got[7][1], len(got[8][0]), got[8][1], dict(T) or 'none'), flush=True)


def celltable(f, k, d):
    H = collections.Counter(); L = list(types(f, True)); num = 0
    for (n, P, R, side), r in zip(L, smaller(L, k, d)):
        A = lifts(P); assert R <= A and sides(R, A, n) == side
        for idx, X in r:
            num += 1
            for c in A: H[sum((c >> j & 1) << t for t, j in enumerate(idx)) in X, sum((c ^ side) >> j & 1 for j in range(n) if j not in idx), c in R] += 1
    print('%d solids, %d smaller solids with %d faces' % (len(L), num, k))
    for a, z in sorted({q[:2] for q in H}): print('   %s the smaller solid, inside of %2d other planes: solid %6d, empty %6d' % ('in    ' if a else 'not in', z, H[a, z, True], H[a, z, False]))


def replace(f, d):
    cnt = collections.defaultdict(lambda: [0, 0, 0]); seen = set()
    for n, P, _, side in types(f):
        pr = pairs(n)
        for j in range(len(pr)):
            Q = [P[i] for k in range(len(pr)) if k != j for i in pr[k]]; key = tuple(signs(Q, 0).values())
            if key in seen: continue
            seen.add(key); y = np.array(Q); tr = np.array(list(itertools.combinations(range(n - 2), 3))); m = np.stack([(-1) ** (c + 1) * np.linalg.det(np.delete(y[tr], c, 2)) for c in range(4)], 1)
            ev = sorted(np.arctan2(m[:, 0] + m[:, 2], -(m[:, 1] + m[:, 3])) % math.pi); ev.append(ev[0] + math.pi); mid = [(a + b) / 2 for a, b in zip(ev, ev[1:]) if b - a > 1e-9]
            res = run(os.path.join(d, 'solids%d' % (n - 1)), [problem(Q + [(math.cos(p), math.sin(p)) * 2], n - 1) for p in mid]); c = cnt['a c' if j == 0 else 'b d' if j == 1 else 'sheets']; c[0] += 1; c[1] += len(mid); c[2] += sum(bool(r) for r in res)
    for k, (t, p, h) in cnt.items(): print('without %-6s %4d types of planes, %6d places of the new plane, %d with a solid' % (k + ':', t, p, h))


if __name__ == '__main__':
    a = sys.argv; {'complexes': lambda: complexes(a[2]), 'blocks': lambda: blocks(a[2]), 'inner': lambda: inner_solids(a[2], int(a[3]), a[4]), 'unions': lambda: unions(a[2], a[3]), 'plain': lambda: plain(a[2], a[3:]), 'cells': lambda: celltable(a[2], int(a[3]), a[4]), 'replace': lambda: replace(a[2], a[3])}[a[1]]()
