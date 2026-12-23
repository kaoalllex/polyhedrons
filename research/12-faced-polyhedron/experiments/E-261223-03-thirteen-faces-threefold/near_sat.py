"""Formulas around near-misses.  usage: near_sat.py FILE LINE K OUT      writes OUT.fix (signs of all determinants of four planes except the K orbits closest to zero) and OUT.grp (the rotations as permutations of the planes)
FILE: near-misses of the annealing engine (n, planes, cells); the rotation (180 or 120 degrees about the z axis) is found from the planes; plane n is the plane at infinity."""
import itertools
import math
import sys
from fractions import Fraction as Q
import numpy as np


def det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(m): return sum((-1)**j * m[0][j] * det3(*[[r[k] for k in range(4) if k != j] for r in m[1:]]) for j in range(4))


def main(path, line, K, out):
    w = open(path).read().splitlines()[int(line)].split()
    n = int(w[0])
    H = [[Q(x) for x in p.split(',')] for p in w[1:n + 1]]
    F = np.array([[float(x) for x in h] for h in H])
    for t in (math.pi, 2 * math.pi / 3):
        R = np.array([[math.cos(t), -math.sin(t), 0, 0], [math.sin(t), math.cos(t), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
        G = F @ R.T
        turn = [[j for j in range(n) if np.abs(G[i] - F[j]).max() < 1e-9] for i in range(n)]
        if all(len(x) == 1 for x in turn):
            break
    else:
        sys.exit('no rotation found')
    turn = [x[0] for x in turn] + [n]
    group = [list(range(n + 1))]
    while (g := [turn[i] for i in group[-1]]) != group[0]:
        group.append(g)
    open(out + '.grp', 'w').write(''.join(' '.join(map(str, g[:n])) + '\n' for g in group))
    size = np.median([np.linalg.norm(np.linalg.solve(F[list(t), :3], -F[list(t), 3])) for t in itertools.combinations(range(n), 3) if abs(np.linalg.det(F[list(t), :3])) > 1e-6])
    U = np.vstack([F * [1, 1, 1, 1 / size], [0, 0, 0, 1]])
    U /= np.linalg.norm(U, axis=1)[:, None]
    H.append([Q(0), Q(0), Q(0), Q(1)])
    sign, near = {}, {}
    for t in itertools.combinations(range(n + 1), 4):
        d = det4([H[i] for i in t])
        first = min(tuple(sorted(g[i] for i in t)) for g in group)
        if abs(d) < Q(1, 10**9):
            continue
        sign[t] = 1 if d > 0 else -1
        cross = max(np.sqrt(max(np.linalg.det(U[list(s)] @ U[list(s)].T), 0)) for s in itertools.combinations(t, 3))
        near[first] = abs(np.linalg.det(U[list(t)])) / cross
    free = set(sorted(near, key=near.get)[:int(K)])
    with open(out + '.fix', 'w') as f:
        for t, s in sign.items():
            if min(tuple(sorted(g[i] for i in t)) for g in group) not in free:
                f.write('%d %d %d %d %d\n' % (*t, s))
    return n, len(group), len(near)


if __name__ == '__main__':
    print(*main(*sys.argv[1:]))
