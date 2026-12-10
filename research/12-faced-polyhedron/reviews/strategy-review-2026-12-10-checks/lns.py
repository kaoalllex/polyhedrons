"""Review-session check (2026-12-10): hinted minimisation of edge runs on the P1/P2 arrangements. The repository's
CP-SAT model (eager face connectivity, all 66 pairs, one disk face per plane, <= 5 runs per pair) with the published
solid as a hint and the objective Minimize(edge runs); CP-SAT's neighbourhood workers search mixed changes of any size
around the hint. Usage: lns.py P.json CAP WORKERS"""
import itertools, json, sys, time
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path('/Users/a.konyaev/src/my/polyhedrons/research/12-faced-polyhedron')
sys.path.insert(0, str(REPO / 'experiments/E-261209-01-genus-reduction-patches'))
import planted as PL                                    # noqa: E402

src = (REPO / 'code/solid_cpsat.py').read_text()
reps = [
    ("        model.Add(runs >= target_edges if edges_at_least else runs == target_edges)\n",
     "        model.Add(runs <= target_edges)\n        model.Minimize(runs)\n"),
    ("solver.parameters.num_workers = 1", "solver.parameters.num_workers = WORKERS"),
]
for a, b in reps:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
mod = {'__file__': str(REPO / 'code/solid_cpsat.py'), '__name__': 'solid_lns', 'WORKERS': 1}
exec(compile(src, 'solid_lns', 'exec'), mod)


def planted(d, rows, T):
    verts = [[Fr(x) for x in v] for v in d['vertices']]
    plane_of = [(set.intersection(*[set(d['tri'][v]) for v in cyc])).pop() for cyc in d['faces']]
    by_cell = {}
    for t, p in PL.exact_points(rows).items():
        sv = [PL.sgn(sum(a_ * b for a_, b in zip(rw[:3], p)) + rw[3]) for rw in rows]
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
    return S


def main(path, cap, workers):
    d = json.loads(Path(path).read_text())
    rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
    a = PL.base.arrangement(rows); T = PL.Tables(a); h = PL.base.integer_planes(rows)
    S = planted(d, rows, T)
    mod['WORKERS'] = workers
    t0 = time.monotonic()
    sol, info = mod['best_solid'](a, T, time_limit=cap, target_edges=96, max_runs=5, hint=S)
    out = dict(source=Path(path).name, cap=cap, workers=workers, hint_cells=len(S), wall=round(time.monotonic() - t0, 2),
               solver=info)
    if sol is not None:
        solid = {T.cells[i] for i, v in enumerate(sol) if v}
        links = PL.base.extract_links(a, solid); g = PL.verify(h, links, require_all_pairs=True)
        out.update(cells=len(solid), changed=len(solid ^ S), V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'],
                   all_pairs=g['all_pairs_adjacent'], face_sizes=sorted(len(c) for c in links.values()))
    print(json.dumps(out, default=str), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], float(sys.argv[2]), int(sys.argv[3]))
