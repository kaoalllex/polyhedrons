"""Input files of the growth formula for any set of planes, with or without a half-turn.
usage: prepare.py SEED.json P,Q,... NAME      writes NAME.fix, .cells, .base, .grp and prints: BUNDLES, number of planes
SEED.json: planes (integers), cells, and with a half-turn "turn" (image of every plane); the planes to triple must then be closed under the turn, and their sheets are named by the turn"""
import itertools
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'E-261223-04-odd-bundles'))
from odd import det, ordered  # noqa: E402


def meet(a, b, c):
    m = [a, b, c]
    v = []
    for i in range(4):
        r = [[x[j] for j in range(4) if j != i] for x in m]
        v.append((-1) ** i * (r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1]) - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0]) + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0])))
    return v


def prepare(d, grow, name):
    H = [tuple(int(x) for x in h) for h in d['planes']]
    n0, turn = len(H), d.get('turn')
    size = [3 if i in grow else 1 for i in range(n0)]
    lead = [sum(size[:i]) for i in range(n0)]
    bun = [o for o, k in enumerate(size) for _ in range(k)] + [n0]
    n = len(bun) - 1
    G = H + [(0, 0, 0, 1)]
    val = {b: det([G[i] for i in b]) for b in itertools.combinations(range(n0 + 1), 4)}
    rows = []
    for t in itertools.combinations(range(n + 1), 4):
        b = tuple(bun[i] for i in t)
        if len(set(b)) == 4 and val[b]:
            rows.append('%d %d %d %d %d\n' % (*t, 1 if val[b] > 0 else -1))
    zero = [b for b, v in val.items() if not v]
    done = set()
    for p in grow:
        if p in done:
            continue
        done |= {p, turn[p]} if turn else {p}
        free = [i for i in range(n0) if i not in grow]
        a, c = next((a, c) for a, c in itertools.combinations(free, 2) if (not turn or turn[a] != c) and det([H[p], H[a], H[c], G[n0]]))
        for i, j in itertools.combinations(range(3), 2):
            rows.append(ordered((lead[p] + i, lead[p] + j, lead[a], lead[c]), 1))
    open(name + '.fix', 'w').writelines(rows)
    solid, old = set(d['cells']), set()
    for t in itertools.combinations(range(n0), 3):
        v = meet(*[H[i] for i in t])
        if not v[3]:
            continue
        s = [sum(x * y for x, y in zip(H[i], v)) * (1 if v[3] > 0 else -1) for i in range(n0)]
        assert all(s[i] for i in range(n0) if i not in t), 'four planes through a point'
        q = sum(1 << i for i in range(n0) if s[i] > 0 and i not in t)
        old |= {q | sum(1 << t[k] for k in range(3) if o >> k & 1) for o in range(8)}
    assert solid <= old
    with open(name + '.cells', 'w') as f:
        f.writelines('%d %d\n' % (sum(1 << i for i in range(n) if q >> bun[i] & 1), q in solid) for q in sorted(old))
    with open(name + '.base', 'w') as f:
        f.write('%d\n' % n0 + ''.join(' '.join(repr(x / max(map(abs, h[:3]))) for x in h) + '\n' for h in H))
    if turn:
        with open(name + '.grp', 'w') as f:
            f.write(' '.join(map(str, range(n))) + '\n' + ' '.join(str(lead[turn[bun[i]]] + i - lead[bun[i]]) for i in range(n)) + '\n')
    elif os.path.exists(name + '.grp'):
        os.remove(name + '.grp')
    return ','.join(map(str, size)), n, len(zero)


if __name__ == '__main__':
    print(*prepare(json.load(open(sys.argv[1])), [int(x) for x in sys.argv[2].split(',')], sys.argv[3]))
