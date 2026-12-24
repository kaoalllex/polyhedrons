"""Helpers for solids written as  "n plane plane ... | infinity | solid cells | planes with the solid on the negative side"  (the format of the balanced-planes programs)."""
import collections, itertools, os, subprocess


def read(f):
    for line in open(f):
        a = line.rstrip('\n').split('|'); w = a[0].split(); n = int(w[0])
        yield n, [tuple(map(float, x.split(','))) for x in w[1:1 + n]], set(map(int, a[2].split()))


def pt(p, q, r):
    d = lambda i, j, k: p[i] * (q[j] * r[k] - q[k] * r[j]) - p[j] * (q[i] * r[k] - q[k] * r[i]) + p[k] * (q[i] * r[j] - q[j] * r[i])
    return d(1, 2, 3), -d(0, 2, 3), d(0, 1, 3), -d(0, 1, 2)


def cells(P):
    """all cells of the arrangement (sets of planes with the cell on the positive side), both lifts"""
    n = len(P); full = (1 << n) - 1; S = set()
    for t in itertools.combinations(range(n), 3):
        y = pt(*(P[i] for i in t)); base = sum(1 << i for i in t)
        m = sum(1 << q for q in range(n) if q not in t and sum(a * b for a, b in zip(P[q], y)) > 0)
        for mm in (m, full ^ m ^ base): S |= {mm | sum((o >> k & 1) << t[k] for k in range(3)) for o in range(8)}
    return S


def inner(P, C, S):
    """planes with the solid on the negative side"""
    sg = 0
    for p in range(len(P)):
        side = {c >> p & 1 for c in C if c ^ 1 << p in S and c ^ 1 << p not in C}
        assert len(side) == 1, 'plane %d has no face or two sides' % p
        if side == {0}: sg |= 1 << p
    return sg


def base_solids(P, binary):
    """solids on the given planes: (cells, sides), by basesolN of the balanced-planes folder"""
    line = '%d %s\n' % (len(P), ' '.join(','.join('%.17g' % x for x in p) for p in P))
    r = subprocess.run([binary, '/dev/stdin'], input=line, capture_output=True, text=True, env=dict(os.environ, THR='1')).stdout
    return [(set(map(int, l.split('|')[2].split())), int(l.split('|')[3])) for l in r.splitlines()]
