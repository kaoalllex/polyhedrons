#!/usr/bin/env python3
"""Positive and negative controls for check16.py (run: python3 -I controls16.py CANDIDATE SZILASSI)."""
import copy
import json
import random
import sys
from fractions import Fraction as Fr

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import check16 as C   # noqa: E402


def cats(rep):
    out = []
    for c, _ in rep['fails']:
        if c not in out:
            out.append(c)
    return out


def run(name, planes, links, want_ok, expect=None, stop_early=True):
    rep = C.check(planes, links, expect=expect, margins=False, n_samples=40, stop_early=stop_early)
    got_ok = rep['ok']
    status = 'as expected' if got_ok == want_ok else '*** CONTROL FAILED ***'
    first = rep['fails'][0][1][:110] if rep['fails'] else ''
    print(f"{name:34s} want {'ACCEPT' if want_ok else 'REJECT'} got {'ACCEPT' if got_ok else 'REJECT'} "
          f"{status}  cats={cats(rep)} {first}")
    return got_ok == want_ok, rep


def szilassi_links(d):
    tri = [set(t) for t in d['tri']]
    links = {}
    for X, cyc in enumerate(d['faces']):
        k = len(cyc)
        nb = []
        for j in range(k):
            a, b = cyc[j - 1], cyc[j]
            common = (tri[a] & tri[b]) - {X}
            assert len(common) == 1
            nb.append(common.pop())
        links[str(X)] = nb
    return links


