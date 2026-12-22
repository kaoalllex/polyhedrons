"""One solid with pairwise adjacent faces for bundles of any even sizes k0, k1, k2, k3 >= 2: explicit planes, explicit cells, no search.

Planes. L0..L3 are the barycentric coordinates of a tetrahedron; X^1, X^2, X^3 is XOR. Sheet i of the bundle X (i = 1 is the farthest):
    h(X, i) = LX + eps delta^(i-1) ((f_i + g_i) L(X^1) - (1 - f_i) L(X^2) + f_i L(X^3))   for i < kX,      h(X, kX) = LX,
    g_1 = -1/10,  g_i = 3/2 - 1/i for i > 1,  f_i = 9/10 - g_i/5 + g_i^2/100.
Cells. x(X) = the first sheet of the bundle X that has the cell on its outer side (h < 0). State of the bundle:
    O: x = 1,   W: x even,   C: x odd and > 1,   I: there is none.
A cell is solid when no bundle is in the state C, each of the pairs {0, 3} and {1, 2} has a W or is I, I, and not all four are I.

usage: rule.py K0,K1,K2,K3 OUT.json [1/EPS 1/DELTA]     planes and cells (default 100 100)
       rule.py battery MAXN [PART PARTS]                all sizes from 2, 4, 6 with at most MAXN faces: exact check, V = n(n-2)/2, genus (n-2)(n-4)/8"""
import itertools
import json
import math
import os
import subprocess
import sys
import tempfile
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, '..', '..', 'witnesses', 'verify_s1_cells.py')
CORNER = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]       # 4 LX = 1 + CORNER[X] . p


def line(i):
    g = F(-1, 10) if i == 1 else F(3, 2) - F(1, i)
    return F(9, 10) - g / 5 + g * g / 100, g


def planes(K, inv_eps=100, inv_delta=100):
    """integer planes (a, b, c, d), a x + b y + c z + d > 0 on the inner side, and the plane numbers of every bundle"""
    H, B = [], []
    for X in range(4):
        B.append([])
        for i in range(1, K[X] + 1):
            c = [F(0)] * 4
            c[X] = F(1)
            if i < K[X]:
                f, g = line(i)
                s = F(1, inv_eps * inv_delta ** (i - 1))
                c[X ^ 1], c[X ^ 2], c[X ^ 3] = s * (f + g), -s * (1 - f), s * f
            h = [sum(c[Y] * CORNER[Y][z] for Y in range(4)) for z in range(3)] + [sum(c)]
            m = math.lcm(*[x.denominator for x in h])
            h = [int(x * m) for x in h]
            q = math.gcd(*h)
            B[X].append(len(H))
            H.append(tuple(x // q for x in h))
    return H, B


def state(mask, bundle):
    x = next((i for i, q in enumerate(bundle, 1) if not mask >> q & 1), 0)
    return 'I' if x == 0 else 'O' if x == 1 else 'C' if x % 2 else 'W'


def solid(mask, B):
    s = [state(mask, b) for b in B]
    return 'C' not in s and s != ['I'] * 4 and all('W' in (s[X], s[Y]) or s[X] == s[Y] == 'I' for X, Y in ((0, 3), (1, 2)))


def cells(H):
    """sign masks of all cells of the arrangement (bit q: plane q is positive), exact"""
    n, out = len(H), set()
    for i, j in itertools.combinations(range(n), 2):
        a, b = H[i], H[j]
        u = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        w = [a[z] * b[3] - b[z] * a[3] for z in range(3)]
        for k in range(j + 1, n):
            c = H[k]
            D = u[0] * c[0] + u[1] * c[1] + u[2] * c[2]
            p = (c[2] * w[1] - c[1] * w[2] - c[3] * u[0], c[0] * w[2] - c[2] * w[0] - c[3] * u[1], c[1] * w[0] - c[0] * w[1] - c[3] * u[2])
            assert D, 'three planes parallel to a line'
            if D < 0:
                D, p = -D, (-p[0], -p[1], -p[2])
            m = 0
            for q, h in enumerate(H):
                v = h[0] * p[0] + h[1] * p[1] + h[2] * p[2] + h[3] * D
                assert (v == 0) == (q in (i, j, k)), 'four planes through a point'
                if v > 0:
                    m |= 1 << q
            for o in range(8):
                out.add(m | (o & 1) << i | (o >> 1 & 1) << j | (o >> 2) << k)
    return out


def build(K, *scale):
    H, B = planes(K, *scale)
    return {'planes': H, 'cells': sorted(m for m in cells(H) if solid(m, B))}


def battery(top, part=0, parts=1):
    todo = sorted((sum(K), K) for K in itertools.product((2, 4, 6), repeat=4) if sum(K) <= top)[part::parts]
    bad = 0
    for n, K in todo:
        with tempfile.NamedTemporaryFile('w', suffix='.json') as f:
            json.dump(build(K), f)
            f.flush()
            r = subprocess.run([sys.executable, CHECK, f.name], capture_output=True, text=True).stdout
        want = 'V E F (%d, %d, %d) chi %d ' % (n * (n - 2) // 2, 3 * n * (n - 2) // 4, n, 2 - (n - 2) * (n - 4) // 4)
        if not (r.startswith('OK ') and want in r):
            bad += 1
            print('FAIL', K, r[:300])
    print('sizes', len(todo), 'faces', todo[0][0], 'to', todo[-1][0], 'failed', bad)
    return bad


if __name__ == '__main__':
    if sys.argv[1] == 'battery':
        sys.exit(battery(*map(int, sys.argv[2:])) > 0)
    d = build([int(x) for x in sys.argv[1].split(',')], *map(int, sys.argv[3:5]))
    json.dump(d, open(sys.argv[2], 'w'))
    print('faces', len(d['planes']), 'solid cells', len(d['cells']), 'digits', max(len(str(abs(x))) for h in d['planes'] for x in h))
