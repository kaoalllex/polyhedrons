"""Outer shape and core of complete solids given as planes and cells.

shape.py [FILE]      a line of FILE: "n", n planes "a,b,c,d", "cells", then the solid cells; bit i of a cell is the side of plane i.
Default: the 64 solids with 12 faces of E-261226-04.  Needs numpy and scipy.

core: four planes and one side of each such that no cell of the solid is outside two of them (I-261223-16).  Read from the cells alone, so exact.
hull: corners of the convex hull, and the share of its volume in the largest tetrahedron on them (floating point)."""
import os
import sys
from collections import Counter
from itertools import combinations, product

import numpy as np
from scipy.spatial import ConvexHull

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, '../../experiments/E-261226-04-annealing-without-filters/results/solids-12.txt')


def cores(n, cells):
    found = []
    for q in combinations(range(n), 4):
        seen = {tuple(c >> i & 1 for i in q) for c in cells}
        found += [q for inner in product((0, 1), repeat=4) if all(sum(a != b for a, b in zip(inner, s)) <= 1 for s in seen)]
    return found


def corners(planes, cells):
    """The corners of the arrangement that touch the solid; the sign of the sides is the one that explains all cells."""
    P, n = np.array(planes), len(planes)
    for sign in (1, -1):
        points, seen = [], set()
        for t in combinations(range(n), 3):
            A = P[list(t)]
            if abs(np.linalg.det(A[:, :3])) < 1e-12:
                continue
            p = np.linalg.solve(A[:, :3], -A[:, 3])
            v = (P[:, :3] @ p + P[:, 3]) * sign
            far = sum(1 << i for i in range(n) if i not in t and v[i] > 0)
            here = {far | sum(1 << i for i, b in zip(t, q) if b) for q in product((0, 1), repeat=3)} & cells
            if here:
                points.append(p)
                seen |= here
        if seen == cells:
            return np.array(points)
    raise ValueError('cells and planes do not fit')


def main():
    table = Counter()
    for k, line in enumerate(open(sys.argv[1] if len(sys.argv) > 1 else FILE), 1):
        w = line.split()
        n, at = int(w[0]), w.index('cells')
        planes, cells = [[float(x) for x in h.split(',')] for h in w[1:1 + n]], {int(x) for x in w[at + 1:]}
        V = corners(planes, cells)
        hull = ConvexHull(V)
        Q = V[hull.vertices]
        share = max(abs(np.linalg.det(np.array([Q[b] - Q[a], Q[c] - Q[a], Q[d] - Q[a]]))) for a, b, c, d in combinations(range(len(Q)), 4)) / 6 / hull.volume
        number = len(cores(n, cells))
        shape = 'tetrahedron' if share > .9999 else 'other'
        table[number, shape] += 1
        if number == 0 or shape == 'other':
            print('line %d: %d faces, %d cores, hull corners %d, tetrahedron/hull %.2f' % (k, n, number, len(Q), share))
    print('solids by (cores, outer shape):', dict(table))


if __name__ == '__main__':
    main()
