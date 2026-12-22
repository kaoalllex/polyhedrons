"""Exact check and classification (isomorphism of the face map, mirror images identified) of annealing hits.
usage: classify.py FILE...   prints one line per class; saves representatives to classes_N.json"""
import sys, collections, json, glob
from fractions import Fraction as F
import known
from solid import boundary, links_of
sys.path.insert(0, '../../code')
from ladder_exact import verify
def canon(L):
    """canonical code of a cubic map given by the cyclic neighbour lists of its faces (several edges per pair allowed)"""
    # darts: (face, position); edge i of face X lies between vertices i-1,i ; vertex i = X, L[X][i], L[X][i+1]
    n = len(L); vert = collections.defaultdict(list)
    for x in range(n):
        m = len(L[x])
        for i in range(m): vert[frozenset((x, L[x][i], L[x][(i+1) % m]))].append((x, i))
    # twin of the edge i of x: on the face y=L[x][i], the edge j with L[y][j]=x sharing both end vertices
    ends = {}
    tw = {}
    byedge = collections.defaultdict(list)
    for x in range(n):
        m = len(L[x])
        for i in range(m):
            a = frozenset((x, L[x][i-1], L[x][i])); b = frozenset((x, L[x][i], L[x][(i+1) % m])); byedge[(frozenset((x, L[x][i])), frozenset((a, b)))].append((x, i))
    for k, v in byedge.items():
        if len(v) != 2: return None
        tw[v[0]] = v[1]; tw[v[1]] = v[0]
    best = None; darts = list(tw); step = {1: 1, -1: -1}
    for d0 in darts:
        for s0 in (1, -1):
            num = {}; order = []; code = []
            # breadth first over darts with orientation flag; orientations consistent when neighbours turn oppositely
            def orient(d, s):
                x, i = d; y, j = tw[d]; m = len(L[x]); nxt = frozenset((x, L[x][i], L[x][(i+s) % m])) ; k = len(L[y]); return 1 if frozenset((y, L[y][j], L[y][(j+1) % k])) != nxt else -1
            num[d0[0]] = (0, d0[1], s0); order.append(d0[0]); q = 0; bad = False
            while q < len(order):
                x = order[q]; q += 1; _, i0, s = num[x]; m = len(L[x]); row = [m]
                for t in range(m):
                    i = (i0 + s*t) % m; y, j = tw[(x, i)]
                    if y not in num:
                        num[y] = (len(order), j, orient((x, i), s)); order.append(y)
                    k, j0, sy = num[y]; row.append(k); row.append(((j - j0)*sy) % len(L[y]))
                code += row
                if best is not None and code > best[:len(code)]: bad = True; break
            if not bad and (best is None or code < best): best = code
    return tuple(best)
def solid_of(line, D=10**12):
    w = line.split(); n = int(w[0]); H = [tuple(int(round(float(x)*D)) for x in p.split(',')) for p in w[1:n+1]]; cells = set(map(int, w[n+2:]))
    edges, faces = boundary(H, lambda p, s: sum(1 << i for i in range(n) if s[i] > 0) in cells)
    if any(len(c) != 1 for c in faces.values()): return None
    return H, links_of(faces)
if __name__ == '__main__':
    names = {}
    for nm in ('SZ', 'RV', 'MZ', 'P1', 'P2'): names[canon(known.ALL[nm]()[1])] = nm
    cnt = collections.Counter(); rep = {}; bad = 0
    for f in sys.argv[1:]:
        for l in open(f):
            try: r = solid_of(l)
            except Exception as e: bad += 1; continue
            if r is None: bad += 1; continue
            H, L = r; v = verify([list(map(F, h)) for h in H], L)
            if not v['EMBEDDED']: bad += 1; continue
            c = canon(L); cnt[c] += 1; rep.setdefault(c, (H, L, v['V_E_F_chi']))
    print('checked', sum(cnt.values()), 'failed', bad, 'classes', len(cnt))
    for i, (c, k) in enumerate(cnt.most_common()):
        H, L, v = rep[c]; print(' ', names.get(c, 'NEW?'), 'VEFchi', v, 'genus', 1 - v[3]//2, 'count', k, 'face sizes', sorted(len(x) for x in L.values()) if isinstance(L, dict) else sorted(len(x) for x in L))
