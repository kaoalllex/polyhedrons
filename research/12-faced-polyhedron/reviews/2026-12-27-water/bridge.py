"""Join the pieces of a torn face: all closed solids on given planes, without any symmetry, that differ from a known solid in at most NEAR cells.

A solid is a set of bounded cells of the arrangement (exact arithmetic).  Clauses: at every corner of the arrangement nothing, a flat face, an edge
or a corner of three faces; at most MISS pairs of planes without a common edge.  Every plane outside TORN carries one simple polygon; this is
enforced by cuts, added while a model breaks it.

bridge.py FILE --near 12 --miss 0 --torn 4,5 --seconds 60 --out found.json      planes are counted from 0; without --near all solids are searched
FILE: "planes" and, for --near, "polygons" as in verification/check_pieces.py; --out has the same form.  Needs python-sat."""
import argparse
import json
import os
import signal
import time
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

ap = argparse.ArgumentParser()
ap.add_argument('file')
ap.add_argument('--near', type=int)
ap.add_argument('--miss', type=int, default=0)
ap.add_argument('--torn', default='')
ap.add_argument('--seconds', type=int, default=60)
ap.add_argument('--out')
arg = ap.parse_args()
TORN = {int(x) for x in arg.torn.split(',') if x}
with open(arg.file, encoding='utf-8') as fh:
    data = json.load(fh)
P = data['planes']
N = len(P)
label = '%s near %s miss <= %d torn %s' % (os.path.basename(arg.file), arg.near, arg.miss, sorted(TORN))
child = os.fork()                                    # the solver does not listen to Python, so the time limit kills a child
if child:
    if os.WIFSIGNALED(os.waitpid(child, 0)[1]):
        print(label + ': UNKNOWN, stopped after %d s' % arg.seconds)
    raise SystemExit
signal.alarm(arg.seconds)
start = time.time()


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def sign(x):
    return (x > 0) - (x < 0)


# the arrangement: corners, cells (signs of all planes), faces (plane, signs with 0 at the plane)
corners, cells, faces, octants, ends = {}, {}, {}, [], defaultdict(set)
for t in combinations(range(N), 3):
    a, b, c = (P[i] for i in t)
    x, y, z = cross(b, c), cross(c, a), cross(a, b)
    det = sum(p * q for p, q in zip(a, x))
    if det == 0:
        continue
    p = corners[t] = [-Fraction(a[3] * x[i] + b[3] * y[i] + c[3] * z[i], det) for i in range(3)]
    s = [0 if h in t else sign(sum(P[h][i] * p[i] for i in range(3)) + P[h][3]) for h in range(N)]
    assert s.count(0) == 3, 'four planes in a point'
    around = {}
    for q in product((1, -1), repeat=3):
        full = s[:]
        for h, e in zip(t, q):
            full[h] = e
        around[q] = cells.setdefault(tuple(full), len(cells))
        for h in t:
            f = faces.setdefault((h, tuple(0 if i == h else e for i, e in enumerate(full))), len(faces))
            ends[f].add(t)
    octants.append(around)
rays = set()
for a, b in combinations(P, 2):
    u = cross(a, b)
    s = tuple(sign(sum(h[i] * u[i] for i in range(3))) for h in P)
    rays |= {s, tuple(-x for x in s)}


def endless(z, h=None):
    return any((h is None or s[h] == 0) and all(x == 0 or x == y for x, y in zip(s, z)) for s in rays)


outer = {c for z, c in cells.items() if endless(z)}
open_faces = {f for (h, z), f in faces.items() if endless(z, h)}
on_plane, sides, near = defaultdict(list), {}, defaultdict(dict)     # near: face -> line -> face behind it
for (h, z), f in faces.items():
    on_plane[h].append(f)
    sides[f] = [cells[tuple(e if i == h else x for i, x in enumerate(z))] for e in (1, -1)]
    for j in range(N):
        g = faces.get((h, tuple(-x if i == j else x for i, x in enumerate(z)))) if j != h else None
        if g is not None:
            near[f][j] = g


def known_solid():
    """The cells of the solid whose outlines are in FILE."""
    rings = defaultdict(list)
    for h, r in data['polygons']:
        flat = [i for i in range(3) if i != max(range(3), key=lambda i: abs(P[h][i]))]
        rings[h].append((flat, [[corners[tuple(sorted((h, r[i - 1], r[i])))][k] for k in flat] for i in range(len(r))]))
    skin = set()
    for h, fs in on_plane.items():
        for f in fs:
            for flat, ring in rings[h] if f not in open_faces else ():
                p = [sum(corners[t][k] for t in ends[f]) / len(ends[f]) for k in flat]
                hits = sum((a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]
                           for a, b in zip(ring[-1:] + ring[:-1], ring))
                if hits % 2:
                    skin.add(f)
    beside = defaultdict(list)
    for f, (a, b) in sides.items():
        beside[a].append((b, f in skin))
        beside[b].append((a, f in skin))
    first = min(outer)
    state, todo = {first: False}, [first]
    while todo:
        c = todo.pop()
        for d, wall in beside[c]:
            if d not in state:
                state[d] = state[c] ^ wall
                todo.append(d)
            assert state[d] == state[c] ^ wall, 'the outlines do not close'
    return {c for c, v in state.items() if v}