def main():
    cand = json.load(open(sys.argv[1]))
    szd = json.load(open(sys.argv[2]))
    P0 = [list(map(int, p)) for p in cand['planes']]
    L0 = {int(k): list(v) for k, v in cand['links'].items()}
    full = dict(F=16, V=112, E=168, genus=21, nonadjacent_pairs=0,
                pair_multiplicity_hist={1: 102, 2: 4, 3: 6, 5: 8})
    results = []

    # ---- positive controls
    tet_p = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [1, 1, 1, -1]]
    tet_l = {0: [1, 2, 3], 1: [0, 2, 3], 2: [0, 1, 3], 3: [0, 1, 2]}
    results.append(run('tetrahedron', tet_p, tet_l, True,
                       dict(F=4, V=4, E=6, genus=0, nonadjacent_pairs=0))[0])
    sz_p = [[Fr(c) for c in p] for p in szd['planes']]
    sz_l = szilassi_links(szd)
    results.append(run('Szilassi', sz_p, sz_l, True,
                       dict(F=7, V=14, E=21, genus=1, nonadjacent_pairs=0, pair_multiplicity_hist={1: 21}))[0])
    results.append(run('candidate (unchanged)', P0, L0, True, full)[0])
    L = copy.deepcopy(L0); L[5] = L[5][::-1]
    results.append(run('cand: face 5 list reversed', P0, L, True, full)[0])
    L = copy.deepcopy(L0); L[12] = L[12][5:] + L[12][:5]
    results.append(run('cand: face 12 list rotated', P0, L, True, full)[0])
    P = copy.deepcopy(P0); P[7] = [-c for c in P[7]]
    results.append(run('cand: plane 7 negated', P, L0, True, full)[0])
    P = [[-p[0], p[1], p[2], p[3]] for p in P0]
    results.append(run('cand: mirror x -> -x', P, L0, True, full)[0])
    P = [[p[0], p[1], p[2], 3 * p[3]] for p in P0]
    results.append(run('cand: homothety x3', P, L0, True, full)[0])
    t = (Fr(7, 3), Fr(-5), Fr(11, 2))
    P = [[Fr(p[0]), Fr(p[1]), Fr(p[2]), p[3] - (p[0] * t[0] + p[1] * t[1] + p[2] * t[2])] for p in P0]
    results.append(run('cand: translated', P, L0, True, full)[0])
    rng = random.Random(7)
    perm = list(range(16)); rng.shuffle(perm)
    P = [None] * 16; L = {}
    for X in range(16):
        P[perm[X]] = P0[X]
        L[perm[X]] = [perm[Y] for Y in L0[X]]
    results.append(run('cand: faces relabelled', P, L, True, full)[0])

    # ---- negative controls on the candidate
    P = copy.deepcopy(P0); P[9] = list(P[8])
    results.append(run('cand: plane 9 := plane 8', P, L0, False)[0])
    P = copy.deepcopy(P0); P[9] = [-2 * c for c in P[8]]
    results.append(run('cand: plane 9 := -2*plane 8', P, L0, False)[0])
    P = copy.deepcopy(P0); P[13] = P[12][:3] + [P[12][3] + 1000]
    results.append(run('cand: plane 13 parallel to 12', P, L0, False)[0])
    L = copy.deepcopy(L0); L[0][3], L[0][4] = L[0][4], L[0][3]
    results.append(run('cand: face 0 entries 3,4 swapped', P0, L, False)[0])
    L = copy.deepcopy(L0); L[12][0], L[12][6] = L[12][6], L[12][0]
    results.append(run('cand: face 12 entries 0,6 swapped', P0, L, False)[0])
    L = copy.deepcopy(L0); del L[3][5]
    results.append(run('cand: face 3 entry 5 deleted', P0, L, False)[0])
    P = copy.deepcopy(P0); P[4], P[8] = P[8], P[4]
    results.append(run('cand: planes 4 and 8 exchanged', P, L0, False)[0])
    L = copy.deepcopy(L0); L[15] = L[15] + [L[15][0], L[15][1]]
    results.append(run('cand: face 15 list extended', P0, L, False)[0])

    # touching and crossing: move plane X through the nearest non-incident vertex v whose foot lies in face X
    rep = C.check(P0, L0, margins=False, n_samples=0)
    assert rep['ok']
    # recompute vertices locally
    best = None
    Pf = [tuple(Fr(c) for c in p) for p in P0]
    verts = {}
    for X in range(16):
        k = len(L0[X])
        for i in range(k):
            Y, Z = L0[X][i], L0[X][(i + 1) % k]
            p = C.solve3([Pf[X][:3], Pf[Y][:3], Pf[Z][:3]], [-Pf[X][3], -Pf[Y][3], -Pf[Z][3]])
            verts.setdefault(p, set()).update({X, Y, Z})
    for X in range(16):
        k = len(L0[X])
        cornersX = [C.solve3([Pf[X][:3], Pf[L0[X][i]][:3], Pf[L0[X][(i + 1) % k]][:3]],
                             [-Pf[X][3], -Pf[L0[X][i]][3], -Pf[L0[X][(i + 1) % k]][3]]) for i in range(k)]
        kax = C.proj_axis(Pf[X][:3])
        poly2 = [C.proj(kax, p) for p in cornersX]
        nn = C.dot(Pf[X][:3], Pf[X][:3])
        for v, fs in verts.items():
            if X in fs:
                continue
            val = C.pval(Pf[X], v)
            foot = C.sub(v, C.mul(Fr(val) / nn, Pf[X][:3]))
            if C.pip2(C.proj(kax, foot), poly2) == 'in':
                d2 = Fr(val) ** 2 / nn
                if best is None or d2 < best[0]:
                    best = (d2, X, v, val)
    d2, X, v, val = best
    print(f'touch/cross controls use plane {X} and vertex on faces {sorted(verts[v])}, '
          f'distance {float(d2) ** 0.5:.3e}')
    for name, factor in (('touch (vertex exactly on face)', Fr(1)), ('cross (plane moved 2x past)', Fr(2)),
                         ('cross (plane moved 1.5x past)', Fr(3, 2))):
        P = [list(map(Fr, p)) for p in P0]
        P[X][3] = P[X][3] - factor * val   # new plane value at v: val - factor*val
        results.append(run('cand: ' + name, P, L0, False, stop_early=True)[0])

    # shift scan: each plane's offset d moved by a relative amount; report the failing categories
    print('shift scan (plane offset d -> d*(1+s)):')
    for X in (0, 4, 8, 12):
        for s in (Fr(1, 10 ** 6), Fr(1, 10 ** 5), Fr(1, 10 ** 4), Fr(1, 10 ** 3), Fr(1, 100)):
            P = [list(map(Fr, p)) for p in P0]
            P[X][3] = P[X][3] * (1 + s)
            rep = C.check(P, L0, margins=False, n_samples=0)
            print(f'   plane {X:2d} s={float(s):.0e}: {"ACCEPT" if rep["ok"] else "REJECT"} {cats(rep)}')

    # Szilassi with one plane shifted: still embedded (the float sampler finds no crossing either)
    import fsample16 as S
    szl_int = {int(k): v for k, v in sz_l.items()}
    for X, s in ((0, Fr(-3, 10)), (3, Fr(1, 5)), (5, Fr(1, 10))):
        P = [list(p) for p in sz_p]
        P[X][3] = P[X][3] * (1 + s)
        ok, rep = run(f'Szilassi: plane {X} d*(1+{float(s)})', P, sz_l, True,
                      dict(F=7, V=14, E=21, genus=1, nonadjacent_pairs=0))
        results.append(ok and S.crossings(P, szl_int) == [])
    # Szilassi with all planes randomly perturbed: simple faces, valid map, but faces cross
    crossing = [[-3282, 999, 3983, 260696], [-13417, 8588, -20896, 591896], [7338, -7074, -16435, 772510],
                [3123, -33858, -13095, -3054807], [-1389, 51194, 13521, -2709975], [8140, 7350, 9005, -1511501],
                [-11579, -4679, 5555, -1650701]]   # found by randscan16.py seed 1
    ok, rep = run('Szilassi: random perturbation (cross)', crossing, sz_l, False)
    exact_bad = sorted(rep['info'].get('bad_pairs', []))
    samp_bad = sorted((a, b) for a, b, _ in S.crossings(crossing, szl_int))
    print(f'    exact bad pairs {exact_bad}; float-sampler crossing pairs {samp_bad}')
    results.append(ok and {c for c, _ in rep['fails']} >= {'embed', 'embed3'} and exact_bad == samp_bad)

    print(f'controls as expected: {sum(results)}/{len(results)}')


if __name__ == '__main__':
    main()
