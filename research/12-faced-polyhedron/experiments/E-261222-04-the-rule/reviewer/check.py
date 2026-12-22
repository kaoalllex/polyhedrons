#!/usr/bin/env python3
"""Independent exact checker: boundary of a union of cells of a plane arrangement.

Input JSON: planes [a,b,c,d] (a x + b y + c z + d = 0), cells (bit i set iff value of plane i > 0),
links (per face, cyclic list of neighbour faces, one per edge). Integer / Fraction arithmetic only.
"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def det3(a, b, c):
    return dot(a, cross(b, c))


def det4(r):
    s = 0
    for row in range(4):
        minor = [r[x][:3] for x in range(4) if x != row]
        s += (-1) ** (row + 3) * r[row][3] * det3(*minor)
    return s


def solve3(P, t):
    A = [P[x][:3] for x in t]
    rhs = [-P[x][3] for x in t]
    D = det3(*A)
    nums = []
    for c in range(3):
        M = [list(row) for row in A]
        for r in range(3):
            M[r][c] = rhs[r]
        nums.append(det3(*M))
    return D, nums


def cyc_eq(a, b):
    if len(a) != len(b):
        return False
    m = len(a)
    for r in (b, b[::-1]):
        for s in range(m):
            if all(a[x] == r[(x + s) % m] for x in range(m)):
                return True
    return False


def check(P, cells, links=None):
    n = len(P)
    N = [tuple(p[:3]) for p in P]
    defects = []
    info = {}

    def bad(msg):
        if len(defects) < 40:
            defects.append(msg)
        info['n_defects'] = info.get('n_defects', 0) + 1

    par = [pq for pq in combinations(range(n), 2) if cross(N[pq[0]], N[pq[1]]) == (0, 0, 0)]
    tri = [t for t in combinations(range(n), 3) if det3(*(N[x] for x in t)) == 0]
    quad = [q for q in combinations(range(n), 4) if det4([P[x] for x in q]) == 0]
    info['parallel_pairs'], info['zero_3x3_normal'], info['zero_4x4'] = len(par), len(tri), len(quad)
    if par or tri or quad:
        bad('degenerate arrangement: %s %s %s' % (par[:3], tri[:3], quad[:3]))
        return info, defects

    # triple points and their 8 octants
    V = {}
    vcrease = {}
    allcells = set()
    for t in combinations(range(n), 3):
        D, nums = solve3(P, t)
        sD = 1 if D > 0 else -1
        base = 0
        for l in range(n):
            if l in t:
                assert (P[l][0] * nums[0] + P[l][1] * nums[1] + P[l][2] * nums[2] + P[l][3] * D) == 0
                continue
            val = (P[l][0] * nums[0] + P[l][1] * nums[1] + P[l][2] * nums[2] + P[l][3] * D) * sD
            if val == 0:
                bad('four planes through a point %s+%d' % (t, l))
            if val > 0:
                base |= 1 << l
        V[t] = (D, nums)
        i, j, k = t
        m = {}
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    mask = base | (a << i) | (b << j) | (c << k)
                    allcells.add(mask)
                    m[a, b, c] = mask in cells
        # link: nodes are half-lines (line pair, side bit of the third plane); arcs are face sectors
        arcs = []
        for b in (0, 1):
            for c in (0, 1):
                if m[0, b, c] != m[1, b, c]:
                    arcs.append((i, ((i, j), c), ((i, k), b)))
        for a in (0, 1):
            for c in (0, 1):
                if m[a, 0, c] != m[a, 1, c]:
                    arcs.append((j, ((i, j), c), ((j, k), a)))
        for a in (0, 1):
            for b in (0, 1):
                if m[a, b, 0] != m[a, b, 1]:
                    arcs.append((k, ((i, k), b), ((j, k), a)))
        inc = defaultdict(list)
        for ar in arcs:
            inc[ar[1]].append(ar)
            inc[ar[2]].append(ar)
        creases = set()
        for node, lst in inc.items():
            if len(lst) == 4:
                bad('non-manifold half-line at vertex %s' % (t,))
            elif len(lst) == 2 and lst[0][0] != lst[1][0]:
                creases.add(node)
            elif len(lst) not in (2, 4):
                bad('odd link degree at %s' % (t,))
        # link components
        comp = {x: x for x in inc}

        def find(x):
            while comp[x] != x:
                comp[x] = comp[comp[x]]
                x = comp[x]
            return x
        for ar in arcs:
            comp[find(ar[1])] = find(ar[2])
        ncomp = len({find(x) for x in inc})
        if ncomp > 1:
            bad('pinched vertex (link has %d cycles) at %s' % (ncomp, t))
        nc = len(creases)
        if nc == 2:
            (l1, s1), (l2, s2) = sorted(creases)
            if l1 != l2:
                bad('bent two-crease point at %s' % (t,))
        elif nc not in (0, 3):
            bad('vertex %s has %d creases (not 3-valent)' % (t, nc))
        vcrease[t] = creases

    def true_vertex(t):
        return len(vcrease[t]) >= 3

    # lines: order crossings exactly, classify every segment from a sample point
    edges = []
    seg_types = Counter()
    for i, j in combinations(range(n), 2):
        u = cross(N[i], N[j])
        pts = []
        for k in range(n):
            if k in (i, j):
                continue
            t = tuple(sorted((i, j, k)))
            D, nums = V[t]
            X = tuple(Fr(x, D) for x in nums)
            pts.append((dot(u, X), k, X))
        pts.sort()
        for a in range(len(pts) - 1):
            if pts[a][0] == pts[a + 1][0]:
                bad('coincident crossings on line %s' % ((i, j),))
        L = len(pts)
        samples = [tuple(pts[0][2][c] - u[c] for c in range(3))]
        for a in range(L - 1):
            samples.append(tuple((pts[a][2][c] + pts[a + 1][2][c]) / 2 for c in range(3)))
        samples.append(tuple(pts[-1][2][c] + u[c] for c in range(3)))
        segcrease = []
        for si, X in enumerate(samples):
            s = 0
            for l in range(n):
                val = P[l][0] * X[0] + P[l][1] * X[1] + P[l][2] * X[2] + P[l][3]
                if l in (i, j):
                    assert val == 0
                    continue
                assert val != 0
                if val > 0:
                    s |= 1 << l
            q = {(a, b): (s | (a << i) | (b << j)) in cells for a in (0, 1) for b in (0, 1)}
            cnt = sum(q.values())
            if si in (0, L) and cnt:
                bad('unbounded: ray of line %s touches the solid' % ((i, j),))
            if cnt == 2 and q[0, 0] == q[1, 1]:
                bad('non-manifold (diagonal) segment on line %s' % ((i, j),))
            seg_types[cnt if cnt != 2 else ('2diag' if q[0, 0] == q[1, 1] else '2flat')] += 1
            segcrease.append(cnt in (1, 3))
        # cross-check segment classification against the vertex octants
        for a in range(L):
            k = pts[a][1]
            t = tuple(sorted((i, j, k)))
            c_after = 1 if dot(N[k], u) > 0 else 0
            if (((i, j), c_after) in vcrease[t]) != segcrease[a + 1] or \
               (((i, j), 1 - c_after) in vcrease[t]) != segcrease[a]:
                bad('internal inconsistency at %s on line %s' % (t, (i, j)))
        cur = None
        for idx in range(1, L):
            vl = tuple(sorted((i, j, pts[idx - 1][1])))
            vr = tuple(sorted((i, j, pts[idx][1])))
            if segcrease[idx]:
                if cur is None:
                    if not true_vertex(vl):
                        bad('edge starts at a non-vertex on %s' % ((i, j),))
                    cur = vl
                if true_vertex(vr):
                    edges.append((i, j, cur, vr))
                    cur = None
            elif cur is not None:
                bad('edge chain ends at a non-vertex on %s' % ((i, j),))
                cur = None
        if cur is not None:
            bad('edge chain runs into a ray on %s' % ((i, j),))
    info['segment_types'] = dict(seg_types)

    verts = sorted(t for t in vcrease if true_vertex(t))
    vdeg = Counter()
    for e in edges:
        vdeg[e[2]] += 1
        vdeg[e[3]] += 1
    if any(vdeg[v] != 3 for v in verts) or set(vdeg) - set(verts):
        bad('edge-graph degree is not 3 everywhere')
    info['V'], info['E'] = len(verts), len(edges)

    # faces
    face_cycles = {}
    nfaces = 0
    for p in range(n):
        adj = defaultdict(list)
        for e in edges:
            if p in (e[0], e[1]):
                other = e[1] if e[0] == p else e[0]
                adj[e[2]].append((e[3], other))
                adj[e[3]].append((e[2], other))
        if not adj:
            bad('plane %d carries no face' % p)
            continue
        if any(len(x) != 2 for x in adj.values()):
            bad('plane %d: boundary vertex of degree != 2' % p)
            continue
        seen = set()
        cycles = []
        for start in adj:
            if start in seen:
                continue
            vs, nb = [start], []
            seen.add(start)
            prev, cur = None, start
            while True:
                cand = [x for x in adj[cur] if x[0] != prev] if prev is not None else adj[cur][:1]
                nxt, other = cand[0]
                nb.append(other)
                if nxt == start:
                    break
                vs.append(nxt)
                seen.add(nxt)
                prev, cur = cur, nxt
            cycles.append((vs, nb))
        nfaces += len(cycles)
        if len(cycles) != 1:
            bad('plane %d carries %d boundary cycles (several faces or a hole)' % (p, len(cycles)))
        face_cycles[p] = cycles
    info['F'] = nfaces

    # orientability of the face cycles
    eface = defaultdict(list)
    for p, cycles in face_cycles.items():
        for ci, (vs, nb) in enumerate(cycles):
            for x in range(len(vs)):
                A, B = vs[x], vs[(x + 1) % len(vs)]
                key = (min(A, B), max(A, B))
                eface[key].append(((p, ci), 1 if (A, B) == key else -1))
    if any(len(x) != 2 for x in eface.values()) or len(eface) != len(edges):
        bad('edge not in exactly two face cycles')
    orient = {}
    orientable = True
    fadj = defaultdict(list)
    for key, lst in eface.items():
        if len(lst) == 2:
            (f1, d1), (f2, d2) = lst
            fadj[f1].append((f2, -d1 * d2))
            fadj[f2].append((f1, -d1 * d2))
    for f0 in fadj:
        if f0 in orient:
            continue
        orient[f0] = 1
        stack = [f0]
        while stack:
            f = stack.pop()
            for g, rel in fadj[f]:
                want = orient[f] * rel
                if g not in orient:
                    orient[g] = want
                    stack.append(g)
                elif orient[g] != want:
                    orientable = False
    info['orientable'] = orientable

    # connectivity of the 1-skeleton
    par_ = {v: v for v in verts}

    def fnd(x):
        while par_[x] != x:
            par_[x] = par_[par_[x]]
            x = par_[x]
        return x
    for e in edges:
        if e[2] in par_ and e[3] in par_:
            par_[fnd(e[2])] = fnd(e[3])
    ncomp = len({fnd(v) for v in verts})
    info['components'] = ncomp
    chi = info['V'] - info['E'] + info['F']
    info['chi'] = chi
    info['genus'] = Fr(2 - chi, 2) if ncomp == 1 and orientable else None

    # face adjacency
    pairc = Counter((e[0], e[1]) for e in edges)
    info['adjacent_pairs'] = len(pairc)
    info['pairs_total'] = n * (n - 1) // 2
    info['edges_per_pair_dist'] = dict(sorted(Counter(pairc.values()).items()))
    info['missing_pairs'] = [pq for pq in combinations(range(n), 2) if pq not in pairc][:10]

    # cells
    info['listed_cells'] = len(cells)
    info['listed_but_empty_cells'] = len(cells - allcells)
    info['nonempty_cells_in_arrangement'] = len(allcells)
    info['solid_cells_nonempty'] = len(cells & allcells)

    if links is not None:
        mism = []
        for p in range(n):
            cyc = face_cycles.get(p)
            if not cyc or len(cyc) != 1 or not cyc_eq(cyc[0][1], list(links.get(p, []))):
                mism.append(p)
        info['links_mismatch_faces'] = mism
    return info, defects


def load(path):
    d = json.load(open(path))
    P = [tuple(int(x) for x in p) for p in d['planes']]
    cells = set(int(c) for c in d['cells'])
    links = {int(k): [int(x) for x in v] for k, v in d['links'].items()} if 'links' in d else None
    return P, cells, links, d.get('genus')


def verdict(info, defects, claim):
    ok = not defects
    for key in ('V', 'E', 'F', 'genus'):
        if key in claim and info.get(key) != claim[key]:
            ok = False
    if info.get('adjacent_pairs') != info.get('pairs_total'):
        ok = False
    if info.get('links_mismatch_faces'):
        ok = False
    if info.get('components') != 1 or not info.get('orientable'):
        ok = False
    return 'PASS' if ok else 'FAIL'


if __name__ == '__main__':
    path = sys.argv[1]
    claim = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    P, cells, links, g = load(path)
    info, defects = check(P, cells, links)
    print(json.dumps({k: (str(v) if isinstance(v, Fr) else v) for k, v in info.items()}, default=str))
    for d in defects[:15]:
        print('DEFECT', d)
    print('VERDICT', verdict(info, defects, claim))
