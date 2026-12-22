"""Rewrite solutions so that the planes are listed by orbits of a smaller group.  usage: regroup.py GROUP IN... > OUT   (GROUP: C2 about z, C2x, C2y, C1)"""
import sys
import numpy as np
G = {'C1': [np.eye(3)], 'C2': [np.eye(3), np.diag([-1., -1, 1])], 'D2': [np.eye(3), np.diag([-1., -1, 1]), np.diag([1., -1, -1]), np.diag([-1., 1, -1])]}
def main(g, files):
    perm_axes = {'C2x': [1, 2, 0], 'C2y': [2, 0, 1]}
    base = g if g in G else 'C2'; ax = perm_axes.get(g, [0, 1, 2])
    for f in files:
        for l in open(f):
            w = l.split(); n = int(w[0]); H = np.array([[float(x) for x in p.split(',')] for p in w[1:n+1]]); cells = list(map(int, w[n+2:]))
            H = np.hstack([H[:, ax], H[:, 3:]]); left = list(range(n)); order = []; sing = []
            while left:
                i = left.pop(0); orb = [i]
                for M in G[base][1:]:
                    y = np.append(M @ H[i, :3], H[i, 3]); j = min(range(n), key=lambda k: abs(H[k]-y).sum()); assert abs(H[j]-y).sum() < 1e-6, (i, j, abs(H[j]-y).sum())
                    if j != i and j not in orb: orb.append(j); left.remove(j)
                if len(orb) == 1 and base != 'C1': sing += orb
                else: order += orb
            order += sing; pos = {p: k for k, p in enumerate(order)}
            print(n, *[','.join('%.17g' % x for x in H[p]) for p in order], 'cells', *[sum(1 << pos[b] for b in range(n) if c >> b & 1) for c in cells])
main(sys.argv[1], sys.argv[2:])
