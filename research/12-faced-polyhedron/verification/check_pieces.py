"""Exact check of a closed surface in which one plane may carry several faces.

Input: JSON with "planes" (n rows of whole numbers a, b, c, d for ax + by + cz + d = 0) and "polygons" (pairs [plane, neighbouring planes in
order]).  Checked in rational arithmetic: every edge belongs to two polygons in different planes, exactly three planes meet at every corner, the
surface is connected, every polygon is simple, polygons of one plane are apart, and no edge meets a polygon outside of its own planes.

Usage: python3 check_pieces.py FILE"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction


def turn(p, q, r):
    v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (v > 0) - (v < 0)


def on_segment(p, q, r):
    return turn(p, q, r) == 0 and all(min(p[i], q[i]) <= r[i] <= max(p[i], q[i]) for i in (0, 1))


def meet(a, b, c, d):
    """The closed segments ab and cd have a common point."""
    if turn(a, b, c) * turn(a, b, d) < 0 and turn(c, d, a) * turn(c, d, b) < 0:
        return True
    return on_segment(a, b, c) or on_segment(a, b, d) or on_segment(c, d, a) or on_segment(c, d, b)


def inside(p, ring):
    odd = False
    for a, b in zip(ring[-1:] + ring[:-1], ring):
        assert not on_segment(a, b, p), 'a point on an edge'
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]:
            odd = not odd
    return odd


def check(path):
    with open(path, encoding='utf-8') as f:
        d = json.load(f)
    planes, polygons = d['planes'], d['polygons']
    assert all(isinstance(x, int) for h in planes for x in h)

    def corner(t):
        a, b, c = (planes[i] for i in t)
        cross = lambda u, v: [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        x, y, z = cross(b, c), cross(c, a), cross(a, b)
        det = sum(p * q for p, q in zip(a, x))
        return tuple(-Fraction(a[3] * x[i] + b[3] * y[i] + c[3] * z[i], det) for i in range(3))

    def side(x, p):
        return sum(a * b for a, b in zip(planes[x], p)) + planes[x][3]

    outlines = [(x, [tuple(sorted((x, r[i], r[(i + 1) % len(r)]))) for i in range(len(r))]) for x, r in polygons]
    corners = {t: corner(t) for t in {t for _, o in outlines for t in o}}
    assert all((side(x, p) == 0) == (x in t) for t, p in corners.items() for x in range(len(planes))), 'a corner on a fourth plane'
    uses, near = defaultdict(list), defaultdict(set)
    for j, (x, o) in enumerate(outlines):
        assert len(set(o)) == len(o)
        for a, b in zip(o[-1:] + o[:-1], o):
            uses[frozenset((a, b))].append(j)
    assert all(len(v) == 2 and outlines[v[0]][0] != outlines[v[1]][0] for v in uses.values()), 'not closed'
    assert set(Counter(t for _, o in outlines for t in o).values()) == {3}, 'not three faces at every corner'
    for a, b in uses.values():
        near[a].add(b)
        near[b].add(a)
    seen, todo = {0}, [0]
    while todo:
        for j in near[todo.pop()] - seen:
            seen.add(j)
            todo.append(j)
    assert len(seen) == len(outlines), 'not connected'
    crossings = 0
    for j, (x, o) in enumerate(outlines):
        drop = max(range(3), key=lambda i: abs(planes[x][i]))
        flat = [i for i in range(3) if i != drop]
        ring = [tuple(corners[t][i] for i in flat) for t in o]
        k = len(ring)
        crossings += sum(meet(ring[a - 1], ring[a], ring[b - 1], ring[b]) for a in range(k) for b in range(a + 2, k) if (a, b) != (0, k - 1))
        for y, other in outlines[:j] + outlines[j + 1:]:
            if y == x:
                far = [tuple(corners[t][i] for i in flat) for t in other]
                crossings += inside(far[0], ring) or any(meet(ring[a - 1], ring[a], far[b - 1], far[b]) for a in range(k) for b in range(len(far)))
                continue
            for p, q in zip(other[-1:] + other[:-1], other):
                s, t = side(x, corners[p]), side(x, corners[q])
                if x in p or x in q or (s > 0) == (t > 0):
                    continue
                part = s / (s - t)
                crossings += inside(tuple(corners[p][i] + part * (corners[q][i] - corners[p][i]) for i in flat), ring)
    V, E, F = len(corners), len(uses), len(outlines)
    pieces = Counter(x for x, _ in outlines)
    return {'EMBEDDED': crossings == 0, 'planes': len(planes), 'V_E_F': (V, E, F), 'genus': (2 - V + E - F) // 2,
            'adjacent_pairs': len({frozenset((outlines[a][0], outlines[b][0])) for a, b in uses.values()}),
            'pairs': len(planes) * (len(planes) - 1) // 2, 'planes_with_several_faces': sorted(x for x, c in pieces.items() if c > 1)}


if __name__ == '__main__':
    print(json.dumps(check(sys.argv[1])))
