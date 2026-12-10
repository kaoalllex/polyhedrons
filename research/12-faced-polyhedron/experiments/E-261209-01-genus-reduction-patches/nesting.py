"""Inside-cell nesting: check of the README claim: in an arrangement, the P1-type solid is contained in a P2-type solid with
8 more cells. D2 orbits of bounded cells; every D2-invariant superset (P1 file) or subset (P2 file) differing by 8 cells
is checked by extract_links + exact verify."""
import itertools, json, sys
from fractions import Fraction as Fr
from pathlib import Path
import planted as PL
base, Tables, verify = PL.base, PL.Tables, PL.verify

def solid(d):
    """Exact arrangement of the polyhedron's planes and its inside cells by rational ray parity."""
    rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
    a = base.arrangement(rows); T = Tables(a); h = base.integer_planes(rows)
    # planted selection, as in planted.py
    verts = [[Fr(x) for x in v] for v in d['vertices']]
    plane_of = [ (set.intersection(*[set(d['tri'][v]) for v in cyc])).pop() for cyc in d['faces']]
    pts = PL.exact_points(rows); by_cell = {}
    for t, p in pts.items():
        sv = [PL.sgn(sum(x * y for x, y in zip(rw[:3], p)) + rw[3]) for rw in rows]
        for oc in itertools.product((-1, 1), repeat=3):
            key = sv[:]
            for i, s in zip(t, oc):
                key[i] = s
            by_cell.setdefault(tuple(key), []).append(p)
    S = set()
    for key in T.cells:
        P = by_cell[key]; q = [sum(p[k] for p in P) / len(P) for k in range(3)]
        if PL.inside(q, d['faces'], verts, rows, plane_of):
            S.add(key)
    return rows, a, T, h, S


def setup(path):
    rows, a, T, h, S = solid(json.loads(Path(path).read_text()))
    # D2 action on sign vectors
    acts = []
    for s, t in ((1, -1), (-1, 1), (-1, -1)):
        sig, eps = [], []
        for r in rows:
            img = [s * r[0], t * r[1], s * t * r[2], r[3]]
            j = next(j for j, q in enumerate(rows) if q == img or q == [-x for x in img])
            sig.append(j); eps.append(1 if rows[j] == img else -1)
        acts.append((sig, eps))
    def image(key, act):
        sig, eps = act; out = [0] * len(key)
        for i, v in enumerate(key):
            out[sig[i]] = eps[i] * v
        return tuple(out)
    cells = set(T.cells)
    assert all(image(k, A) in cells for k in cells for A in acts)
    assert all(image(k, A) in S for k in S for A in acts), 'published solid not D2-invariant'
    return a, T, h, S, image, acts


def scan(a, T, h, S, image, acts, grow):
    """All D2-invariant 8-cell changes of S that give an embedded all-pairs 12-face solid: (orbit sizes, scans tried, [(change, new solid, verify)])."""
    cells = set(T.cells)
    pool = (cells - S) if grow else S
    orbits = sorted({frozenset([k] + [image(k, A) for A in acts]) for k in pool}, key=lambda o: sorted(o))
    sizes = [len(o) for o in orbits]
    found, tried = [], 0
    for r in range(1, 5):
        for combo in itertools.combinations(range(len(orbits)), r):
            if sum(sizes[c] for c in combo) != 8:
                continue
            tried += 1
            ch = set().union(*(orbits[c] for c in combo))
            new = (S | ch) if grow else (S - ch)
            try:
                links = base.extract_links(a, new)
            except (ValueError, KeyError, StopIteration):
                continue
            if len(links) != 12:
                continue
            g = verify(h, links, require_all_pairs=True)
            if g['EMBEDDED'] and g['all_pairs_adjacent']:
                found.append((ch, new, g))
    return sizes, tried, found


def run(path, grow):
    a, T, h, S, image, acts = setup(path)
    sizes, tried, found = scan(a, T, h, S, image, acts, grow)
    hits = []
    for ch, new, g in found:
        hits.append(dict(cells=len(new), V_E_F_chi=g['V_E_F_chi'], face_sizes=sorted(set(len(c) for c in base.extract_links(a, new).values()))))
        # single connected components of the change, applied alone
        left = set(ch); comps = []
        while left:
            st = [left.pop()]; comp = set(st)
            while st:
                c = st.pop()
                for o in list(left):
                    if sum(x != y for x, y in zip(c, o)) == 1:
                        left.discard(o); comp.add(o); st.append(o)
            comps.append(comp)
        singles = []
        for comp in comps:
            one = (S | comp) if grow else (S - comp)
            try:
                l1 = base.extract_links(a, one); g1 = verify(h, l1, require_all_pairs=True)
                PL.mod['FIX'] = [int(k in one) for k in T.cells]; PL.mod['WORKERS'] = 1
                sol, inf = PL.mod['best_solid'](a, T, time_limit=30, target_edges=96, edges_at_least=False, max_runs=5)
                singles.append(dict(size=len(comp), EMBEDDED=g1['EMBEDDED'], all_pairs=g1['all_pairs_adjacent'], V_E_F_chi=g1['V_E_F_chi'], model=inf['status'], model_valid=inf.get('valid')))
            except Exception as exc:
                singles.append(dict(size=len(comp), error=type(exc).__name__ + ': ' + str(exc)[:80]))
        hits[-1]['single_components'] = singles
        partner = (S | ch) if grow else (S - ch)
        other = []
        for comp in comps:
            one = (partner - comp) if grow else (partner | comp)
            try:
                l1 = base.extract_links(a, one); g1 = verify(h, l1, require_all_pairs=True)
                PL.mod['FIX'] = [int(k in one) for k in T.cells]; PL.mod['WORKERS'] = 1
                sol, inf = PL.mod['best_solid'](a, T, time_limit=30, target_edges=96, edges_at_least=False, max_runs=5)
                other.append(dict(EMBEDDED=g1['EMBEDDED'], all_pairs=g1['all_pairs_adjacent'], V_E_F_chi=g1['V_E_F_chi'], model=inf['status']))
            except Exception as exc:
                other.append(dict(error=type(exc).__name__ + ': ' + str(exc)[:80]))
        hits[-1]['partner_single_components'] = other
    print(json.dumps(dict(source=path, grow=grow, solid_cells=len(S), orbit_sizes=sorted(sizes), tried=tried, hits=hits)))


if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2] == 'grow')
