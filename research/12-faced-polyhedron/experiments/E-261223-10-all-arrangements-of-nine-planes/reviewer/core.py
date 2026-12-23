"""Core of a solid: four planes such that no solid cell lies on the outer side of two of them (cells = sets of planes with the cell on the inner side).  usage: core.py N FILE    FILE: lines "arrangement I sides S cells ..." with the cells as printed by solids9.cpp"""
import itertools, sys, collections
n = int(sys.argv[1]); C = collections.Counter(); k = 0
for l in open(sys.argv[2]):
    if not l.startswith('arrangement'): continue
    w = l.split(); s = int(w[3]); S = [int(x) ^ s for x in w[5:]]; full = (1 << n) - 1; k += 1
    best = []
    for flip in (0, full):                                # the printed sides are given up to the opposite choice
        T = [c ^ flip for c in S]
        cores = [K for K in itertools.combinations(range(n), 4) if all(sum(not c >> p & 1 for p in K) <= 1 for c in T)]
        best.append(len(cores))
    C[tuple(best)] += 1
print(n, 'faces:', k, 'solids; number of cores (as printed, opposite): number of solids', dict(C))
