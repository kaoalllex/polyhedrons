"""Review-session price of an exact local-patch enumeration (no target decision is made: candidates are only counted;
exact verify is timed on 30 genus-11-preserving or arbitrary candidates)."""
import itertools, json, sys, time
from fractions import Fraction as Fr
from pathlib import Path
path, K = sys.argv[1], int(sys.argv[2]); sys.argv = sys.argv[:1]
import planted as PL
base, Tables, verify = PL.base, PL.Tables, PL.verify
d = json.loads(Path(path).read_text())
rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
a = base.arrangement(rows); T = Tables(a); h = base.integer_planes(rows)
verts = [[Fr(x) for x in v] for v in d['vertices']]
plane_of = [(set.intersection(*[set(d['tri'][v]) for v in cyc])).pop() for cyc in d['faces']]
pts = PL.exact_points(rows); by_cell = {}
for t, p in pts.items():
    sv = [PL.sgn(sum(x * y for x, y in zip(rw[:3], p)) + rw[3]) for rw in rows]
    for oc in itertools.product((-1, 1), repeat=3):
        key = sv[:]
        for i, s in zip(t, oc):
            key[i] = s
        by_cell.setdefault(tuple(key), []).append(p)
S = {k for k in T.cells if PL.inside([sum(p[j] for p in by_cell[k]) / len(by_cell[k]) for j in range(3)], d['faces'], verts, rows, plane_of)}
cells = list(T.cells); nb = {c: [o for o in cells if sum(x != y for x, y in zip(c, o)) == 1] for c in cells}
def connected_sets(pool, k):
    seen = set(); frontier = {frozenset([c]) for c in pool}
    out = set(frontier)
    for _ in range(k - 1):
        new = set()
        for s in frontier:
            for c in s:
                for o in nb[c]:
                    if o in pool and o not in s:
                        new.add(s | {o})
        out |= new; frontier = new
    return out
t0 = time.monotonic()
add = connected_sets(set(cells) - S, K); rem = connected_sets(S, K)
t1 = time.monotonic()
sample = list(add)[:15] + list(rem)[:15]; ok = 0; t2 = time.monotonic()
for ch in sample:
    new = (S | ch) if ch.isdisjoint(S) else (S - ch)
    try:
        links = base.extract_links(a, new)
        if len(links) == 12:
            g = verify(h, links, require_all_pairs=True); ok += bool(g['EMBEDDED'])
    except Exception:
        pass
t3 = time.monotonic()
print(json.dumps(dict(source=path, K=K, solid=len(S), add=len(add), remove=len(rem), t_enumerate=round(t1 - t0, 2),
                      sampled=len(sample), sec_per_candidate=round((t3 - t2) / len(sample), 4))))
