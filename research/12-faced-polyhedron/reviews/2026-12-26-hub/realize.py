"""Real planes with the half-turn for given signs: steps of linear programming that raise the least signed determinant, from the planes of a neighbouring type.
usage: python3 realize.py FRAMES SECONDS      frame.py; control: known types from each other; then the eight types that are only signs (closure.cpp)"""
import itertools
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.optimize import linprog

NM = 'EeCcAaBbDdF'
Q = np.array(list(itertools.combinations(range(11), 4)))
im = lambda i: 10 if i == 10 else i ^ 1
T = np.array([-1, -1, 1, 1.])


def planes(x):
    K = np.zeros((11, 4))
    K[0:10:2] = x.reshape(5, 4)
    K[1:10:2] = K[0:10:2] * T
    K[10] = [0, 0, 0, 1]
    return K / np.linalg.norm(K, axis=1)[:, None]


def value(x):
    return np.linalg.det(planes(x)[Q])


def turned(s, words):
    s = s.copy()
    for w in words:
        q = [NM.index(c) for c in w]
        for z in {tuple(sorted(q)), tuple(sorted(map(im, q)))}:
            s[np.nonzero((Q == z).all(1))[0][0]] *= -1
    return s


def realize(job):
    name, x0, s, sec, seed = job
    R, t0, best = np.random.default_rng(seed), time.time(), (99, -1)
    while time.time() - t0 < sec:
        x = x0 * np.exp(R.normal(size=20) * R.choice([0, .03, .3, 1])) + R.normal(size=20) * R.choice([0, .01, .1])
        r = .1
        # logarithmic scale of every determinant, so that small ones count as much as large ones
        for it in range(60):
            x = (x.reshape(5, 4) / np.linalg.norm(x.reshape(5, 4), axis=1)[:, None]).ravel()
            v = value(x) * s
            J = np.array([(value(x + 1e-6 * e) * s - v) / 1e-6 for e in np.eye(20)]).T
            w = np.abs(v) + 1e-4
            z = linprog(np.r_[np.zeros(20), -1], A_ub=np.hstack([-J / w[:, None], np.ones((len(v), 1))]), b_ub=v / w, bounds=[(-r, r)] * 20 + [(None, .9)])
            if z.status:
                break
            y = x + z.x[:20]
            n0, n1 = (v <= 0).sum(), (value(y) * s <= 0).sum()
            if n1 < n0 or (n1 == n0 and (value(y) * s / w).min() > (v / w).min()):
                x, r = y, min(r * 1.5, .3)
            else:
                r /= 3
            bad = int((value(x) * s <= 0).sum())
            if bad < best[0]:
                best = (bad, x)
            if not bad:
                return name, 0, x.tolist(), time.time() - t0
            if r < 1e-5:
                break
    return name, best[0], None, time.time() - t0


if __name__ == '__main__':
    sec = float(sys.argv[2])
    K = [np.array([[float(z) for z in p.split(',')] for p in l.split()[1:]]) for l in open(sys.argv[1])]
    X = [k[0:10:2].ravel() for k in K]
    S = [np.sign(value(x)) for x in X]
    jobs = [('control %d to %d' % (i, j), X[i - 1], S[j - 1], sec, 1) for i, j in ((1, 5), (3, 4), (9, 1), (12, 11), (2, 6), (1, 7), (8, 2))]
    jobs += [('type %d with EBDd turned over' % i, X[i - 1], turned(S[i - 1], ['EBDd']), sec, 1) for i in (4, 5, 6, 7, 8, 12)]
    jobs += [('type %d with EBDd, EaBD turned over' % i, X[i - 1], turned(S[i - 1], ['EBDd', 'EaBD']), sec, 1) for i in (6, 8)]
    with Pool(2) as p:
        for n, bad, x, t in p.imap(realize, jobs):
            print('%s: %s, %.1f s' % (n, 'PLANES ' + ' '.join('%.12g' % z for z in x) if x else '%d wrong signs left' % bad, t), flush=True)
