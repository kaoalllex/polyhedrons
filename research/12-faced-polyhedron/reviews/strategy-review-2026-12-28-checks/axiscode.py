"""The code on the axis of a half-turn (ideas/I-261228-01) and two laws, read from stored solids.
    axiscode.py laws                       both laws on all stored solids with 7 to 32 faces
    axiscode.py silent                     codes of the solids with 12 faces in which two pairs do not meet on the axis
    axiscode.py count                      how many codes the axis law leaves
    axiscode.py levels N DIR..             saved states of grow.cpp in DIR: edges, convex and concave corners by missing orbits
Law 1: no corner has three concave edges.  Law 2: an edge on the axis is convex exactly if it ends where its line enters the inner side of the end plane; only at the two outermost pairs it may also be convex and leave."""
import collections
import glob
import json
import os
import sys
from itertools import combinations
from multiprocessing import Pool

import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NIGHT = os.path.join(ROOT, 'experiments', 'E-261227-04-fifteen-from-eleven')
sys.path.insert(0, NIGHT)
import patterns as P  # noqa: E402


def corners(H, C):
    """corners by kind: convex, concave, x(y+z), x+yz.  Solid on the positive side of every plane, C: its cells on one lift; whole numbers stay exact"""
    n, F, C, out = len(H), (1 << len(H)) - 1, set(C), collections.Counter()
    for t in combinations(range(n), 3):
        a, b, c = (H[i] for i in t)
        d = lambda i, j, k: a[i] * (b[j] * c[k] - b[k] * c[j]) - a[j] * (b[i] * c[k] - b[k] * c[i]) + a[k] * (b[i] * c[j] - b[j] * c[i])
        x, s = (d(1, 2, 3), -d(0, 2, 3), d(0, 1, 3), -d(0, 1, 2)), 0
        for i in range(n):
            if i not in t and sum(p * q for p, q in zip(H[i], x)) > 0:
                s |= 1 << i
        B = [1 << i for i in t]
        for s0 in (s, F ^ s ^ sum(B)):
            f = [s0 | sum(B[k] for k in range(3) if y >> k & 1) in C for y in range(8)]
            if all(any(f[y] != f[y ^ 1 << k] for y in range(8)) for k in range(3)):
                out[{1: 'convex', 7: 'concave', 3: 'x(y+z)', 5: 'x+yz'}[sum(f)]] += 1
    return out


def oriented(H, C):
    """turn the planes so that the solid is on their positive side, and rename the cells"""
    n, F, A, real = len(H), (1 << len(H)) - 1, np.array(H, float), set()
    A /= np.abs(A).max(axis=1)[:, None]
    for t in combinations(range(n), 3):
        M = A[list(t)]
        v = A @ np.array([(-1) ** i * np.linalg.det(np.delete(M, i, 1)) for i in range(4)])
        s = sum(1 << i for i in range(n) if v[i] > 0 and i not in t)
        for y in range(8):
            q = s | sum(1 << t[k] for k in range(3) if y >> k & 1)
            real |= {q, F ^ q}
    flip = 0
    for p in range(n):
        side = {c >> p & 1 for c in C if c ^ 1 << p in real and c ^ 1 << p not in C and F ^ c ^ 1 << p not in C}
        assert len(side) == 1, 'a plane with the solid on both sides'
        flip |= 0 if side == {1} else 1 << p
    return [[-x for x in h] if flip >> i & 1 else list(h) for i, h in enumerate(H)], {c ^ flip for c in C}


def paired(H, C):
    """planes 2i, 2i+1 become images under (x, y) -> (-x, -y), a kept one the last; None without such a half-turn"""
    n, H = len(H), [[x / max(map(abs, h)) for x in h] for h in H]
    left, o, kept = list(range(n)), [], []
    while left:
        i = left.pop(0)
        t = [-H[i][0], -H[i][1], H[i][2], H[i][3]]
        same = [j for j in [i] + left if max(abs(x - y) for x, y in zip(H[j], t)) < 1e-9]
        if not same:
            return None
        if same[0] == i:
            kept.append(i)
        else:
            left.remove(same[0])
            o += [i, same[0]]
    if len(kept) != n % 2:
        return None
    o += kept
    return [H[i] for i in o], {sum(1 << k for k, i in enumerate(o) if c >> i & 1) for c in C}


