"""Real planes for a sign table of signwalk.cpp, with its half-turn.

usage: python3 signs-to-planes.py STATE.json OUT.txt [SEED]
STATE.json: "signs", a character + - 0 for every four of the planes 0 .. n (n is the plane at infinity); "inside", for every three planes the
octants at their common point that belong to the solid; "start", n + 1 planes with a table that is not far away, in coordinates in which the
half-turn is (x, y, z, w) -> (-x, -y, z, w).  Every determinant is linear in one plane, so one plane after the other (and its image) moves by a
linear programme: fewest violations first, then the largest margin.
OUT.txt: "n m", n planes, then m polygons "plane length neighbours", in coordinates in which plane n is at infinity; input of calm.cpp."""
import json
import random
import sys
from fractions import Fraction
from itertools import combinations

import numpy as np
from scipy.optimize import linprog


def polygons(n, chi, inside):
    """The outlines on every plane, read off the corners; a plane may carry several."""
    X = dict(zip(combinations(range(n + 1), 4), chi))

    def C(*a):
        s = (-1) ** sum(a[i] > a[j] for i in range(4) for j in range(i + 1, 4))
        return s * X[tuple(sorted(a))]
    M = dict(zip(combinations(range(n), 3), inside))
    real = {k for k, m in M.items() if m not in (0, 255) and all(any((m >> b & 1) != (m >> (b ^ 1 << i) & 1) for b in range(8)) for i in range(3))}
    on = {}
    for k in real:
        for p in combinations(k, 2):
            on.setdefault(p, []).append(next(x for x in k if x not in p))

    def partner(x, y, z):
        """The other end of the edge on planes x, y that starts at plane z."""
        k = tuple(sorted((x, y, z)))
        bx, by, bz = (1 << k.index(v) for v in (x, y, z))
        for side in (0, 1):
            o = bz * side
            a, b, c, d = (M[k] >> q & 1 for q in (o, o | bx, o | by, o | bx | by))
            if a and not d and b == c:
                up = (side == 1) == (C(x, y, z, n) > 0)
        best = None
        for w in on[tuple(sorted((x, y)))]:
            if w == z or (-C(x, y, z, n) * C(x, y, w, n) * C(x, y, z, w) > 0) != up:
                continue
            if best is None or (-C(x, y, w, n) * C(x, y, best, n) * C(x, y, w, best) > 0) == up:
                best = w
        return best
    out = []
    for x in range(n):
        seen = set()
        for k in sorted(real):
            if x not in k:
                continue
            p, q = [v for v in k if v != x]
            ring = []
            while frozenset((p, q)) not in seen:
                seen.add(frozenset((p, q)))
                ring.append(q)
                p, q = q, partner(x, q, p)
            if ring:
                out.append((x, ring))
    return out


def main():
    d = json.load(open(sys.argv[1]))
    n, rnd = len(d['start']) - 1, random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
    goal = np.array([{'+': 1, '-': -1, '0': 0}[c] for c in d['signs']])
    H = np.array([[float(Fraction(x) / max(abs(Fraction(y)) for y in h)) for x in h] for h in d['start']])
    J, Q = np.diag([-1., -1., 1., 1.]), np.array(list(combinations(range(n + 1), 4)))
    with_i = [np.nonzero((Q == i).any(1))[0] for i in range(n + 1)]
    others = [np.array([[x for x in Q[q] if x != i] for q in with_i[i]]) for i in range(n + 1)]
    place = [np.array([list(Q[q]).index(i) for q in with_i[i]]) for i in range(n + 1)]
    for _ in range(60):      # a projective change that spreads the rows
        H /= np.linalg.norm(H, axis=1)[:, None]
        W = np.linalg.inv(np.linalg.cholesky(H.T @ H / len(H))).T
        W[:, 0] *= np.sign(np.linalg.det(W))
        H, J = H @ W, np.linalg.inv(W) @ J @ W
    H /= np.linalg.norm(H, axis=1)[:, None]
    wrong = lambda: int((np.linalg.det(H[Q]) * goal < 0).sum())
    print('signs that differ at the start:', wrong())
    for step in range(200):
        order = [i for i in range(n + 1) if i >= n // 2 * 2 or i % 2 == 0]
        rnd.shuffle(order)
        for i in order:
            A = H[others[i]]
            A = np.stack([(-1) ** j * np.linalg.det(np.delete(A, j, 2)) for j in range(4)], 1) * ((-1.) ** place[i] * goal[with_i[i]])[:, None]
            A = A[goal[with_i[i]] != 0]
            A /= np.linalg.norm(A, axis=1)[:, None]
            m, bad = len(A), (A @ H[i] <= 0).sum()
            if bad:
                r = linprog(np.r_[np.zeros(4), np.ones(m)], A_ub=np.hstack([-A, -np.eye(m)]), b_ub=-10 ** rnd.uniform(-6, -3) * np.ones(m),
                            bounds=[(-1, 1)] * 4 + [(0, None)] * m, method='highs')
            else:
                r = linprog([0, 0, 0, 0, -1], A_ub=np.hstack([-A, np.ones((m, 1))]), b_ub=np.zeros(m), bounds=[(-1, 1)] * 4 + [(0, 1)], method='highs')
            if r.status or np.linalg.norm(r.x[:4]) < 1e-9:
                continue
            h = r.x[:4] / np.linalg.norm(r.x[:4])
            if bad and (A @ h <= 0).sum() > bad:
                continue
            h = h if bad else h + H[i]
            g = h @ J
            if i < n // 2 * 2:
                H[i], H[i + 1] = h / np.linalg.norm(h), g / np.linalg.norm(g) * np.sign(g @ H[i + 1])
            else:
                h = h + g * np.sign(g @ h)
                H[i] = h / np.linalg.norm(h)
        if step > 3 and not wrong():
            break
    print('signs that differ at the end:', wrong(), 'after', step + 1, 'rounds')
    if wrong():
        sys.exit(1)
    w, U = np.linalg.eig(J.T)      # back to coordinates with the usual half-turn and plane n at infinity
    w, U = w.real, U.real
    minus, plus = [U[:, i] for i in range(4) if w[i] < 0], [U[:, i] for i in range(4) if w[i] > 0]
    third = min(plus, key=lambda v: abs(v @ H[n]) / np.linalg.norm(v))
    P = H[:n] @ np.linalg.inv(np.array(minus + [third, H[n]]))
    P /= np.linalg.norm(P[:, :3], axis=1)[:, None]
    for k in range(0, n // 2 * 2, 2):
        g = P[k] * [-1, -1, 1, 1]
        P[k + 1] = g * np.sign(g @ P[k + 1])
    if n % 2:
        P[n - 1, :2] = 0
    F = polygons(n, goal.tolist(), d['inside'])
    with open(sys.argv[2], 'w') as f:
        f.write('%d %d\n' % (n, len(F)))
        f.writelines(' '.join('%.17g' % x for x in h) + '\n' for h in P)
        f.writelines('%d %d %s\n' % (x, len(r), ' '.join(map(str, r))) for x, r in F)
    print(len(F), 'polygons in', n, 'planes')


if __name__ == '__main__':
    main()
