"""Five and six pairwise adjacent faces: every closed surface in five or six planes (argument: notes_five_six.md).

A cell of an arrangement in general position is a tuple of signs, one per plane. Facets, segments and points of the arrangement are
found from the cells alone: the cells are convex, so k planes meet where all 2^k ways to change these k signs give cells.
Integers only. Usage: python3 planes56.py     (about 10 s)"""
import os
import random
import sys
from collections import Counter
from itertools import combinations, product

CLASSES = {5: 1, 6: 11}  # simple arrangements of n + 1 planes in projective 3-space (known numbers, see the note)
CUBE = list(product((1, -1), repeat=3))


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1) ** k * rows[0][k] * det([r[:k] + r[k + 1:] for r in rows[1:]]) for k in range(len(rows)) if rows[0][k])


def cells_of(planes):
    """Cells of the arrangement of a x + b y + c z + d w = 0 in projective space, each with both signs."""
    n, cells = len(planes), set()
    for triple in combinations(range(n), 3):
        value = [0 if i in triple else det([planes[t] for t in triple] + [planes[i]]) for i in range(n)]
        if value.count(0) != 3:
            return None  # not in general position
        for signs in CUBE:
            cell = [dict(zip(triple, signs)).get(i) or (1 if v > 0 else -1) for i, v in enumerate(value)]
            cells |= {tuple(cell), tuple(-s for s in cell)}
    return cells


def class_of(cells):
    """The same for arrangements that differ by names of planes and signs. Different values mean different classes."""
    near = {c: [d for i in range(len(c)) if (d := c[:i] + (-c[i],) + c[i + 1:]) in cells] for c in cells}
    colour = {c: len(near[c]) for c in cells}
    for _ in range(3):
        colour = {c: hash((colour[c], *sorted(colour[d] for d in near[c]))) for c in cells}
    return tuple(sorted(colour.values()))


def send_to_infinity(cells, k):
    """All cells, and the bounded ones, when plane k is the plane at infinity."""
    side = {s: {c[:k] + c[k + 1:] for c in cells if c[k] == s} for s in (1, -1)}
    return side[1], side[1] - side[-1]


def around(cells, *planes):
    """The 2, 4 or 8 cells around every facet, segment or point in which these planes meet."""
    for c in cells:
        if all(c[i] > 0 for i in planes):
            group = [tuple(dict(zip(planes, signs)).get(i, s) for i, s in enumerate(c)) for signs in product((1, -1), repeat=len(planes))]
            if cells.issuperset(group):
                yield group


def connected(corners):
    seen, todo = set(), corners[:1]
    while todo:
        x = todo.pop()
        seen.add(x)
        todo += [y for y in corners if y not in seen and sum(a != b for a, b in zip(x, y)) == 1]
    return len(seen) == len(corners)


# Which of the eight cells around a point may be inside: the surface is then one disc there, or does not pass through the point.
DISC = {inside: connected([c for c, x in zip(CUBE, inside) if x]) and connected([c for c, x in zip(CUBE, inside) if not x])
        for inside in product((False, True), repeat=8)}


def surfaces(cells, bounded):
    """Every non-empty union of bounded cells whose boundary is a surface without self-contact."""
    order = sorted(bounded)
    number, checks = {c: k for k, c in enumerate(order)}, {}
    for triple in combinations(range(len(order[0])), 3):
        for group in around(cells, *triple):
            checks.setdefault(max(number.get(c, -1) for c in group), []).append(group)

    def extend(k, inside):
        if k == len(order):
            if inside:
                yield inside
            return
        for chosen in (inside, inside | {order[k]}):
            if all(DISC[tuple(c in chosen for c in group)] for group in checks.get(k, ())):
                yield from extend(k + 1, chosen)
    return extend(0, frozenset())


def describe(inside, segments):
    """(faces, pairs of faces with a common edge, pairs of planes with a common edge) of the boundary."""
    parent, edges = {}, []

    def root(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            x = parent[x]
        return x
    for (i, j), (pp, pm, mp, mm) in segments:
        a, b, c, d = (x in inside for x in (pp, pm, mp, mm))
        in_i = [root((i, x[:i] + (0,) + x[i + 1:])) for x, on in ((pp, a != c), (pm, b != d)) if on]
        in_j = [root((j, x[:j] + (0,) + x[j + 1:])) for x, on in ((pp, a != b), (mp, c != d)) if on]
        if len(in_i) == len(in_j) == 1:
            edges.append((in_i[0], in_j[0]))
        for flat in (in_i, in_j):
            if len(flat) == 2:  # the surface runs on straight: one face on both sides of the segment
                parent[flat[0]] = flat[1]
    return len({root(x) for x in parent}), len({frozenset((root(x), root(y))) for x, y in edges}), len({(x[0], y[0]) for x, y in edges})


def search(cells, k):
    """All surfaces of the arrangement with plane k at infinity: how many have which description."""
    cells, bounded = send_to_infinity(cells, k)
    segments = [(pair, group) for pair in combinations(range(len(min(cells))), 2) for group in around(cells, *pair)]
    return Counter(describe(inside, segments) for inside in surfaces(cells, bounded))


def report(name, n, found):
    pairs = n * (n - 1) // 2
    full = [faces for faces, _, planes in found if planes == pairs]
    print('%s: %d surfaces; pairs of planes with a common edge: at most %d of %d%s; surfaces with exactly %d faces: at most %d of %d pairs of faces adjacent' % (
        name, sum(found.values()), max(p for _, _, p in found), pairs, ', then at least %d faces' % min(full) if full else '',
        n, max(p for faces, p, _ in found if faces == n), pairs))
    return max(p for faces, p, _ in found if faces == n) == pairs


def main():
    rng = random.Random(11)
    draw = lambda n: [[rng.randint(-40, 40) for _ in range(4)] for _ in range(n)]
    infinity = [0, 0, 0, 1]
    assert report('control, 4 planes', 4, search(cells_of([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [1, 1, 1, -1], infinity]), 4))
    for n in (5, 6):
        classes = {}
        while len(classes) < CLASSES[n]:
            cells = cells_of(draw(n + 1))
            if cells:
                classes.setdefault(class_of(cells), cells)
        found = sum((search(cells, k) for cells in classes.values() for k in range(n + 1)), Counter())
        assert not report('%d planes, %d classes, %d arrangements' % (n, len(classes), len(classes) * (n + 1)), n, found)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'code'))
    from omsat_validate import szilassi
    moved = [[int(x) * 10 ** 6 + rng.randint(-2000, 2000) for x in p] for p in szilassi()[0]]
    assert report('control, 7 planes of the Szilassi polyhedron, slightly moved', 7, search(cells_of(moved + [infinity]), 7))
    print('OK: no closed surface with 5 or 6 faces has every two faces adjacent')


if __name__ == '__main__':
    main()
