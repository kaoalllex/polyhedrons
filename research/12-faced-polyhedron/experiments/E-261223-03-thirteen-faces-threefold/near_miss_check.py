"""Control of the engine for a rotation by 120 degrees: near-misses rebuilt in exact arithmetic from the planes (rounded to 1e-12) and the cells.
usage: near_miss_check.py nm_a9_C3_*.txt      prints how many near-misses have which defects, one count per orbit of the rotation about the z axis"""
import collections
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'reviews', '2026-12-22-joint-annealing')
sys.path[:0] = [SRC, os.path.join(HERE, '..', '..', 'code')]
from solid import boundary  # noqa: E402


def turned(h):
    c, s = -0.5, math.sqrt(3) / 2
    return (c * h[0] - s * h[1], s * h[0] + c * h[1], h[2], h[3])


def same(a, b):
    a, b = ([x / math.sqrt(sum(y * y for y in v[:3])) for x in v] for v in (a, b))
    return min(max(abs(x - s * y) for x, y in zip(a, b)) for s in (1, -1)) < 1e-9


def defects(line):
    w = line.split()
    n = int(w[0])
    H = [tuple(round(float(x) * 10**12) for x in p.split(',')) for p in w[1:n + 1]]
    cells = set(map(int, w[n + 2:]))
    turn = [[j for j in range(n) if same(turned(H[i]), H[j])] for i in range(n)]
    if any(len(t) != 1 for t in turn):
        return 'not symmetric'
    turn = [t[0] for t in turn]
    try:
        edges, faces = boundary(H, lambda p, s: sum(1 << i for i in range(n) if s[i] > 0) in cells)
    except ValueError as e:
        return 'not a surface: %s' % e.args[0][0]
    orbits = lambda bad, f: len({min(x, f(x), f(f(x))) for x in bad})
    loops = orbits([i for i in range(n) if len(faces[i]) > 1], lambda i: turn[i])
    missing = orbits([p for p in itertools.combinations(range(n), 2) if p not in edges], lambda p: tuple(sorted(turn[i] for i in p)))
    return 'plane orbits with more than one boundary loop %d, orbits of missing pairs %d, empty planes %d' % (loops, missing, sum(not f for f in faces.values()))


count = collections.Counter(defects(x) for f in sys.argv[1:] for x in open(f))
for k, c in count.most_common():
    print(c, k)
