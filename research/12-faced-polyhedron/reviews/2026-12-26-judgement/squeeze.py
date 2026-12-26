"""Are the four solids with 8 faces and the solid of the even rule with 12 exact limits at a hub?  The planes H (corners.cpp) are moved until they pass a point p at 1e-6 of their old distance, their images follow.
Counted are the determinants that change their sign; p and the direction of the move are found by random steps.  0 for all of them: the type is a limit.
usage: python3 squeeze.py [SECONDS]      needs numpy"""
import itertools
import os
import sys
import time

import numpy as np

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '2026-12-25-blocks')
TURN = [2, 3, 0, 1]      # the half-turn on the coordinates


def squeeze(planes, H, seconds, seed=1):
    P = np.array(planes)
    P /= np.linalg.norm(P, axis=1)[:, None]
    n, R, end = len(P), np.random.default_rng(seed), time.time() + seconds
    image = [2, 3, 0, 1] + [i ^ 1 for i in range(4, n)]
    Q = np.array(list(itertools.combinations(range(n), 4)))
    signs = np.sign(np.linalg.det(P[Q]))
    corners = np.array([np.linalg.svd(P[list(t)])[2][3] for t in itertools.combinations(H, 3)])
    corners *= np.sign(corners @ P[image[H[0]]])[:, None]

    def wrong(p, q):
        A = P.copy()
        for i in H:
            A[i] = P[i] - (1 - 1e-6) * (P[i] @ p) / (q @ p) * q
            A[image[i]] = A[i][TURN]
        return int((np.sign(np.linalg.det((A / np.linalg.norm(A, axis=1)[:, None])[Q])) != signs).sum())
    best = len(Q)
    while best and time.time() < end:
        p, q = R.exponential(size=len(corners)) ** 2 @ corners, R.normal(size=4)
        e = wrong(p, q)
        for _ in range(400):
            z = .5 * 10 ** (-3 * R.random())
            p2, q2 = p + z * np.linalg.norm(p) * R.normal(size=4), q + z * R.normal(size=4)
            e2 = wrong(p2, q2)
            if e2 <= e:
                p, q, e = p2, q2, e2
            if not e:
                break
        best = min(best, e)
    return best, len(Q)


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    for file, sets in (('solids-8.txt', ([2, 3, 4, 6], [2, 3, 4, 6], [0, 3, 4, 6], [0, 3, 4, 6])), ('solid-12-rule.txt', ([2, 3, 4, 6, 9, 10],))):
        lines = list(dict.fromkeys(line.split('|')[0] for line in open(os.path.join(B, file))))
        for k, (line, H) in enumerate(zip(lines, sets, strict=True)):
            print('%s, solid %d: %d of %d signs change' % (file, k + 1, *squeeze([[float(x) for x in w.split(',')] for w in line.split()[1:]], H, seconds)))