S, top = Solver('cadical153'), 0


def new():
    global top
    top += 1
    return top


def differ(a, b):
    v = new()
    for clause in ([-v, a, b], [-v, -a, -b], [v, -a, b], [v, a, -b]):
        S.add_clause(clause)
    return v


def at_most(lits, k):
    global top
    if k == 0:
        for x in lits:
            S.add_clause([-x])
    elif k < len(lits):
        e = CardEnc.atmost(lits, k, top_id=top, encoding=EncType.seqcounter)
        for clause in e.clauses:
            S.add_clause(clause)
        top = max(top, e.nv)


X = [new() for _ in cells]
for c in outer:
    S.add_clause([-X[c]])
F = {f: differ(X[a], X[b]) for f, (a, b) in sides.items()}
OCT = list(product((1, -1), repeat=3))


def allowed(part):
    k, touching = len(part), sum(sum(x != y for x, y in zip(a, b)) == 1 for a, b in combinations(part, 2))
    return (k, touching) in {(0, 0), (1, 0), (2, 1), (3, 2), (4, 4)}


for m in range(256):
    part, rest = [q for i, q in enumerate(OCT) if m >> i & 1], [q for i, q in enumerate(OCT) if not m >> i & 1]
    if not allowed(min(part, rest, key=len)):
        for around in octants:
            S.add_clause([-X[around[q]] for q in part] + [X[around[q]] for q in rest])
edges = defaultdict(list)
for (h, z), f in faces.items():
    for j, g in near[f].items():
        if h < j and z[j] == 1:
            edges[h, j].append(differ(F[f], F[g]))
lost = {}
for pair in combinations(range(N), 2):
    lost[pair] = new()
    S.add_clause([lost[pair]] + edges[pair])
at_most(list(lost.values()), arg.miss)
for h in set(range(N)) - TORN:
    S.add_clause([F[f] for f in on_plane[h]])
if arg.near is not None:
    now = known_solid()
    change = [-X[c] if c in now else X[c] for c in cells.values() if c not in outer]
    at_most(change, arg.near)


def pieces(part):
    left, out = set(part), []
    while left:
        todo = [left.pop()]
        piece = set(todo)
        while todo:
            for g in near[todo.pop()].values():
                if g in left:
                    left.remove(g)
                    piece.add(g)
                    todo.append(g)
        out.append(piece)
    return sorted(out, key=len)


cuts = 0
while True:
    if not S.solve():
        print(label + ': UNSAT-SOLVER, %d cuts, %.1f s' % (cuts, time.time() - start))
        break
    true = {v for v in S.get_model() if v > 0}
    before = cuts
    for h in set(range(N)) - TORN:
        face = {f for f in on_plane[h] if F[f] in true}
        for piece in pieces(face)[:-1]:
            rim = {g for f in piece for g in near[f].values()} - piece
            for a, b in product(sorted(piece)[:3], sorted(face - piece)[:6]):
                S.add_clause([-F[a], -F[b]] + [F[g] for g in rim])
                cuts += 1
        for hole in pieces(set(on_plane[h]) - face):
            if not hole & open_faces:
                rim = {g for f in hole for g in near[f].values()} - hole
                for a in sorted(hole)[:3]:
                    S.add_clause([F[a]] + [-F[g] for g in rim])
                    cuts += 1
    if cuts == before:
        gone = [p for p in lost if not any(e in true for e in edges[p])]
        torn = [h for h in range(N) if len(pieces(f for f in on_plane[h] if F[f] in true)) > 1]
        moved = '' if arg.near is None else ', cells changed %d' % sum((abs(v) in true) == (v > 0) for v in change)
        print(label + ': SAT, %d cuts, %.1f s; missing pairs %s, planes in pieces %s%s' % (cuts, time.time() - start, gone, torn, moved))
        if arg.out:
            polygons = []
            for h in range(N):
                face, border = {f for f in on_plane[h] if F[f] in true}, defaultdict(list)
                for f in face:
                    for j, g in near[f].items():
                        if g not in face:
                            a, b = (t for t in ends[f] & ends[g] if j in t)
                            border[a].append((j, b))
                            border[b].append((j, a))
                while border:
                    first = t = next(iter(border))
                    j, u = border[t][0]
                    ring = []
                    while True:
                        ring.append(j)
                        two = border.pop(u)
                        t, (j, u) = u, two[1] if two[0] == (j, t) else two[0]
                        if t == first:
                            break
                    polygons.append([h, [x for i, x in enumerate(ring) if x != ring[i - 1]]])
            with open(arg.out, 'w', encoding='utf-8') as fh:
                json.dump({'planes': P, 'polygons': polygons}, fh)
                fh.write('\n')
        break
