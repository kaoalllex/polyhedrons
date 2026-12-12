"""Cross-check archived orientation counts directly from integer planes.
Only a necessary-condition inventory. No encoder, solver or search for a surface.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from archive import ROOT, RESULTS, read


def det(u, v, w):
    return sum(u[i] * (v[j] * w[k] - v[k] * w[j]) for i, j, k in
               [(0, 1, 2), (1, 2, 0), (2, 0, 1)])


def point(rows):
    x, y, z, d = zip(*rows)
    b = [-t for t in d]
    h = det(x, y, z)
    assert h
    return tuple(Fraction(t, h) for t in (det(b, y, z), det(x, b, z), det(x, y, b)))


def sign_mask(values, zeros):
    assert {i for i, x in enumerate(values) if not x} == set(zeros)
    return sum(1 << i for i, x in enumerate(values) if x > 0)


def geometry(rows):
    n = len(rows)
    def signed(p, zeros):
        x, y, z = p
        return sign_mask([a*x+b*y+c*z+d for a, b, c, d in rows], zeros)

    vertices, finite, infinity, lines = {}, set(), set(), {}
    for triple in combinations(range(n), 3):
        p = vertices[triple] = point([rows[i] for i in triple])
        word = signed(p, triple)
        for subset in range(8):
            finite.add(word | sum(1 << i for k, i in enumerate(triple) if subset >> k & 1))
    for i, j in combinations(range(n), 2):
        dirs = [det(rows[i], rows[j], r) for r in rows]
        for s in (-1, 1):
            word = sign_mask([s*t for t in dirs], (i, j))
            for a, b in product((0, 1), repeat=2):
                infinity.add(word | a << i | b << j)
        pts = sorted(p for t, p in vertices.items() if i in t and j in t)
        lines[i, j] = [signed([(x+y)/2 for x, y in zip(p, r)], (i, j)) for p, r in zip(pts, pts[1:])]
    assert infinity <= finite and len(finite) == 299 and len(infinity) == 134
    return finite - infinity, infinity, lines


def inventory(rows):
    bounded, unbounded, lines = geometry(rows)
    # Bits of a large integer index q. A chamber c has an inward path to
    # exterior u iff q agrees with u on every bit in c XOR u.
    n = len(rows)
    masks = range(1 << n)
    all_q = (1 << len(masks)) - 1
    pos = [sum(1 << q for q in masks if q >> i & 1) for i in range(n)]
    def matching(pattern, support):
        acc = all_q
        while support:
            bit = support & -support
            b = pos[bit.bit_length()-1]
            acc &= b if pattern & bit else ~b
            support ^= bit
        return acc

    allowed = {}
    for c in bounded:
        ok = all_q
        for u in unbounded:
            ok &= ~matching(u, c ^ u)
        allowed[c] = ok
    live = all_q
    for (i, j), segments in lines.items():
        covered = 0
        for x, y in product((0, 1), repeat=2):
            pair = x << i | y << j
            require = matching(pair, 1 << i | 1 << j)
            for s in segments:
                covered |= require & allowed.get(s | pair, 0)
        live &= covered
    def pool(q):
        return sum((eligible >> q) & 1 for eligible in allowed.values())
    assert all(pool(q) == 0 for q in unbounded)
    assert all(pool(q) > 0 for q in bounded)
    return {q: pool(q) for q in masks if live >> q & 1}


def check(name):
    rows = read(ROOT / f'witnesses/external_s1_g11/{name}.json')['planes']
    weights = inventory(rows)
    def apply(s, t, q):
        return sum(1 << rows.index([x*s, y*t, z*s*t, d])
                   for i, (x, y, z, d) in enumerate(rows) if q >> i & 1)
    group = list(product((1, -1), repeat=2))
    fixed = [sum(apply(s, t, q) == q for q in weights) for s, t in group]
    orbits = {tuple(sorted({apply(s, t, q) for s, t in group})) for q in weights}
    assert set().union(*orbits) == set(weights)
    assert sum(map(len, orbits)) == len(weights) and sum(fixed) == 4 * len(orbits)
    assert all(len({weights[q] for q in o}) == 1 for o in orbits)
    assert {o[0] for o in orbits if len(o) == 1} == {0, 15, 240, 255}
    data = read(RESULTS / f'prepare/select_{name}/selection.json')
    rank = sorted([weights[o[0]], o[0], list(o)] for o in orbits if len(o) == 4)
    assert rank == data['ranking']
    seen = {v['mask'] for v in data['chosen'].values()} | {0, 15, 240, 255}
    left = [o for o in orbits if o[0] not in seen]
    assert len(left) == len(orbits)-6
    print(name, 'survivors', len(weights), 'fixed counts', fixed, 'orbits', len(orbits),
          'sizes', sorted(Counter(map(len, orbits)).items()), 'size-four ranking matches')
    print(name, 'remaining orbits', len(left), 'masks in them', sum(map(len, left)))
    for size in (2, 4):
        pool = sorted(weights[o[0]] for o in left if len(o) == size)
        print(name, 'size', size, 'count', len(pool), 'min/max eligible', min(pool), max(pool),
              'above paired median', sum(x > data['chosen']['median']['eligible'] for x in pool))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    for parent in ('P1', 'P2'):
        check(parent)
