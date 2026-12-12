"""Review-session check: graded release as one model per level. For each multiplicity-1 pair p of the published solid a
Boolean r_p; if r_p is false every 1-cell of p's single interval must stay an edge; sum r_p <= K; cells free; minimise
edge runs (E <= 96, all 66 pairs, one disk face per plane, eager connectivity, <= 5 runs per pair).
Usage: budget.py P.json CAP WORKERS K1 [K2 ...]"""
import json, sys, time
from fractions import Fraction as Fr
from pathlib import Path
path, cap, workers, Ks = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), [int(k) for k in sys.argv[4:]]
sys.argv = sys.argv[:1]
import lns
PL = lns.PL
src = (PL.REPO / 'code/solid_cpsat.py').read_text()
reps = [
    ("        model.Add(runs >= target_edges if edges_at_least else runs == target_edges)\n",
     "        model.Add(runs <= target_edges)\n        model.Minimize(runs)\n"),
    ("    # runs per pair of planes",
     "    rel = []\n    for js in GROUPS:\n        r = model.NewBoolVar('r')\n        rel.append(r)\n"
     "        for j in js:\n            model.Add(e[j] == 1).OnlyEnforceIf(r.Not())\n"
     "    model.Add(sum(rel) <= KMAX)\n    # runs per pair of planes"),
    ("solver.parameters.num_workers = 1", "solver.parameters.num_workers = WORKERS"),
]
for a_, b_ in reps:
    assert src.count(a_) == 1, a_
    src = src.replace(a_, b_)
mod = {'__file__': str(PL.REPO / 'code/solid_cpsat.py'), '__name__': 'solid_budget', 'WORKERS': workers, 'GROUPS': [], 'KMAX': 0}
exec(compile(src, 'solid_budget', 'exec'), mod)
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
mod['GROUPS'] = [r[0] for p, r in sorted(runs.items()) if len(r) == 1]
for K in Ks:
    mod['KMAX'] = K
    t0 = time.monotonic()
    sol, info = mod['best_solid'](a, T, time_limit=cap, target_edges=96, max_runs=5, hint=S)
    out = dict(source=Path(path).name, singles=len(mod['GROUPS']), K=K, cap=cap, workers=workers,
               wall=round(time.monotonic() - t0, 2), status=info['status'], edge_runs=info.get('edge_runs'))
    if sol is not None:
        solid = {T.cells[i] for i, v in enumerate(sol) if v}
        out['changed'] = len(solid ^ S)
        links = PL.base.extract_links(a, solid); g = PL.verify(h, links, require_all_pairs=True)
        out.update(V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'], all_pairs=g['all_pairs_adjacent'])
        if info.get('edge_runs', 96) < 96:
            out['cells'] = sorted(solid)
    print(json.dumps(out, default=str), flush=True)
