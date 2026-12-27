"""Two closed surfaces with six pairwise adjacent faces and an involution without which "a half-turn needs n = 0 or 3 (mod 4)" could be proved by topology alone (found by Codex, checked here)."""
import collections


def check(words, r):
    """words: face -> cyclic list of neighbours, all faces oriented alike; every corner is a different set of three faces"""
    corner, edges = collections.defaultdict(list), collections.Counter()
    for f, w in words.items():
        for k, b in enumerate(w):
            corner[frozenset((f, b, w[(k + 1) % len(w)]))].append((f, b, w[(k + 1) % len(w)]))
            # the piece u b v of face f must be the piece v f u of face b
            u, v = w[k - 1], w[(k + 1) % len(w)]
            g = words[b]
            assert sum(g[i - 1] == v and g[i] == f and g[(i + 1) % len(g)] == u for i in range(len(g))) == 1
            edges[tuple(sorted((f, b)))] += 1
    assert all(len(t) == 3 and len(c) == 3 for t, c in corner.items())
    for f, w in words.items():      # the involution keeps the cyclic orders
        image, target = [r[x] for x in w], words[r[f]]
        assert any(image == target[i:] + target[:i] for i in range(len(target)))
    e = {p: c // 2 for p, c in edges.items()}
    assert len(e) == len(words) * (len(words) - 1) // 2
    V, E, F = len(corner), sum(e.values()), len(words)
    swapped = sorted(e[tuple(sorted((f, r[f])))] for f in words if f < r[f])
    return {'V': V, 'E': E, 'F': F, 'genus': 1 - (V - E + F) // 2, 'edges of swapped pairs': swapped}


first = {k: list(w) for k, w in {'A': 'B013B12302', 'B': 'A320A21031', '0': '1AB2A3B', '1': '2AB3A0B', '2': '1BA0B3A', '3': '2BA1B0A'}.items()}
print('one even swapped pair:   ', check(first, dict(zip('AB0312', 'BA3021'))))

# second one: points on six half-lines; face i has the corners A_i B_i+1 A_i+3 B_i+3 A_i+2 B_i
corners = {i: [('A', i), ('B', (i + 1) % 6), ('A', (i + 3) % 6), ('B', (i + 3) % 6), ('A', (i + 2) % 6), ('B', i)] for i in range(6)}
on = collections.defaultdict(set)
for i, c in corners.items():
    for k in range(6):
        on[frozenset((c[k], c[(k + 1) % 6]))].add(i)
assert all(len(f) == 2 for f in on.values())
faces_at = collections.defaultdict(set)
for i, c in corners.items():
    for p in c:
        faces_at[p].add(i)
assert len(faces_at) == 12 and len({frozenset(f) for f in faces_at.values()}) == 12 and all(len(f) == 3 for f in faces_at.values())
e = collections.Counter(tuple(sorted(f)) for f in on.values())
assert len(e) == 15 and all(corners[(i + 3) % 6] == [(n, (j + 3) % 6) for n, j in corners[i]] for i in range(3))
print('three even swapped pairs:', {'V': 12, 'E': len(on), 'F': 6, 'genus': 1 - (12 - len(on) + 6) // 2, 'edges of swapped pairs': [e[i, i + 3] for i in range(3)]})

# Its embedding: three contours A_k B_k+1 A_k+3 B_k+4 run round the axis and meet every half-plane at it in one point each.  In coordinates (1 / rho, z / rho) these points move linearly between
# neighbouring angles.  They never lie on a line, so the triangles between them fill a torus without self-intersections; its surface, cut along the edges A_k B_k, is the six faces.  All edges are straight.
a, b, h = (1, 1, 5), (4, 2, 2), (0, 1, 2)
A, B = [(a[k], a[k] * h[k]) for k in range(3)], [(b[k], b[k] * h[k]) for k in range(3)]
at = lambda k, d: A[k] if (d - k) % 3 == 0 else B[(k + 1) % 3] if (d - k) % 3 == 1 else tuple(x + y for x, y in zip(B[(k + 1) % 3], A[k]))
cross = lambda p, q: p[0] * q[1] - p[1] * q[0]
for d in range(3):
    p, q = [at(k, d) for k in range(3)], [at(k, (d + 1) % 3) for k in range(3)]
    sub = lambda m, i: (m[i][0] - m[0][0], m[i][1] - m[0][1])
    area = [cross(sub(p, 1), sub(p, 2)), cross(sub(p, 1), sub(q, 2)) + cross(sub(q, 1), sub(p, 2)), cross(sub(q, 1), sub(q, 2))]      # of s * s, s * t, t * t
    assert max(area) <= 0 and area[0] < 0 and area[2] < 0
    print('  angles %d to %d degrees: twice the area is %s' % (60 * d, 60 * d + 60, area))
