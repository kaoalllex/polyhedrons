"""The known solids with 11 faces written over the even rule with 8 faces.  DIR: a folder with solids8, solids11 (cc.sh DIR/solids11 ../2026-12-25-blocks/solids.cpp 11).

    beam_frame.py frame              nine numbers for each of the 12 types (input of thin.cpp with "file")
    beam_frame.py plates             the eight inner planes against the rule (2, 2, 2, 2): all orders, signs of all determinants
    beam_frame.py signs              the inequalities that all 12 types share, and those that tell them apart
    beam_frame.py walk DIR SEED SEC  random walk inside the common inequalities: which types occur, how many solids they carry
    beam_frame.py touch DIR TYPE     where the two sheets of the thin plate meet the other planes
    beam_frame.py small DIR OUT      the solid with small integers and its exact checks
    beam_frame.py bases DIR OUT      starting solids for grow.cpp: OUT/b11.txt, OUT/b8.txt, OUT/rule.txt

Frame: L0, L1, L2, L3 are the planes a, c, 0', 0; the half-turn changes L0 with L1 and L2 with L3; x = L0 + L1 + L2 + L3."""
import itertools, json, math, os, subprocess, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
sys.path[:0] = [os.path.join(HERE, '..', '2026-12-25-blocks'), os.path.join(ROOT, 'experiments', 'E-261222-04-the-rule'), os.path.join(ROOT, 'experiments', 'E-261222-02-fifteen-faces-by-merging')]
import structure
KNOWN = os.path.join(HERE, '..', '2026-12-24-words-for-fifteen', 'solids-11.txt')
NAMES = ['a', 'c', "0'", '0', '2', "2'", 'b', 'd', 'p', "p'", 'x']      # p, p' are the pair 1, 1' of the older pages
TURN = [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10]
LETTERS = 'k A B t u e s C r'.split()
SMALL = dict(zip(LETTERS, (3, 13, 14, 1, 4, 7, 8, 15, 10)))              # over 16


def turn(v): return [v[1], v[0], v[3], v[2]]


def planes(k, A, B, t, u, e, s, C, r, one=1):
    """the 11 planes as forms in L0..L3; the nine numbers are positive in all known types"""
    two, b, p = [one, -k, -A, B], [-t, u, -one, -e], [s, -one, -C, r]
    return [[int(i == j) for j in range(4)] for i in range(4)] + [two, turn(two), b, turn(b), p, turn(p), [1] * 4]


def frame():
    out = []
    for n, P, C, side in structure.types(KNOWN):       # a b c d 0 0' 1 1' 2 2' x
        P = np.array(P); Q = P @ np.linalg.inv(P[[0, 2, 5, 4]]); x = Q[10]; Q = Q / np.abs(x)
        assert np.allclose(np.abs(x), [abs(x[0])] * 2 + [abs(x[2])] * 2) and x[0] * x[2] > 0
        two, b, p = Q[8] / Q[8][0], Q[1] / Q[1][2], Q[6] / -Q[6][1]
        out.append([-two[1], -two[2], two[3], b[0], -b[1], b[3], p[0], -p[2], p[3]])
    return out


def order(P, idx): return np.sign(np.linalg.det(np.array(P, float)[np.array(idx)]))


def plates():
    import rule
    Q4 = list(itertools.combinations(range(8), 4)); H, B = rule.planes((2, 2, 2, 2), 1000, 1000); cells = rule.cells(H)
    side = structure.sides({m for m in cells if rule.solid(m, B)}, cells, 8); R = [[-x if side >> i & 1 else x for x in H[i]] for i in range(8)]
    perms = np.array(list(itertools.permutations(range(8)))); par = {p: (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) for p in itertools.permutations(range(4))}; w = order(R, Q4)
    for t, (n, P, C, sd) in enumerate(structure.types(KNOWN)):
        idx = [0, 2, 5, 4, 8, 9, 1, 3]; A = [[-x if sd >> i & 1 else x for x in P[i]] for i in idx]; D = np.zeros((8,) * 4); z = order(A, Q4)
        for q, v in zip(Q4, z):
            for p, s in par.items(): D[tuple(q[i] for i in p)] = s * v
        got = (D[tuple(perms[:, [q[i] for q in Q4]] for i in range(4))] * w).sum(1); ok = [perms[i] for i in np.where(np.abs(got) == 70)[0]]
        parts = {tuple(sorted(tuple(sorted(NAMES[p[i]] for i in b)) for b in B)) for p in ok}
        print('type %2d: %d orders with all 70 signs; plates %s; half-turn %s' % (t, len(ok), ' '.join('(%s)' % ', '.join(b) for b in sorted(parts)[0]), 'XOR %d' % ([i for i in range(4) if TURN[ok[0][B[0][0]]] in [ok[0][j] for j in B[i]]][0])), '' if len(parts) == 1 else 'NOT UNIQUE')


