"""Review-session check (2026-12-10): free-cell discovery on the P1/P2 arrangements with the repository's CP-SAT model,
face connectivity lazy (no-good cuts on invalid solids) instead of the eager flow. Usage:
lazy.py P.json EDGES MODE(eq|le) CAP WORKERS [connect]"""
import json, sys, time
from pathlib import Path

REPO = Path('/Users/a.konyaev/src/my/polyhedrons/research/12-faced-polyhedron')
CHK = REPO / 'experiments/E-261209-01-genus-reduction-patches'
sys.path.insert(0, str(CHK))
import planted as PL                                    # noqa: E402  (exact import and planted selection helpers; identical to the 12-09 review copy apart from REPO and main's return)

src = (REPO / 'code/solid_cpsat.py').read_text()
reps = [
    ("        connected_faces(model, bf, T.fplane, list(T.FX) + list(T.FY))\n",
     "        if CONNECT:\n            connected_faces(model, bf, T.fplane, list(T.FX) + list(T.FY))\n"),
    ("        model.Add(runs >= target_edges if edges_at_least else runs == target_edges)\n",
     "        model.Add(runs <= target_edges) if LE else model.Add(runs == target_edges)\n"),
    ("        if target_edges is not None or not require_one_face or (f == 0 and dsk == 0) or cuts >= max_cuts:\n",
     "        if (target_edges is not None and ((f == 0 and dsk == 0 and diag == 0 and badv == 0) or cuts >= max_cuts)) or (target_edges is None and (not require_one_face or (f == 0 and dsk == 0) or cuts >= max_cuts)):\n"),
    ("solver.parameters.num_workers = 1", "solver.parameters.num_workers = WORKERS"),
]
for a, b in reps:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
mod = {'__file__': str(REPO / 'code/solid_cpsat.py'), '__name__': 'solid_lazy', 'CONNECT': False, 'LE': False, 'WORKERS': 1}
exec(compile(src, 'solid_lazy', 'exec'), mod)


def main(path, edges, mode, cap, workers, connect):
    d = json.loads(Path(path).read_text())
    from fractions import Fraction as Fr
    rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
    a = PL.base.arrangement(rows); T = PL.Tables(a); h = PL.base.integer_planes(rows)
    mod.update(CONNECT=connect, LE=(mode == 'le'), WORKERS=workers)
    t0 = time.monotonic()
    sol, info = mod['best_solid'](a, T, time_limit=cap, target_edges=edges, max_runs=5, max_cuts=100000)
    out = dict(source=Path(path).name, edges=edges, mode=mode, cap=cap, workers=workers, connect=connect,
               wall=round(time.monotonic() - t0, 2), solver=info)
    if sol is not None:
        solid = {T.cells[i] for i, v in enumerate(sol) if v}
        links = PL.base.extract_links(a, solid); g = PL.verify(h, links, require_all_pairs=True)
        out.update(cells=len(solid), V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'], all_pairs=g['all_pairs_adjacent'],
                   face_sizes=sorted(len(c) for c in links.values()))
    print(json.dumps(out, default=str), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), len(sys.argv) > 6)
