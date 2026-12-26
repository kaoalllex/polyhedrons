"""Is a solid, up to a few cells, the union (or the outside the union) of two regions on complementary sets of planes?
union.py FILE.json ...     prints the best splits: how many cells do not fit, or = the solid is a union, and = its outside is one, xor; the planes of the first half"""
import collections
import itertools
import json
import sys

import numpy as np


def all_cells(P):
    C, n = set(), len(P)
    for t in itertools.combinations(range(n), 3):
        M = P[list(t), :3]
        if abs(np.linalg.det(M)) < 1e-9:
            continue
        v = P[:, :3] @ np.linalg.solve(M, -P[list(t), 3]) + P[:, 3]
        m = sum(1 << i for i in range(n) if i not in t and v[i] > 0)
        C |= {m | sum((o >> k & 1) << t[k] for k in range(3)) for o in range(8)}
    return sorted(C)


def misfits(C, S, A, n):
    """cells of the wanted region that are in no full column over the planes A or over the other planes; the same for its complement; and for xor"""
    a, b = (np.array(C) & m for m in (sum(1 << i for i in A), sum(1 << i for i in range(n) if i not in A)))
    s, out = np.array([c in S for c in C]), {}
    for kind, q in (('or', s), ('and', ~s)):
        A1, B1 = (set(x[~q]) for x in (a, b))
        out[kind] = sum(1 for x, y, z in zip(a, b, q) if z and x in A1 and y in B1)
    near, colour = collections.defaultdict(list), {}
    for x, y, z in zip(a, b, s):
        near[0, x].append(((1, y), z))
        near[1, y].append(((0, x), z))
    for start in near:
        if start not in colour:
            colour[start], todo = 0, [start]
            while todo:
                u = todo.pop()
                for v, z in near[u]:
                    if v not in colour:
                        colour[v] = colour[u] ^ int(z)
                        todo.append(v)
    out['xor'] = sum(1 for x, y, z in zip(a, b, s) if colour[0, x] ^ colour[1, y] != int(z))
    return out


if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = json.load(open(f))
        P = np.array(d['planes'], float)
        P /= np.linalg.norm(P[:, :3], axis=1)[:, None]
        n, S, C = len(P), set(d['cells']), all_cells(P)
        best = sorted((x, kind, A) for k in range(3, n // 2 + 1) for A in itertools.combinations(range(n), k) if 2 * k < n or 0 in A for kind, x in misfits(C, S, A, n).items())
        print(f.split('/')[-1], len(C), 'cells, best splits:', *best[:4])
