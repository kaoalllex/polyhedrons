"""All solids with pairwise adjacent faces on the planes of a given solid, any genus, with the search of E-261223-10 (10 planes: 0.2 s, 11: 4 s).
usage: on_planes.py SOLID.json OUTPREFIX      writes OUTPREFIX_K.json with planes and links, every one checked exactly
If the plane at infinity of the input cuts a solution, all planes are moved by a projective map that sends a plane that misses it to infinity."""
import itertools, json, os, subprocess, sys, tempfile
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__)); SEARCH = os.path.join(HERE, '..', '..', 'experiments', 'E-261223-10-all-arrangements-of-nine-planes')
src, out = map(os.path.abspath, sys.argv[1:3]); os.chdir(HERE); sys.path.insert(0, HERE)
from tocand import solve


def det(m):
    if len(m) == 1: return m[0][0]
    return sum((-1) ** k * m[0][k] * det([r[:k] + r[k + 1:] for r in m[1:]]) for k in range(len(m)) if m[0][k])


P = json.load(open(src))['planes']
if any(isinstance(x, float) for h in P for x in h): P = [[round(x * 10**10) for x in h] for h in P]
n = len(P); assert n <= 11, 'search.hpp keeps the lines in 64 bits: at most 11 planes'
D = [det([list(P[i]) for i in t]) for t in itertools.combinations(range(n), 4)]; assert all(D), 'four planes through a point'
with tempfile.TemporaryDirectory() as T:
    for f in ('arrangements.hpp', 'search.hpp'):            # both are made for ten planes: MAXN, and 2(n - 2) bits in cand
        open(os.path.join(T, f), 'w').write(open(os.path.join(SEARCH, f)).read().replace('MAXN = 10;', 'MAXN = %d;' % max(n, 10)).replace('uint16_t cand[L]', 'uint32_t cand[L]'))
    open(os.path.join(T, 'signs'), 'w').write(''.join('+' if d > 0 else '-' for d in D) + '\n')
    subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-DPLANES=%d' % n, '-I', T, '-o', T + '/on_planes', 'on_planes.cpp'], check=True)
    found = subprocess.run([T + '/on_planes', T + '/signs'], check=True, capture_output=True, text=True).stdout.splitlines()
H = np.array(P, float); H /= np.linalg.norm(H, axis=1)[:, None]; good = 0
for k, line in enumerate(found):
    C = {int(x) for x in line.split()[3:]}; Y = []           # corners of solid cells as homogeneous vectors; the sign is the one of the cell
    for t in itertools.combinations(range(n), 3):
        y = np.array([(-1) ** j * np.linalg.det(np.delete(H[list(t)], j, 1)) for j in range(4)]); y /= np.linalg.norm(y); b = sum(1 << q for q in t)
        for s in (1, -1):
            m = sum(1 << q for q in range(n) if q not in t and s * (H[q] @ y) > 0)
            if any((c & ~b) == m for c in C): Y.append(s * y)
    Y = np.array(Y); B = np.eye(4)
    if (Y @ B[3]).max() < 0: Y, C = -Y, {(1 << n) - 1 ^ c for c in C}      # the search prints a solid or its opposite copy on the sphere
    moved = (Y @ B[3]).min() <= 0
    if moved:
        r = linprog([0, 0, 0, 0, -1], A_ub=np.hstack([-Y, np.ones((len(Y), 1))]), b_ub=np.zeros(len(Y)), bounds=[(-1, 1)] * 4 + [(None, None)]); h = r.x[:4]
        if -r.fun < 1e-12: print(k, 'no plane misses this solution: not a solid with these planes'); continue
        if abs(h[3]) < 1e-3: B[int(np.argmax(abs(h)))] = B[3]
        B[3] = h
    Q = [tuple(int(round(x * 10**12)) for x in h) for h in H @ np.linalg.inv(B)]; r = solve(Q, C)
    if not r or not r[1]['all_pairs_adjacent']: print(k, 'fails the exact check after rounding'); continue
    json.dump({'planes': Q, 'links': {str(a): list(l) for a, l in r[0].items()}}, open('%s_%d.json' % (out, k), 'w')); good += 1
    print(k, r[1]['V_E_F_chi'], 'EMBEDDED, all pairs adjacent', '(infinity moved)' * bool(moved))
print(n, 'planes,', len(found), 'solutions,', good, 'written')
