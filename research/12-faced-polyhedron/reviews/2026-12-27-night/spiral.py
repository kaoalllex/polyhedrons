"""Spiral order: with a half-turn every swapped pair of planes meets the axis in one point and their common line has a direction across the axis.  How well do the two orders agree?
Disorder: total circular displacement between the order along the axis and the order of directions, least over turns and mirror images.  0: a perfect spiral."""
import collections
import itertools
import math
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')


def disorder(p):
    m = len(p)
    return min(sum(min((x - t * i - b) % m, (t * i + b - x) % m) for i, x in enumerate(p)) for b in range(m) for t in (1, -1))


def order(H):
    """H: one plane of every pair in coordinates in which the half-turn changes the first two signs"""
    height, turn = [math.atan2(h[3], h[2]) % math.pi for h in H], [math.atan2(h[1], h[0]) % math.pi for h in H]
    rank = {i: k for k, i in enumerate(sorted(range(len(H)), key=lambda i: turn[i]))}
    return [rank[i] for i in sorted(range(len(H)), key=lambda i: height[i])]


def planes(line):
    w = line.replace('|', ' ').replace('cells', ' ').split()
    return [[float(x) for x in p.split(',')] for p in w[1:int(w[0]) + 1]]


def core(P):          # planes in the coordinates of the core tetrahedron: the half-turn exchanges the coordinates 0, 1 with 2, 3
    return [(h[0] - h[2], h[1] - h[3], h[0] + h[2], h[1] + h[3]) for h in [P[0], P[1]] + P[4:len(P) - len(P) % 2:2]]


for m in (4, 5, 6, 7):
    T = collections.Counter(disorder(p) for p in itertools.permutations(range(m)))
    n, s, out = sum(T.values()), 0, []
    for k in sorted(T):
        s += T[k]
        out.append('%d: %.1f %%' % (k, 100 * s / n))
    print('random orders of %d pairs, share with at most this disorder:' % m, ', '.join(out))
read = lambda name: [planes(x) for x in open(os.path.join(ROOT, name)) if x[:1].isdigit()]
count = lambda L: dict(sorted(collections.Counter(disorder(order(H)) for H in L).items()))
print(' 8 faces, 4 types:  ', count([core(P) for P in read('reviews/2026-12-25-blocks/solids-8.txt')]))
print('11 faces, 30 solids:', count([core(P) for P in read('reviews/2026-12-24-words-for-fifteen/solids-11.txt')]))
print('12 faces, 64 solids from random planes:', count([P[::2] for P in read('experiments/E-261226-04-annealing-without-filters/results/solids-12.txt')]))
L = []
for x in open(os.path.join(ROOT, 'experiments/E-261227-01-twelve-faces-three-half-turns/results/types-with-a-solid.txt')):
    q = [float(v) for v in x.split('|')[0].split()]
    for a in range(3):      # half-turn about the axis a: it keeps the coordinates a and 3; each orbit of four planes gives two pairs
        i, j = [c for c in range(3) if c != a]
        L.append([(s * q[4 * o + i], q[4 * o + j], s * q[4 * o + a], q[4 * o + 3]) for o in range(3) for s in (1, -1)])
print('12 faces, P1 and P2, three axes of each of 759 types:', count(L))
