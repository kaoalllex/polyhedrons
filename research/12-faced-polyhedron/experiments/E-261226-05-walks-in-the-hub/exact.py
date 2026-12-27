"""A hit of walk.cpp (a set of signs at the exact limit) to planes with whole numbers, then the two exact checks that share no code.
usage as a program: exact.py N "bases of the copies" FILE     checks every line of FILE and the same line without its first cells, which must be refused"""
import itertools
import json
import os
import subprocess
import sys
from fractions import Fraction
from math import lcm

import mpmath as mp
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing'), os.path.join(ROOT, 'code')]
import tocand  # noqa: E402   links of a solid from planes and cells
mp.mp.dps = 120


def det3(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])


def corner(a, b, c):
    """y with det(a, b, c, x) = y . x for every plane x"""
    return [(-1) ** (k + 1) * det3(*[[v[j] for j in range(4) if j != k] for v in (a, b, c)]) for k in range(4)]


def dot(x, y):
    return sum(p * q for p, q in zip(x, y))


def whole(v):
    d = lcm(*[Fraction(x).denominator for x in v])
    return [int(Fraction(x) * d) for x in v]


def parse(line, n, base):
    """the planes as polynomials: entries of order 1, e and t (1 >> e >> t >> e * e), as in walk.cpp"""
    head, points, copies, cells = line.split('|')
    side = int(head.split()[1])
    pts = [[Fraction(x) for x in p.split(',')] for p in points.split()]
    P, zero = [], [Fraction(0)] * 4
    for i, (y, z, o) in enumerate(pts):
        off = [o, Fraction(0), o, Fraction(0)]
        P.append([[Fraction(1), y, Fraction(-1), z], off if i in base else zero, zero if i in base else off])
    for b, w in zip(base, [[Fraction(x) for x in p.split(',')] for p in copies.split()]):
        P.append([P[b][0], [x + y for x, y in zip(P[b][1], w)], zero])
    out = [p for h in P for p in (h, [[-l[0], -l[1], l[2], l[3]] for l in h])]
    if n % 2:
        out.append([[Fraction(0)] * 3 + [Fraction(1)], zero, zero])
    assert len(out) == n
    turned = [side >> (i // 2) & 1 for i in range(n)]
    return [[[-x for x in l] for l in h] if t else h for h, t in zip(out, turned)], set(map(int, cells.split()))


def signs(H):
    s = []
    for t in itertools.combinations(range(len(H)), 3):
        y = corner(*[H[i] for i in t])
        s += [dot(y, H[q]) for q in range(t[2] + 1, len(H))]
    return None if 0 in s else tuple(x > 0 for x in s)


def planes(P):
    """whole numbers with the signs of the limit, for the largest e = 2^-k that has them"""
    at = lambda k: [whole([a + b / 2 ** k + c / 2 ** (3 * k // 2) for a, b, c in zip(*h)]) for h in P]
    goal = signs(at(300))
    assert goal and goal == signs(at(400))
    k = next(k for k in range(2, 300) if signs(at(k)) == goal)
    return at(k), k


def infinity(H, cells):
    """a plane with all corners of the solid on one side: a linear program in coordinates in which the cone of the corners is round; the answer is checked in whole numbers"""
    n, full, Y = len(H), (1 << len(H)) - 1, []
    for t in itertools.combinations(range(n), 3):
        y, base = corner(*[H[i] for i in t]), sum(1 << i for i in t)
        m = sum(1 << q for q in range(n) if q not in t and dot(y, H[q]) > 0)
        for s, c in ((1, m), (-1, full ^ m ^ base)):
            if any(c | sum((o >> j & 1) << t[j] for j in range(3)) in cells for o in range(8)):
                Y.append([s * x for x in y])
    T = mp.eye(4)
    for _ in range(12):
        Z = [mp.matrix([mp.mpf(x) for x in y]).T * T for y in Y]
        C = mp.zeros(4)
        for z in Z:
            r = mp.sqrt(sum(x * x for x in z))
            for i in range(4):
                for j in range(4):
                    C[i, j] += z[i] * z[j] / r ** 2
        T = T * mp.inverse(mp.cholesky(C / len(Y))).T
    Z = [mp.matrix([mp.mpf(x) for x in y]).T * T for y in Y]
    A = np.array([[float(x / mp.sqrt(sum(v * v for v in z))) for x in z] for z in Z])
    r = linprog([0, 0, 0, 0, -1], A_ub=np.hstack([-A, np.ones((len(A), 1))]), b_ub=np.zeros(len(A)), bounds=[(-1, 1)] * 4 + [(None, None)])
    h = T * mp.matrix([mp.mpf(float(x)) for x in r.x[:4]])
    top = max(abs(x) for x in h)
    for digits in (6, 12, 25, 50, 80):
        g = [int(mp.nint(x / top * mp.mpf(10) ** digits)) for x in h]
        if all(dot(y, g) > 0 for y in Y):
            return g
    return None


def checks(line, n, base, path, drop=0):
    P, cells = parse(line, n, base)
    H, k = planes(P)
    return {**verify(H, cells, path, drop), 'e': k}


def verify(H, cells, path, drop=0):
    """both exact checks for planes with whole numbers and the solid cells as sets of planes with the cell on their positive side"""
    g = infinity(H, cells)
    if g is None:
        return {'pass': False, 'error': 'no plane at infinity'}
    # points x with g . x = 0 go to infinity: new coordinates are three old ones and g . x
    j = max(range(4), key=lambda i: abs(g[i]))
    A = []
    for h in H:                                  # h . x with x_j = (w - sum of the others) / g_j
        row = [Fraction(h[i]) - Fraction(h[j] * g[i], g[j]) for i in range(4) if i != j] + [Fraction(h[j], g[j])]
        A.append(tuple(whole(row)))
    keep = set(sorted(cells)[drop:])
    r = tocand.solve(A, keep)
    if not r:
        return {'pass': False, 'error': 'no links'}
    links, v = r
    with open(path, 'w') as f:
        json.dump({'planes': A, 'links': {str(a): list(b) for a, b in links.items()}, 'cells': sorted(keep)}, f)
    a = subprocess.run([sys.executable, os.path.join(ROOT, 'verification', 'verify_candidate.py'), path, '--all-pairs'], capture_output=True, text=True)
    b = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), path], capture_output=True, text=True)
    V, E, F, chi = v['V_E_F_chi']
    return {'pass': ' 1 PASS, 0 fail' in a.stdout and b.stdout.startswith('OK '), 'V': V, 'E': E, 'faces': F, 'genus': 1 - chi // 2, 'file': os.path.basename(path)}


if __name__ == '__main__':
    n, base = int(sys.argv[1]), [int(x) for x in sys.argv[2].split()]
    for i, x in enumerate(open(sys.argv[3])):
        print(i, checks(x, n, base, sys.argv[3] + '.%d.json' % i), 'without a cell:', checks(x, n, base, sys.argv[3] + '.damaged.json', 1)['pass'], flush=True)
