"""Independent recomputation of the single-wall neighbours of P1/P2 (cross-review 2026-12-09).
Planes a x + b y + c z = d as published; exact Fractions throughout."""
import itertools, json, sys
from fractions import Fraction as Fr

def load(path):
    d = json.load(open(path))
    return [[Fr(x) for x in r] for r in d['planes']]

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))

def det4(m):
    return sum((-1)**j * m[0][j] * det3([[r[k] for k in range(4) if k != j] for r in m[1:]]) for j in range(4))

def point(P, t):
    A = [P[i][:3] for i in t]; b = [P[i][3] for i in t]; D = det3(A)
    assert D != 0
    out = []
    for c in range(3):
        M = [row[:] for row in A]
        for r in range(3):
            M[r][c] = b[r]
        out.append(det3(M) / D)
    return out

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def sgn(x):
    return (x > 0) - (x < 0)

def rows(P):                         # our convention a x + b y + c z + d' = 0, d' = -d
    return [[r[0], r[1], r[2], -r[3]] for r in P]

def chirotope(P):
    R = rows(P)
    q = {Q: sgn(det4([R[i] for i in Q])) for Q in itertools.combinations(range(12), 4)}
    t = {T: sgn(det3([R[i][:3] for i in T])) for T in itertools.combinations(range(12), 3)}
    return q, t

def d2perms(P):
    perms = []
    for s, t in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        pi = []
        for r in P:
            img = [s*r[0], t*r[1], s*t*r[2], r[3]]
            pi.append(next(j for j, q in enumerate(P) if q == img or q == [-x for x in img]))
        perms.append(tuple(pi))
    return perms

def walls(P):
    n = len(P); out = []
    for i in range(n):
        others = [j for j in range(n) if j != i]
        crit = {}
        for t in itertools.combinations(others, 3):
            v = point(P, t); crit.setdefault(dot(P[i][:3], v), []).append(t)
        d0 = P[i][3]; assert d0 not in crit
        vals = sorted(crit)
        for direction in (1, -1):
            side = [c for c in vals if (c - d0) * direction > 0]
            side.sort(key=lambda c: (c - d0) * direction)
            assert side, (i, direction)
            c = side[0]; nxt = side[1] if len(side) > 1 else None
            new = (c + nxt) / 2 if nxt is not None else c + direction
            Q = P[:i] + [P[i][:3] + [new]] + P[i+1:]
            out.append(dict(plane=i, direction=direction, crossed=c, triples_at_wall=crit[c], new_d=new, Q=Q,
                            gap_ratio=float(abs(c - d0)), next_gap=float(abs(nxt - c)) if nxt is not None else None))
    return out

def local_sequences(P):
    """For every pair {i,j}: order of the other planes' crossings along line ij (exact)."""
    n = len(P); seq = {}
    for i, j in itertools.combinations(range(n), 2):
        a, b = P[i][:3], P[j][:3]
        u = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
        ts = sorted((dot(point(P, tuple(sorted((i, j, k)))), u), k) for k in range(n) if k not in (i, j))
        assert len({t for t, _ in ts}) == n - 2
        seq[(i, j)] = [k for _, k in ts]
    return seq

def canon(seq, n=12):
    best = None
    for (i, j), s in seq.items():
        for x, y in ((i, j), (j, i)):
            for order in (s, s[::-1]):
                lab = {x: 0, y: 1}
                for k, z in enumerate(order):
                    lab[z] = k + 2
                enc = []
                for (p, q), t in seq.items():
                    a, b = sorted((lab[p], lab[q])); w = [lab[z] for z in t]
                    enc.append(((a, b), min(tuple(w), tuple(w[::-1]))))
                enc = tuple(sorted(enc))
                if best is None or enc < best:
                    best, count = enc, 1
                elif enc == best:
                    count += 1
    return best, count

def main(p1, p2):
    report = {}; canons = {}; auts = {}; maxoff = []
    for name, path in (('P1', p1), ('P2', p2)):
        P = load(path); q0, t0 = chirotope(P)
        assert all(t0.values()) and all(q0.values())
        perms = d2perms(P)
        ws = walls(P); flipped = {}
        maxoff.extend((name, w['plane'], w['direction'], str(w['new_d']), w['next_gap'] is None) for w in ws if w['next_gap'] is None)
        for w in ws:
            assert len(w['triples_at_wall']) == 1, w
            q1, t1 = chirotope(w['Q'])
            changed = [Q for Q in q0 if q0[Q] != q1[Q]]
            assert all(q1.values()) and t1 == t0
            assert changed == [tuple(sorted((w['plane'],) + w['triples_at_wall'][0]))], (changed, w)
            flipped.setdefault(changed[0], []).append((w['plane'], w['direction'], str(w['new_d'])))
        orbits = {}
        for Q in flipped:
            rep = min(tuple(sorted(pi[k] for k in Q)) for pi in perms)
            orbits.setdefault(rep, []).append(Q)
        report[name] = dict(perms=perms, n_directed=len(ws), n_flipped=len(flipped),
                            orbits={str(k): len(v) for k, v in orbits.items()})
        canons[name], auts[name] = canon(local_sequences(P))
        for rep in sorted(orbits):
            Q = rep; i, direction, new = flipped[Q][0]
            P2_ = [r[:] for r in P]; P2_[i][3] = Fr(new)
            canons[f'{name}{list(Q)}'], auts[f'{name}{list(Q)}'] = canon(local_sequences(P2_))
            # every member of the orbit gives the same canonical form
            for Qm in orbits[rep]:
                i2, _, new2 = flipped[Qm][0]
                Pm = [r[:] for r in P]; Pm[i2][3] = Fr(new2)
                assert canon(local_sequences(Pm))[0] == canons[f'{name}{list(Q)}'], (name, rep, Qm)
            report[name].setdefault('moves', {})[str(list(Q))] = flipped[Q]
    keys = list(canons)
    eq = [(a, b) for a, b in itertools.combinations(keys, 2) if canons[a] == canons[b]]
    report['canonical_classes'] = len(set(canons.values())); report['equal_pairs'] = eq
    report['labels'] = keys; report['aut_local_sequences'] = auts
    report['max_offsets'] = maxoff
    print(json.dumps(report, indent=1, default=str))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
