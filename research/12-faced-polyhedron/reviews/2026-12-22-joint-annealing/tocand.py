"""Turn one annealing solution into a repository candidate file with small integer planes.
usage: tocand.py SOLFILE INDEX OUT.json [GROUP]    planes are rounded with the smallest denominator that keeps the solid valid; with GROUP=D2 the
rounded planes keep the exact D2 symmetry (planes 4j..4j+3 are images of plane 4j)."""
import sys, json, itertools
from fractions import Fraction as F
sys.path.insert(0, '../../code')
from ladder_exact import verify
from solid import boundary, links_of
def solve(H, cells):
    n = len(H)
    try: edges, faces = boundary(H, lambda p, s: sum(1 << i for i in range(n) if s[i] > 0) in cells)
    except Exception: return None
    if any(len(x) != 1 for x in faces.values()): return None
    L = links_of(faces); v = verify([list(map(F, h)) for h in H], L, require_all_pairs=False)
    return (L, v) if v['EMBEDDED'] else None
def main():
    f, i, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; g = sys.argv[4] if len(sys.argv) > 4 else ''
    w = open(f).read().splitlines()[i].split(); n = int(w[0]); P = [[float(x) for x in p.split(',')] for p in w[1:n+1]]; cells = set(map(int, w[n+2:]))
    fl = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    # sign pattern of each plane relative to the first of its orbit (rows of the group as used by the annealer)
    base = solve([tuple(int(round(x*10**12)) for x in p) for p in P], cells); assert base, 'not valid at full precision'
    miss = [p for p in itertools.combinations(range(n), 2) if p[1] not in base[0][p[0]]]
    for D in list(range(3, 200)) + [300, 500, 1000, 3000, 10**4, 10**5, 10**6]:
        for sc in (1.0, 1.3, 1.7):
            if g == 'D2':
                H = []
                for j in range(0, n, 4):
                    a = [int(round(x*D*sc)) for x in P[j]]
                    for k in range(4):
                        s = [1 if (P[j+k][q] >= 0) == (P[j][q] >= 0) else -1 for q in range(3)]; H.append((s[0]*a[0], s[1]*a[1], s[2]*a[2], a[3]))
            else: H = [tuple(int(round(x*D*sc)) for x in p) for p in P]
            if any(h[:3] == (0, 0, 0) for h in H): continue
            r = solve(H, cells)
            if r and [p for p in itertools.combinations(range(n), 2) if p[1] not in r[0][p[0]]] == miss:
                json.dump({'planes': [list(h) for h in H], 'links': {str(k): list(v) for k, v in r[0].items()}}, open(out, 'w')); print(n, 'faces', r[1]['V_E_F_chi'], 'missing pairs', len(miss), miss[:8], 'integers up to', max(abs(x) for h in H for x in h), '->', out); return
    print('rounding failed')
if __name__ == '__main__': main()
