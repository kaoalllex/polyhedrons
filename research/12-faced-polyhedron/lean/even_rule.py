"""The contours of all faces of the even rule with bundles (k, 2, 2, 2), n = k + 6, as explicit sequences of neighbours.
Corner number m of a face lies on the face itself and on entries m and m + 1 of its sequence (cyclic).
usage: python3 even_rule.py [KMAX]      compares the sequences with the exact solid for k = 2, 4, ..., KMAX (default 12)"""
import collections, os, sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'experiments', 'E-261222-04-the-rule'))


def contours(k):
    X = lambda *t: ['X%d' % j for j in t]
    up, down = lambda a, b: X(*range(a, b + 1)), lambda a, b: X(*range(a, b - 1, -1))
    flat = lambda t: [x for y in t for x in y]
    C = {'X1': 'P1 P2 X2 Y2 P2 Y1 Z2 Z1 X2'.split() + flat(X(j) + ['Z1'] + X(j + 1, 2) for j in range(3, k, 2)),
         'X%d' % k: ['P1', 'P2'] + X(k - 1) + 'Y2 Y1 Z2 P1 Z1'.split() + up(1, k - 1)}
    for i in range(2, k):
        a, b = X(i - 1), X(i + 1)
        if i % 2 == 0:
            C['X%d' % i] = (['P1'] + a + flat(X(j) + b + X(j - 1) + a for j in range(k, i + 2, -2)) + X(i + 2) + b + down(i - 1, 1)
                            + ['Z1'] + b + ['Z2', 'Y1'] + b + ['Y2'] + a + ['P2'] + b)
        else:
            C['X%d' % i] = (['P1'] + a + ['P2'] + b + ['Y2'] + a + ['Y1', 'Z2'] + a + ['Z1'] + up(1, i - 1) + b
                            + flat(X(j) + a + X(j + 1) + b for j in range(i + 2, k, 2)))
    C['Y1'] = 'P1 P2 X1 Z2'.split() + flat(X(j, j + 1) + ['Z2'] for j in range(2, k - 1, 2)) + X(k) + 'Y2 Z2 Z1 Y2'.split()
    C['Y2'] = 'P1 Y1 Z1 Z2 Y1'.split() + down(k, 1) + ['P2', 'Z1']
    C['Z1'] = ['P1'] + X(k, 1) + flat(X(j, j - 1, 1) for j in range(k - 1, 2, -2)) + 'Z2 Y1 Y2 Z2 P2 Y2'.split()
    C['Z2'] = 'P1 P2 Z1 Y2 Y1 Z1 X1 Y1'.split() + flat(X(j, j + 1) + ['Y1'] for j in range(2, k - 1, 2)) + X(k)
    C['P1'] = ['P2'] + up(1, k) + ['P2', 'Z2'] + X(k) + 'Z1 Y2 Y1'.split()
    C['P2'] = ['P1'] + up(1, k) + 'P1 Z2 Z1 Y2 X1 Y1'.split()
    return C


def exact(k):
    """the same sequences from the exact vertices: on every line the corners bound edges two by two"""
    from proof_check import vertices
    from rule import planes
    H, B = planes((k, 2, 2, 2)); name = {q: 'XYZP'[X] + str(i) for X in range(4) for i, q in enumerate(B[X], 1)}
    det = lambda a, b, c: a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
    V, P = {tuple(sorted(t)) for t in vertices((k, 2, 2, 2), B)}, {}
    for t in V:
        h = [H[i] for i in t]; D = det(*h)
        P[t] = [F(det(*[tuple(-x[3] if m == c else x[m] for m in range(3)) for x in h]), D) for c in range(3)]
    out = {}
    for q in range(len(H)):
        E = collections.defaultdict(list)
        for r in set(range(len(H))) - {q}:
            a, b = H[q], H[r]; u = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
            on = sorted((t for t in V if q in t and r in t), key=lambda t: sum(x * y for x, y in zip(P[t], u)))
            for x, y in zip(on[::2], on[1::2]): E[x].append((r, y)); E[y].append((r, x))
        start = cur = next(iter(E)); seq, last = [], None
        while not seq or cur != start:
            last, cur = next((r, y) for r, y in E[cur] if r != last); seq.append(name[last])
        assert len(seq) == len(E)
        out[name[q]] = seq
    return out


def same(a, b):
    return len(a) == len(b) and any(a == c[j:] + c[:j] for c in (b, b[::-1]) for j in range(len(b)))


if __name__ == '__main__':
    for k in range(2, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 13, 2):
        a, b = contours(k), exact(k); bad = [f for f in b if not same(a[f], b[f])]
        print('k %d, n %d: %s' % (k, k + 6, 'all %d contours agree' % len(b) if a.keys() == b.keys() and not bad else 'DIFFERENT: %s' % bad))
