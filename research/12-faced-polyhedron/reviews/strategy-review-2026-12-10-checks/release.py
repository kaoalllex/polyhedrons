"""Review-session check: graded release. Every 1-cell of the single interval of each multiplicity-1 pair must stay an
edge, except for the pairs in one released set of size K; cells free; minimise edge runs (E <= 96, all 66 pairs, one
disk face per plane, eager connectivity, <= 5 runs per pair). One JSON line per released set.
Usage: release.py P.json K CAP WORKERS"""
import itertools, json, sys, time
from fractions import Fraction as Fr
from pathlib import Path
path, K, cap, workers = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); sys.argv = sys.argv[:1]
import lns
PL = lns.PL
src = (PL.REPO / 'code/solid_cpsat.py').read_text()
reps = [
    ("        model.Add(runs >= target_edges if edges_at_least else runs == target_edges)\n",
     "        model.Add(runs <= target_edges)\n        model.Minimize(runs)\n"),
    ("    # runs per pair of planes", "    for j in EJ:\n        model.Add(e[j] == 1)\n    # runs per pair of planes"),
    ("solver.parameters.num_workers = 1", "solver.parameters.num_workers = WORKERS"),
]
for a_, b_ in reps:
    assert src.count(a_) == 1, a_
    src = src.replace(a_, b_)
mod = {'__file__': str(PL.REPO / 'code/solid_cpsat.py'), '__name__': 'solid_release', 'WORKERS': workers, 'EJ': []}
exec(compile(src, 'solid_release', 'exec'), mod)
d = json.loads(Path(path).read_text())
rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
a = PL.base.arrangement(rows); T = PL.Tables(a); h = PL.base.integer_planes(rows)
S = lns.planted(d, rows, T)
x = [1 if k in S else 0 for k in T.cells]
lit = lambda c: x[c] if c >= 0 else 0
runs, prev = {}, {}
for j in range(T.C4.shape[0]):
    p = int(T.PAIR[j]); e = sum(lit(int(c)) for c in T.C4[j]) % 2
    if e and not prev.get(p, 0):
        runs.setdefault(p, []).append([])
    if e:
        runs[p][-1].append(j)
    prev[p] = e
single = sorted(p for p, r in runs.items() if len(r) == 1)
t_all = time.monotonic()
for rel in itertools.combinations(single, K):
    mod['EJ'] = [j for p in single if p not in rel for j in runs[p][0]]
    t0 = time.monotonic()
    sol, info = mod['best_solid'](a, T, time_limit=cap, target_edges=96, max_runs=5, hint=S)
    out = dict(source=Path(path).name, released=rel, wall=round(time.monotonic() - t0, 2), status=info['status'],
               edge_runs=info.get('edge_runs'))
    if sol is not None:
        solid = {T.cells[i] for i, v in enumerate(sol) if v}
        out['changed'] = len(solid ^ S)
        if info.get('edge_runs', 96) < 96:
            links = PL.base.extract_links(a, solid); g = PL.verify(h, links, require_all_pairs=True)
            out.update(V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'], all_pairs=g['all_pairs_adjacent'],
                       cells=sorted(solid))
    print(json.dumps(out, default=str), flush=True)
print(json.dumps(dict(done=True, units=len(list(itertools.combinations(single, K))), wall=round(time.monotonic() - t_all, 1))), flush=True)