def signs():
    """factors of all determinants of four planes: common inequalities (expression > 0), expressions with different signs, table of signs"""
    import sympy as sp
    X = sp.symbols(LETTERS, positive=True); P = planes(*X); fac = []; seen = set(); val = frame()
    for q in itertools.combinations(range(11), 4):
        if tuple(sorted(TURN[i] for i in q)) in seen: continue
        seen.add(q)
        for f, _ in sp.factor_list(sp.expand(sp.Matrix([P[i] for i in q]).det(method='berkowitz')))[1]:
            if len({c > 0 for c in sp.Poly(f, *X).coeffs()}) > 1 and f not in fac: fac.append(f)
    s = np.array([np.sign(sp.lambdify(X, fac)(*v)) for v in val]); key = lambda i: (len(str(fac[i])), str(fac[i]))
    return X, [sp.expand(fac[i] * int(s[0, i])) for i in sorted(range(len(fac)), key=key) if len(set(s[:, i])) == 1], [fac[i] for i in sorted(range(len(fac)), key=key) if len(set(s[:, i])) > 1], len(seen)


def solids(P, d):
    """all solids with the half-turn on the planes, as sets of cells (complete search)"""
    n = len(P); r = subprocess.run([os.path.join(d, 'solids%d' % n)], input=' '.join(','.join(repr(float(x)) for x in p) for p in P) + ' | ' + ' '.join(map(str, TURN[:n])) + '\n', capture_output=True, text=True, check=True).stdout.splitlines()
    assert r[-1] == 'END complete', r[-1]
    return [set(map(int, l.split()[2:])) for l in r[:-1]]


def walk(d, seed, sec):
    import sympy as sp
    X, com, dif, _ = signs(); fc, fd = sp.lambdify(X, com, cse=True), sp.lambdify(X, dif, cse=True); val = frame(); sign = lambda x: ''.join('+' if v > 0 else '-' for v in fd(*x)); known = {sign(v) for v in val}
    r = np.random.default_rng(seed); t0 = time.time(); n = 0; rep = {}
    while time.time() - t0 < sec:
        x = np.array(val[r.integers(12)])
        for _ in range(4000):
            n += 1; y = x.copy(); h = np.exp(r.uniform(np.log(1e-3), 0))
            if r.random() < .5: i = r.integers(9); y[i] *= np.exp(h * r.normal())
            else: y *= np.exp(h * r.normal(size=9))
            if r.random() < .5: j = r.choice([1, 2, 7]); y[j] = 1 - (1 - x[j]) * np.exp(h * r.normal())
            if min(fc(*y)) > 0: x = y; rep.setdefault(sign(x), x.copy())
    c = {k: len(solids(planes(*x), d)) for k, x in rep.items()}
    print('seed %d: %d steps, %d types (%d known, %d new), solids %s, together %d' % (seed, n, len(c), len(known & set(c)), len(set(c) - known), sorted(c.values()), sum(c.values())))


