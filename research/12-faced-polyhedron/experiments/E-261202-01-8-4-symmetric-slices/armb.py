"""E-261202-01 arm B (PLAN.md): the frozen cell model of E-261112-01 (stage_a.run_unit -> code/solid_cpsat.best_solid
with target_edges=E, edges_at_least=True, max_runs=3: all 28 pairs, connected disk faces; every SOLID checked by the
exact verifier in the worker) on Roest-Vigh's and Mizhaev's planes and the four SOLID cells of E-261113-03.
Kept apart from slice84.py: E-261113-03's census.py and pilot modules clash with E-261103-01's by name.

  armb.py [--edges E] [--cap S]   -> results/armB/armb_E<E>.jsonl (E = 42: the test; E = 36: the control)"""
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = ('roest_vigh', 'mizhaev')


def load():
    spec = importlib.util.spec_from_file_location('cell_census', ROOT / 'experiments/E-261113-03-rung-below-cell-census/census.py')
    cc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cc)
    return cc


def units(edges):
    cc = load()
    out = {f'{n}_E{edges}': dict(planes=cc.cells.source_planes(n), edges_min=edges) for n in SOURCES}
    rows = [json.loads(line) for d in sorted((cc.HERE / 'results').glob('[0-9]*'))
            for line in (d / 'results.jsonl').read_text().splitlines()]
    solid = sorted(r['unit'] for r in rows if r['verdict'] == 'SOLID')
    assert len(solid) == 4, solid
    by = {u['unit']: u for u in cc.load_units()}
    for name in solid:
        out[f'{name}_E{edges}'] = dict(planes=cc.planes_of(by[name]), edges_min=edges)
    return cc.stage_a, out


def run(edges=42, cap=60):
    stage_a, todo = units(edges)
    out = HERE / 'results/armB'
    rows = []
    for name, u in todo.items():
        r = stage_a.run_unit(out / 'raw', name, dict(u, cap=cap))
        g = r.get('geometry', {})
        rows.append(dict(unit=name, edges_min=edges, cap=cap, verdict=r['verdict'], V_E_F_chi=g.get('V_E_F_chi'),
                         all_pairs=g.get('all_pairs_adjacent'), links=r.get('links'), solver=r.get('solver'),
                         **{k: r.get(k) for k in ('wall_seconds', 'cpu_seconds', 'bounded_cells', 'model_sha256',
                                                  'returncode', 'error_tail')}))
        print(name, r['verdict'], g.get('V_E_F_chi'), round(r['wall_seconds'], 1), flush=True)
    out.mkdir(parents=True, exist_ok=True)
    (out / f'armb_E{edges}.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
    return rows


if __name__ == '__main__':
    a = sys.argv[1:]
    run(int(a[a.index('--edges') + 1]) if '--edges' in a else 42, int(a[a.index('--cap') + 1]) if '--cap' in a else 60)
