"""Known face-neighbourly polyhedra as integer planes (a,b,c,d): ax+by+cz+d=0 and links (cyclic neighbour lists)."""
import json, sys, os
R = '../..'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R + '/code')
import control_rost_vigh as CR

def walks_to_links(walks):
    ef = {}
    for f, w in walks.items():
        for k in range(len(w)):
            ef.setdefault(frozenset((w[k], w[(k + 1) % len(w)])), []).append(f)
    return {f: [[g for g in ef[frozenset((w[k], w[(k + 1) % len(w)]))] if g != f][0] for k in range(len(w))]
            for f, w in walks.items()}

def rv():
    return CR.build()

def mizhaev():
    d = json.load(open(R + '/literature/mizhaev2026-planes.json'))
    H = [list(map(int, p)) for p in d['planes_abcd_zero_form']]
    return H, walks_to_links({int(k) - 1: v for k, v in d['face_walks_1based'].items()})

def szilassi():
    d = json.load(open(HERE + '/szilassi.json'))
    from math import gcd
    H = []
    for p in d['planes']:
        a, b, c, r = map(int, p); g = gcd(gcd(a, b), gcd(c, r)); H.append([a // g, b // g, c // g, -r // g])
    return H, walks_to_links({i: w for i, w in enumerate(d['faces'])})

def ext(name):
    d = json.load(open(R + '/witnesses/external_s1_g11/%s.json' % name))
    if isinstance(d, list): d = d[0]
    return [list(p) for p in d['planes']], {int(k): v for k, v in d['links'].items()}

ALL = {'SZ': szilassi, 'RV': rv, 'MZ': mizhaev, 'P1': lambda: ext('P1'), 'P2': lambda: ext('P2')}

if __name__ == '__main__':
    from ladder_exact import verify
    for nm, f in ALL.items():
        H, L = f()
        r = verify(H, L)
        print(nm, len(H), r['EMBEDDED'], r['V_E_F_chi'], [len(L[k]) for k in sorted(L)], H)