def turns(H, C):
    """the solid seen along each coordinate axis that is a half-turn"""
    return [r for r in (paired([[h[(a + 1) % 3], h[(a + 2) % 3], h[a], h[3]] for h in H], C) for a in range(3)) if r]


def lines(f):
    """'n planes cells ..' (grow.cpp, annealing)"""
    for x in open(f):
        w = x.split()
        if 'cells' in w:
            at = w.index('cells')
            yield [[float(y) if '/' not in y else int(y.split('/')[0]) / int(y.split('/')[1]) for y in p.split(',')] for p in w[1:at] if p.count(',') == 3], {int(c) for c in w[at + 1:] if c.isdigit()}


def inside(n, s, i, j):
    """does pair i meet the axis on the inner side of pair j, and is i one of the two outermost pairs; s: pairs on the side of the kept face where the solid is"""
    K = n // 2
    z = {k: k if n % 2 == 0 or k <= s else k - 100 for k in range(1, K + 1)}
    return z[i] < z[j] if (j % 2 == 1) == (n % 2 == 1) else z[i] > z[j], z[i] in (min(z.values()), max(z.values()))


def kinds(n, code):
    """for every pair E or L (its line enters or leaves the inner side of the end plane) and the type; * the two outermost pairs"""
    w, t = code.split()
    s, out = int(t[n // 2]) if len(t) > n // 2 else n // 4 | 1, []
    for i in range(1, n // 2 + 1):
        leaves, outer = inside(n, s, i, int(w[i - 1]))
        out.append('EL'[leaves] + t[i - 1] + '*' * outer)
    return out


def lawful(n, code):
    return all(k.strip('*') in ('Ec', 'Lr') or k == 'Lc*' for k in kinds(n, code))


def one(job):
    name, H, C, codes = job      # codes: known ones of a solid in whole numbers, None: read them
    if codes is None:
        H, C = oriented(H, C)
        codes = [' '.join(c) for c in (P.pattern(len(H), *r) for r in turns(H, C)) if c]
    return name, corners(H, C), codes, len(H)


def laws():
    fam, J = os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing', 'families'), []
    for name, f in (('7', os.path.join(NIGHT, 'bases7.txt')), ('8', os.path.join(NIGHT, 'bases8.txt')), ('11', os.path.join(NIGHT, 'bases11.txt')), ('12, annealing', os.path.join(ROOT, 'experiments', 'E-261226-04-annealing-without-filters', 'results', 'solids-12.txt')),
                    ('12, P1 and P2', os.path.join(fam, '12-faces-16-solids.txt')), ('12, inside 16', os.path.join(NIGHT, 'bases12i.txt')), ('16, known family', os.path.join(fam, '16-faces-112-solids.txt'))):
        J += [(name, H, C, None) for H, C in lines(f)]
    for name, f in (('16, second kind', os.path.join(NIGHT, 'results', 'solids', '16-faces.json')), ('16, second kind', os.path.join(NIGHT, 'results', 'solids', '16-faces-walk.json')), ('16, three new codes', os.path.join(os.path.dirname(os.path.abspath(__file__)), '16-faces-three-codes.json'))):
        J += [(name, x['planes'], x['cells'], [x['code'].replace('-', ' ')] if 'code' in x else []) for x in json.load(open(f))]
    for f in sorted(glob.glob(os.path.join(ROOT, 'witnesses', 's1_*.json'))):
        d = json.load(open(f))
        if 'cells' in d and all(isinstance(x, int) for h in d['planes'] for x in h):
            J.append(('witnesses, %d faces' % len(d['planes']), d['planes'], d['cells'], []))
    T, convex, bad, codes = collections.Counter(), collections.defaultdict(collections.Counter), collections.Counter(), collections.Counter()
    with Pool(6) as pool:
        for name, k, c, n in pool.imap_unordered(one, J, 4):
            T[name] += 1
            convex[name][k['convex']] += 1
            codes[name] += len(c)
            bad['law 1'] += k['concave'] > 0
            bad['law 2'] += sum(not lawful(n, x) for x in c)
    for name in sorted(T):
        print('%-24s %4d solids, %4d codes, convex corners: solids %s' % (name, T[name], codes[name], dict(convex[name])))
    print(sum(T.values()), 'solids,', sum(codes.values()), 'codes; exceptions to law 1:', bad['law 1'], ', to law 2:', bad['law 2'])


def silent(H, C):
    """the code from below; '-' and '.' for a pair whose edge does not cross the axis"""
    n = len(H)
    K, F, sol = n // 2, (1 << n) - 1, lambda q: q in C or F ^ q in C
    z = [-H[2 * i][3] / H[2 * i][2] for i in range(K)]
    order = sorted(range(K), key=lambda i: z[i])
    no, ring, types = {i: j + 1 for j, i in enumerate(order)}, '', ''
    for i in order:
        r, cross = sum(1 << j for j in range(n) if j // 2 != i and H[j][2] * z[i] + H[j][3] > 0), []
        for k in range(K):
            if k != i:
                al, be = H[2 * k][2] * z[i] + H[2 * k][3], H[2 * k][0] * H[2 * i][1] - H[2 * k][1] * H[2 * i][0]
                cross.append((abs(al / be), k, 2 * k + (al * be > 0)))
        around = lambda r: sum(sol(r | b << 2 * i) for b in range(4))
        if around(r) % 2 == 0:
            ring, types = ring + '-', types + '.'
            continue
        types += 'c' if around(r) == 1 else 'r'
        for _, k, p in sorted(cross):
            r ^= 1 << p
            if around(r) % 2 == 0:
                ring += str(no[k])
                break
    back = ''.join('-' if c == '-' else str(K + 1 - int(c)) for c in ring[::-1])
    return ' '.join(min((ring, types), (back, types[::-1])))


def levels(n, dirs):
    D = collections.defaultdict(collections.Counter)
    for f in [f for d in dirs for f in glob.glob(os.path.join(d, 's-*.txt'))]:
        for v, fam, na, H, C, x in P.read(f, n):
            if v <= 4:
                k = corners(H, C)
                D[v]['%d edges, %d convex, %d concave' % (3 * sum(k.values()) // 2, k['convex'], k['concave'])] += 1
    for v in sorted(D):
        print(v, 'missing:', '; '.join('%s: %d' % x for x in D[v].most_common(6)))


if __name__ == '__main__' and sys.argv[1] == 'laws':
    laws()
elif __name__ == '__main__' and sys.argv[1] == 'silent':
    c = collections.Counter()
    for f in (os.path.join(ROOT, 'experiments', 'E-261226-04-annealing-without-filters', 'results', 'solids-12.txt'), os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing', 'families', '12-faces-16-solids.txt')):
        for H, C in lines(f):
            H, C = oriented(H, C)
            holes = (sum(corners(H, C).values()) - 20) // 4
            c.update('%s, %d holes' % (x, holes) for x in (silent(*r) for r in turns(H, C)) if '-' in x)
    for k, v in c.most_common():
        print(k, v)
elif __name__ == '__main__' and sys.argv[1] == 'count':
    for K in (3, 5, 7):
        left = 0
        for s in range(1, K + 1, 2):
            p = 1
            for i in range(1, K + 1):
                p *= sum(1 + all(inside(2 * K + 1, s, i, j)) for j in range(1, K + 1) if j != i)      # only an outermost pair that leaves has a choice
            left += p
        print(2 * K + 1, 'faces:', (K + 1) // 2 * (2 * (K - 1)) ** K, 'codes,', left, 'obey law 2')
elif __name__ == '__main__':
    levels(int(sys.argv[2]), sys.argv[3:])
