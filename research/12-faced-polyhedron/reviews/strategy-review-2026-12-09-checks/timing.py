"""Review-session measurement (cross-review 2026-12-09), not a registered control.
Unaided discovery of all-pairs E = 96 solids on a parent arrangement with the repository's CP-SAT cell model
(code/solid_cpsat.best_solid, source unchanged except that solutions are enumerated by no-good cuts instead of
returned), exact line orders from E-261103-05 pilot.arrangement, exact verification of every solid.
Usage: timing.py P.json MAX_RUNS CAP OUT.json"""
import json, sys, time, itertools
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path('/Users/a.konyaev/src/my/polyhedrons/research/12-faced-polyhedron')
sys.path.insert(0, str(REPO / 'code'))
sys.path.insert(0, str(REPO / 'experiments/E-261103-05-s5-symmetric-solid-first'))
import pilot as base                                   # noqa: E402
from solid_fast import Tables                          # noqa: E402
from ladder_exact import verify                        # noqa: E402

src = (REPO / 'code/solid_cpsat.py').read_text()
anchor = "        if target_edges is not None or not require_one_face or (f == 0 and dsk == 0) or cuts >= max_cuts:\n"
assert src.count(anchor) == 1
patch = ("        if target_edges is not None and ENUM is not None:\n"
         "            info['valid'] = bool(f == 0 and dsk == 0 and diag == 0 and badv == 0)\n"
         "            ENUM.append((inS.copy(), dict(info)))\n"
         "            model.AddBoolOr([x[i].Not() if inS[i] else x[i] for i in range(nc)])\n"
         "            cuts += 1\n"
         "            continue\n")
mod = {'__file__': str(REPO / 'code/solid_cpsat.py'), '__name__': 'solid_enum', 'ENUM': None}
exec(compile(src.replace(anchor, patch + anchor), 'solid_enum', 'exec'), mod)


def main(path, max_runs, cap, out):
    d = json.loads(Path(path).read_text())
    rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
    t0 = time.monotonic(); a = base.arrangement(rows); t1 = time.monotonic(); T = Tables(a); t2 = time.monotonic()
    h = base.integer_planes(rows)
    mod['ENUM'] = sols = []
    t3 = time.monotonic()
    r = mod['best_solid'](a, T, time_limit=cap, target_edges=96, edges_at_least=False, max_runs=max_runs)
    t4 = time.monotonic()
    final = r[1] if r is not None else None
    found = []
    for inS, info in sols:
        solid = {T.cells[i] for i, v in enumerate(inS) if v}
        links = base.extract_links(a, solid); g = verify(h, links, require_all_pairs=True)
        mult = {}
        for f, cyc in links.items():
            for o in set(cyc):
                if f < o:
                    m = cyc.count(o); mult[m] = mult.get(m, 0) + 1
        found.append(dict(seconds=info['seconds'], valid=info['valid'], cells=len(solid), V_E_F_chi=g['V_E_F_chi'],
                          EMBEDDED=g['EMBEDDED'], all_pairs=g['all_pairs_adjacent'],
                          face_sizes=sorted(len(c) for c in links.values()), mult_hist=dict(sorted(mult.items()))))
    res = dict(source=path, max_runs=max_runs, cap=cap, bounded_cells=len(T.cells),
               t_arrangement=round(t1 - t0, 2), t_tables=round(t2 - t1, 2), t_model_and_solve=round(t4 - t3, 2),
               final_status=final, n_solutions=len(found), solutions=found)
    Path(out).write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: v for k, v in res.items() if k != 'solutions'}, default=str))
    for s in found:
        print(s)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
