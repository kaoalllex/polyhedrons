"""Text input for shape.cpp from a solid with symmetry, and back with an exact check.
usage: shape_io.py to SOLID.json IN.txt D2|C2|C2x|C2y|S4|C1      shape_io.py back SOLID.json OUT.txt RESULT.json"""
import sys, os, json, numpy as np
mode, src = sys.argv[1:3]; d = json.load(open(src)); H = np.array(d['planes'], float); L = {int(k): v for k, v in d['links'].items()}; n = len(H)
if mode == 'to':
    H /= np.linalg.norm(H[:, :3], axis=1)[:, None]; G = [(1, 1, 1, 1)] + {'D2': [(-1, -1, 1, 1), (1, -1, -1, 1), (-1, 1, -1, 1)], 'C2': [(-1, -1, 1, 1)], 'C2x': [(1, -1, -1, 1)], 'C2y': [(-1, 1, -1, 1)], 'S4': [(-1, -1, 1, 1), (-2, 2, -1, 1), (2, -2, -1, 1)], 'C1': []}[sys.argv[4]]          # S4: the quarter turn (x, y, z) -> (-y, x, -z); 2 means that x and y change places
    def im(i, g):
        a = np.array([x // 2 * H[i][c ^ 1] if abs(x) == 2 else x * H[i][c] for c, x in enumerate(g)]); c = min((np.abs(H[k] - s * a).sum(), k, s) for k in range(n) for s in (1, -1)); assert c[0] < 1e-6, (i, g, c); return c[1], c[2]
    base = {}; reps = []
    for i in range(n):
        if i in base: continue
        reps.append(i)
        for g in G:
            j, s = im(i, g)
            if j not in base: base[j] = (len(reps) - 1, [s * x for x in g])
    out = ['%d %d' % (n, len(reps))] + [' '.join('%.17g' % v for v in H[i]) + '  ' + ' '.join(str(int(abs(v) > 1e-9)) for v in H[i]) for i in reps]
    out += ['%d %s  %d %s' % (base[i][0], ' '.join(map(str, base[i][1])), len(L[i]), ' '.join(map(str, L[i]))) for i in range(n)]
    out += [str(len(G) - 1)] + [' '.join(str(im(i, g)[0]) for i in range(n)) for g in G[1:]]; open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
else:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../code')
    from fractions import Fraction as Fr
    from ladder_exact import verify
    w = open(sys.argv[3]).read().split('\n'); P = [list(map(float, r.split())) for r in w[1:n+1]]; v = verify([[Fr(x).limit_denominator(10**13) for x in h] for h in P], L)
    print('feature', w[0], 'EMBEDDED', v['EMBEDDED'], 'all pairs', v['all_pairs_adjacent']); json.dump({'planes': P, 'links': d['links'], 'feature': float(w[0])}, open(sys.argv[4], 'w'))