def touch(d, t):
    """every place where the line of 0' or b with another plane q has an edge: colours below, between and above the two sheets, on the negative / positive side of q"""
    P = np.array(planes(*frame()[t]), float); C = solids(P, d)[0]; F, G = 2, 6; rest = [q for q in range(11) if q not in (F, G)]
    for q in rest:
        u, w = np.linalg.svd(P[[F, q]])[2][2:]; cuts = sorted((np.arctan2(-(P[r] @ u), P[r] @ w) % np.pi, r) for r in range(11) if r not in (F, q)); print('  ', NAMES[q])
        for (t0, r0), (t1, r1) in zip(cuts, cuts[1:] + [(cuts[0][0] + np.pi, cuts[0][1])]):
            for lift in (1, -1):
                y = lift * (np.cos((t0 + t1) / 2) * u + np.sin((t0 + t1) / 2) * w); base = sum(int(P[r] @ y > 0) << r for r in rest if r != q); first = (G, F) if (P[G] @ y) / P[G][2] > 0 else (F, G)
                pat = [[int((base | z << q | sum(int((P[s][2] > 0) == (l > i)) << s for i, s in enumerate(first))) in C) for l in range(3)] for z in (0, 1)]
                e = [NAMES[first[l]] for l in (0, 1) if (pat[0][l] ^ pat[0][l + 1]) != (pat[1][l] ^ pat[1][l + 1])]
                if e: print('      between %-2s and %-2s  %s / %s   edge with %s' % (NAMES[r0], NAMES[r1], *(''.join(map(str, x)) for x in pat), ' and '.join(e)))


def small(d, out):
    import pilot
    P = planes(**SMALL, one=16); H = []
    for a, b, c, e in P: h = (6 * a + 2 * (c + e), 6 * b + 2 * (c + e), 3 * (c - e), c + e); g = math.gcd(*h); H.append([v // g for v in h])      # x = L0, y = L1, z = L2 - L3, plane at infinity -2 L0 - 2 L1 + 3 L2 + 3 L3
    print('planes', H)
    for i, C in enumerate(solids(P, d)):
        for name, cells in (('small-11-%d.json' % i, sorted(C)), ('damaged.json', sorted(C)[1:])):
            f = os.path.join(out, name); r = pilot.solve(H, set(cells))
            if not r: print('  ', name, 'refused'); continue
            json.dump({'planes': H, 'links': {str(k): list(v) for k, v in r[0].items()}, 'cells': cells}, open(f, 'w')); (rep,) = pilot.verify_file(f, target='all-pairs')
            c = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), f], capture_output=True, text=True); print('  ', name, 'verify_candidate', rep['PASS'], rep['V_E_F_chi'], '; verify_s1_cells', c.returncode == 0)


def bases(d, out):
    def line(f, P, C, grp): n = len(P); f.write('%d %s | %s | %s | %d | %s\n' % (n, ' '.join(','.join('%.17g' % x for x in p) for p in P), ' '.join(map(str, TURN[:n])), ' '.join(map(str, grp)), structure.sides(C, structure.lifts(P), n), ' '.join(map(str, sorted(C)))))
    with open(os.path.join(out, 'b11.txt'), 'w') as f, open(os.path.join(out, 'b8.txt'), 'w') as g:
        for v in frame():
            P = [np.array(p, float) / max(map(abs, p)) for p in planes(*v)]
            for C in solids(P, d): line(f, P, C, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6])
            for C in solids(P[:8], d): line(g, P[:8], C, [0, 1, 2, 3] * 2)
    with open(os.path.join(out, 'rule.txt'), 'w') as f:      # sheet 1 of the rule: L_X + eps (.82 L_Y - .08 L_Z + .92 L_P); half-turns XOR 1 and XOR 3
        for u in (1, 3):
            o = [0, u, 2, 2 ^ u]; P = []
            for i in (2, 1):
                for X in o: c = [0.] * 4; c[X] = 1; s = .02 * (i == 1); c[X ^ 1] += .821 * s; c[X ^ 2] -= .0799 * s; c[X ^ 3] += .9201 * s; P.append(np.array([c[x] for x in o]))
            for C in solids(P, d): line(f, P, C, [0, 1, 2, 3] * 2)


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'frame': [print(' '.join('%s=%.4g' % z for z in zip(LETTERS, v)) if len(a) < 3 else ' '.join('%.17g' % x for x in v)) for v in frame()]
    elif a[1] == 'plates': plates()
    elif a[1] == 'signs':
        X, com, dif, n = signs(); print(n, 'determinants up to the half-turn;', len(com), 'common inequalities, expression > 0:'); [print('  ', f) for f in com]; print(len(dif), 'expressions with different signs:'); [print('  ', f) for f in dif]
    elif a[1] == 'walk': walk(a[2], int(a[3]), float(a[4]))
    elif a[1] == 'touch': touch(a[2], int(a[3]))
    elif a[1] == 'small': small(a[2], a[3])
    elif a[1] == 'bases': bases(a[2], a[3])
