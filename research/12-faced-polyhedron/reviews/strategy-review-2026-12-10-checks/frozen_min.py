"""Review-session check for idea N3: freeze the 4-cell neighbourhoods of the single interval of every multiplicity-1
pair at the published solid, leave the other bounded cells free, and minimise edge runs (E <= 96, all 66 pairs, one disk
face per plane, eager connectivity, <= 5 runs per pair). Usage: frozen_min.py P.json CAP WORKERS"""
import json, sys, time
from fractions import Fraction as Fr
from pathlib import Path
path, cap, workers = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); sys.argv = sys.argv[:1]
import lns
PL = lns.PL
src = (PL.REPO / 'code/solid_cpsat.py').read_text()
reps = [
    ("        model.Add(runs >= target_edges if edges_at_least else runs == target_edges)\n",
     "        model.Add(runs <= target_edges)\n        model.Minimize(runs)\n"),
    ("    model.Add(sum(x) >= 1)\n", "    model.Add(sum(x) >= 1)\n    for i, v in FIX:\n        model.Add(x[i] == v)\n"),
    ("solver.parameters.num_workers = 1", "solver.parameters.num_workers = WORKERS"),
]
for a_, b_ in reps:
    assert src.count(a_) == 1, a_
    src = src.replace(a_, b_)
mod = {'__file__': str(PL.REPO / 'code/solid_cpsat.py'), '__name__': 'solid_frozen', 'WORKERS': workers, 'FIX': []}
exec(compile(src, 'solid_frozen', 'exec'), mod)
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
frozen = set()
for p, r in runs.items():
    if len(r) == 1:
        for j in r[0]:
            frozen.update(int(c) for c in T.C4[j] if int(c) >= 0)
mod['FIX'] = [(i, x[i]) for i in sorted(frozen)]
t0 = time.monotonic()
sol, info = mod['best_solid'](a, T, time_limit=cap, target_edges=96, max_runs=5, hint=S)
out = dict(source=Path(path).name, cap=cap, workers=workers, frozen=len(frozen), free=len(T.cells) - len(frozen),
           wall=round(time.monotonic() - t0, 2), solver=info)
if sol is not None:
    solid = {T.cells[i] for i, v in enumerate(sol) if v}
    links = PL.base.extract_links(a, solid); g = PL.verify(h, links, require_all_pairs=True)
    out.update(cells=len(solid), changed=len(solid ^ S), V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'],
               all_pairs=g['all_pairs_adjacent'])
print(json.dumps(out, default=str), flush=True)
