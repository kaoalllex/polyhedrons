"""The one formula for all face maps (onemap.py) with the code on the axis as part of it.  Odd n, half-turn, every pair meets on the axis; files for formula.cpp.
    formula.py N SIDE OUT [laws]      OUT.cnf, OUT.names (variable a b c d of an edge), OUT.code (variables of the ends and types); laws: both laws of axiscode.py as clauses
Planes 2k, 2k+1 are pair k+1 of the code (along the axis from the kept face on, SIDE pairs first, where the solid is), so no two names are left for one solid, not even its mirror image."""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '2026-12-27-day'))
import onemap  # noqa: E402


class Coded(onemap.One):
    def __init__(s, n, side, laws):
        super().__init__(n, True, keep=True)
        K, X, I, Q = n // 2, n - 1, n, s.Q
        D = lambda i, j: Q[2 * i, 2 * j, X, I]
        low = lambda i, j: s.product(Q[2 * i, 2 * i + 1, 2 * j, 2 * j + 1], Q[2 * i, 2 * i + 1, 2 * j, I], Q[2 * j, 2 * j + 1, 2 * i, I], D(i, j))      # pair i lies below pair j; up is the side of X where the solid is
        for i in range(K):
            j = (i + 1) % K
            below = s.product(Q[2 * i, 2 * i + 1, 2 * j, X], Q[2 * i, 2 * i + 1, 2 * j, I])
            up = s.product(Q[2 * i, 2 * i + 1, 2 * j, I], D(i, j))      # the outward normal points up; the axis goes in and out by turns
            s.c([-below if i < side else below])
            s.c([up if i % 2 == 0 else -up])
        for i, j in combinations(range(K), 2):
            if (i < side) == (j < side):
                s.c([low(i, j)])
        for i, j in [(0, k) for k in range(1, K)] + [(1, 2)]:      # names inside the pairs, mirror image
            s.c([D(i, j)])
        s.end, s.typ = {}, {}
        z = [i if i < side else i - 100 for i in range(K)]
        for k in range(K):
            s.typ[k] = s.var(('type', k))      # true: convex
            for j in range(K):
                if j == k:
                    continue
                v = s.end[k, j] = s.var(('end', k, j))
                edges = [(e, s.E[e]) for e in ((2 * k, 2 * k + 1, 2 * j, 2 * j + 1), (2 * k, 2 * k + 1, 2 * j + 1, 2 * j)) if e in s.E]
                s.c([-v] + [x for _, x in edges])
                for e, x in edges:
                    s.c([-x, v])
                    s.c([-x, -s.typ[k], Q[e]])
                    s.c([-x, s.typ[k], -Q[e]])
                if laws:
                    leaves = z[k] < z[j] if j % 2 == 0 else z[k] > z[j]
                    if not leaves:
                        s.c([-v, s.typ[k]])
                    elif z[k] not in (min(z), max(z)):
                        s.c([-v, -s.typ[k]])
            s.c([s.end[k, j] for j in range(K) if j != k])
            for a, b in combinations([s.end[k, j] for j in range(K) if j != k], 2):
                s.c([-a, -b])
        if laws:
            for (a, b, c, d), x in s.E.items():
                for t in ((a, c, b), (a, b, d)):
                    s.c([-x, -Q[t[0], t[1], t[2], I], -s.var(('fold', s.rep((b, a, c) if t[-1] == b else t)))])


if __name__ == '__main__':
    n, side, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    o = Coded(n, side, len(sys.argv) > 4)
    with open(out + '.cnf', 'w') as f:
        f.write('p cnf %d %d\n' % (len(o.ids), len(o.keep)) + ''.join(' '.join(map(str, c)) + ' 0\n' for c in o.keep))
    with open(out + '.names', 'w') as f:
        f.write(''.join('%d %d %d %d %d\n' % (z, *e) for e, z in o.E.items()))
    with open(out + '.code', 'w') as f:
        f.write(''.join('end %d %d %d\n' % (k + 1, j + 1, v) for (k, j), v in o.end.items()) + ''.join('type %d %d\n' % (k + 1, v) for k, v in o.typ.items()))
