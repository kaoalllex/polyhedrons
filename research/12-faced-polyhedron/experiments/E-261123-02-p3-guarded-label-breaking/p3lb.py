"""E-261123-02: P3 (E-261116-07 `p3.py`, imported unchanged) with guarded face-label symmetry breaking (I-261123-01).

Key of a labelling: the upper-triangle word of the pair-multiplicity matrix m (row-major); with vertex_word also the
vertex word v over the sorted triples (off since amendment 1). Constraints: face sizes non-increasing in the label; for each adjacent
position a with size_a == size_{a+1} (the guard): key <=lex the key after swapping labels a and a+1. In the formula
m_jk = (ends on line L_jk) / 2 and v_t = end bit of the first line at P_t (every ALLOWED pattern has 0 or 3 ends).
The pure-Python predicate `survives` is written independently of the CP-SAT encoding `breaking`.
Usage: p3lb.py controls OUT | p3lb.py shard RUNG SHARD SHARDS OUT (RUNG 8_30 or 9_39) | p3lb.py summary RESULTS
"""
import argparse
import importlib.util
import itertools
import json
import os
from pathlib import Path
import random
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P3_PATH = ROOT / 'experiments/E-261116-07-census-free-s1-ladder/p3.py'
if 'p3' not in sys.modules:
    _spec = importlib.util.spec_from_file_location('p3', P3_PATH)
    sys.modules['p3'] = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(sys.modules['p3'])
p3 = sys.modules['p3']
from ortools.sat.python import cp_model  # noqa: E402
from omsat import chirotope_from_planes  # noqa: E402

STAGE_A = ROOT / 'experiments/E-261117-04-equivelar-price-pilot/maps/stageA.json'
CENSUS_8_2 = ROOT / 'experiments/E-261123-01-full-8-3-classification/results/census_8_2/admissible_8_2.json'
FIXTURES_9 = ROOT / 'experiments/E-261123-01-full-8-3-classification/fixtures'
RECORD_51 = '3a9473fb2027279ce6a470c3b22f53c9735dd28b24004d0a68e37b4c4263a211'
VERTEX_WORD = False   # amendment 1: the M + V key failed the unpinned (7, 21) control; the key is the M word


# ----------------------------------------------------------------------------- pure-Python side

def mult(links, F):
    M = [[0] * F for _ in range(F)]
    for i in range(F):
        for j in links[i]:
            M[i][j] += 1
    return M


def verts(links, F):
    V = set()
    for i in range(F):
        c = list(links[i])
        for a, b in zip(c, c[1:] + c[:1]):
            V.add(tuple(sorted((i, a, b))))
    return V


def key(M, V, p, vertex_word=VERTEX_WORD):
    """Key of the labelling p (new label a = old face p[a])."""
    F = len(p)
    w = [M[p[a]][p[b]] for a, b in itertools.combinations(range(F), 2)]
    if vertex_word:
        w += [int(tuple(sorted((p[a], p[b], p[c]))) in V) for a, b, c in itertools.combinations(range(F), 3)]
    return w


def survives(M, V, p, guarded=True, vertex_word=VERTEX_WORD):
    F = len(p)
    size = [sum(M[x]) for x in p]
    if any(size[a] < size[a + 1] for a in range(F - 1)):
        return False
    k = key(M, V, p, vertex_word)
    for a in range(F - 1):
        if guarded and size[a] != size[a + 1]:
            continue
        q = list(p); q[a], q[a + 1] = q[a + 1], q[a]
        if key(M, V, q, vertex_word) < k:
            return False
    return True


def sorted_labellings(M):
    s = [sum(r) for r in M]
    blocks = [[i for i in range(len(M)) if s[i] == g] for g in sorted(set(s), reverse=True)]
    for parts in itertools.product(*[itertools.permutations(b) for b in blocks]):
        yield [x for b in parts for x in b]


def canonical(links, F):
    """The size-sorted labelling with the minimum key (it survives every guarded comparison: PLAN, PROVED-1)."""
    M, V = mult(links, F), verts(links, F)
    return min(sorted_labellings(M), key=lambda p: key(M, V, p))


def relabel(planes, links, p):
    inv = {old: new for new, old in enumerate(p)}
    return [list(planes[old]) for old in p], {new: [inv[x] for x in links[old]] for new, old in enumerate(p)}


# ----------------------------------------------------------------------------- CP-SAT side

def lex_leq(model, xs, ys, guard):
    """guard -> xs <=lex ys. e is 'prefix equal so far', exact: e_{k+1} <-> e_k and x_k == y_k."""
    e = guard
    for x, y in zip(xs, ys):
        model.Add(x <= y).OnlyEnforceIf(e)
        d = model.NewBoolVar('')
        model.Add(x == y).OnlyEnforceIf(d)
        model.Add(x != y).OnlyEnforceIf(d.Not())
        nxt = model.NewBoolVar('')
        model.AddBoolAnd([e, d]).OnlyEnforceIf(nxt)
        model.AddBoolOr([e.Not(), d.Not(), nxt])
        e = nxt


def breaking(model, m, v, F, vertex_word=VERTEX_WORD):
    """Size order and guarded adjacent-swap lex constraints on m[(a, b)] (a < b) and v[(a, b, c)] (sorted)."""
    pair = lambda a, b: m[(a, b) if a < b else (b, a)]
    size = [sum(pair(a, b) for b in range(F) if b != a) for a in range(F)]
    positions = [('m', t) for t in itertools.combinations(range(F), 2)]
    if vertex_word:
        positions += [('v', t) for t in itertools.combinations(range(F), 3)]
    var = lambda kind, t: m[tuple(sorted(t))] if kind == 'm' else v[tuple(sorted(t))]
    for a in range(F - 1):
        model.Add(size[a] >= size[a + 1])
        g = model.NewBoolVar('guard%d' % a)
        model.Add(size[a] == size[a + 1]).OnlyEnforceIf(g)
        model.Add(size[a] != size[a + 1]).OnlyEnforceIf(g.Not())
        sw = lambda x: a + 1 if x == a else a if x == a + 1 else x
        xs, ys = [], []
        for kind, t in positions:
            x, y = var(kind, t), var(kind, tuple(sw(i) for i in t))
            if x is not y:
                xs.append(x); ys.append(y)
        lex_leq(model, xs, ys, g)


def add_breaking(f, vertex_word=VERTEX_WORD):
    """Multiplicity and vertex variables from the end bits of a p3.Formula, then `breaking`."""
    F, model = f.F, f.model
    f.m = {}
    for j, k in itertools.combinations(range(F), 2):
        ends = [f.end[t, t.index(i)] for i in range(F) if i not in (j, k) for t in [tuple(sorted((j, k, i)))]]
        mv = model.NewIntVar(0, (F - 2) // 2, 'm%d_%d' % (j, k))
        model.Add(2 * mv == sum(ends))
        f.m[j, k] = mv
    f.v = {t: f.end[t, 0] for t in f.triples}
    breaking(model, f.m, f.v, F, vertex_word)
    return f


def solve(f, seconds, seed=0, workers=1):
    """p3.Formula.solve plus the values of m and v (when add_breaking was applied)."""
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.num_workers = workers
    solver.parameters.random_seed = seed
    t0 = time.monotonic()
    st = solver.Solve(f.model)
    out = dict(status=solver.StatusName(st), seconds=round(time.monotonic() - t0, 3))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out['chi'] = {S: 1 if solver.Value(f.p[S]) else -1 for S in f.quads}
        out['cells'] = [T for T in range(1 << f.F) if solver.Value(f.x[T])]
        if hasattr(f, 'm'):
            out['m'] = {k: solver.Value(x) for k, x in f.m.items()}
            out['v'] = sorted(t for t, x in f.v.items() if solver.Value(x))
    return out


def encoding_agrees(M, V, p, vertex_word=VERTEX_WORD):
    """CP-SAT feasibility of `breaking` with m, v fixed to the labelling p (constants)."""
    F = len(p)
    model = cp_model.CpModel()
    m = {(a, b): model.NewConstant(M[p[a]][p[b]]) for a, b in itertools.combinations(range(F), 2)}
    v = {t: model.NewConstant(int(tuple(sorted(p[i] for i in t)) in V)) for t in itertools.combinations(range(F), 3)}
    breaking(model, m, v, F, vertex_word)
    solver = cp_model.CpSolver(); solver.parameters.num_workers = 1
    return (solver.Solve(model) in (cp_model.OPTIMAL, cp_model.FEASIBLE)) == survives(M, V, p, vertex_word=vertex_word)


# ----------------------------------------------------------------------------- controls

def maps_for_counts():
    stage_a = json.loads(STAGE_A.read_text())['maps']
    rec51 = next(r for r in stage_a if r['canonical_sha256'] == RECORD_51)
    out = [('record_51', rec51['links'])]
    out += [('known_' + r['known'], r['links']) for r in stage_a if r.get('known')]
    out += [('census_8_2_%d' % i, r['links']) for i, r in enumerate(json.loads(CENSUS_8_2.read_text())['maps'])]
    return [(n, [list(l[str(i)] if isinstance(l, dict) else l[i]) for i in range(len(l))]) for n, l in out]


def combinatorial(seed=2611230201, n_random=200):
    rng = random.Random(seed)
    rows = []
    for name, links in maps_for_counts():
        F = len(links); M, V = mult(links, F), verts(links, F)
        L = list(sorted_labellings(M))
        surv = [p for p in L if survives(M, V, p)]
        row = dict(name=name, F=F, sizes=[sum(r) for r in M], size_sorted=len(L), survivors=len(surv),
                   survivors_m_only=sum(survives(M, V, p, vertex_word=False) for p in L),
                   survivors_m_v=sum(survives(M, V, p, vertex_word=True) for p in L),
                   survivors_m_only_unguarded=sum(survives(M, V, p, guarded=False, vertex_word=False) for p in L))
        sample = surv + [rng.sample(range(F), F) for _ in range(n_random)] + rng.sample(L, min(n_random, len(L)))
        row['encoding_checked'] = len(sample)
        row['encoding_mismatches'] = sum(not encoding_agrees(M, V, p) for p in sample)
        rows.append(row)
    return rows


def pinned(name, planes, links, F, E, all_pairs, p, breaking_on, cap=120):
    """Relabel by p, gauge and mirror (p3.gauged), pin chi and its cube; solve; check m, v and the realization."""
    from ladder_exact import verify
    h, L = relabel(planes, links, p)
    h, c = p3.gauged(h)
    f = p3.Formula(F, edges=E, all_pairs=all_pairs, chi=chirotope_from_planes(h), cube=p3.cube(F, c))
    if breaking_on:
        add_breaking(f)
    r = solve(f, cap)
    rec = dict(name=name, labelling=list(p), cube=c, breaking=breaking_on, status=r['status'], seconds=r['seconds'],
               survives=survives(mult(L, F), verts(L, F), list(range(F))))
    if 'cells' in r:
        M, V = mult(L, F), verts(L, F)
        if 'm' in r:
            rec['m_matches'] = all(r['m'][a, b] == M[a][b] for a, b in r['m'])
            rec['v_matches'] = set(map(tuple, r['v'])) == V
        d = p3.decode(r['chi'], r['cells'], F)
        rec['decode_ok'] = d['ok']
        if d['ok']:
            g = verify(h, d['links'], require_all_pairs=all_pairs)
            rec.update(EMBEDDED=bool(g.get('EMBEDDED')), V_E_F_chi=list(g['V_E_F_chi']))
    return rec


def first_failing(links, F, rng, size_sorted):
    """A labelling that fails the predicate: size-sorted (a guarded comparison fails) or not size-sorted."""
    M, V = mult(links, F), verts(links, F)
    pool = list(sorted_labellings(M)) if size_sorted else [rng.sample(range(F), F) for _ in range(2000)]
    rng.shuffle(pool)
    for p in pool:
        sizes = [sum(M[x]) for x in p]
        is_sorted = all(sizes[a] >= sizes[a + 1] for a in range(F - 1))
        if is_sorted == size_sorted and not survives(M, V, p):
            return list(p)
    return None


def pinned_units():
    p05 = p3.load('E-261103-05-s5-symmetric-solid-first', 'pilot05')
    rng = random.Random(2611230202)
    units = []
    for name, h, links in p05.fixtures():
        links = {int(k): v for k, v in (links.items() if isinstance(links, dict) else enumerate(links))}
        can = canonical(links, 8)
        bad = first_failing(links, 8, rng, size_sorted=True)
        units += [(name + '_canonical', h, links, 8, 36, True, can, True),
                  (name + '_failing_sorted', h, links, 8, 36, True, bad, True),
                  (name + '_failing_sorted_no_breaking', h, links, 8, 36, True, bad, False)]
    for name in ('roest_vigh_9', 'mizhaev_9'):
        d = json.loads((FIXTURES_9 / (name + '.json')).read_text())
        links = {int(k): v for k, v in d['links'].items()}
        can = canonical(links, 9)
        bad = first_failing(links, 9, rng, size_sorted=False)
        units += [(name + '_canonical', d['planes'], links, 9, 39, False, can, True),
                  (name + '_unsorted', d['planes'], links, 9, 39, False, bad, True),
                  (name + '_unsorted_no_breaking', d['planes'], links, 9, 39, False, bad, False)]
    return units


def _pinned(args):
    return pinned(*args)


def controls(out):
    import multiprocessing as mp
    out.mkdir(parents=True, exist_ok=False)
    man = p3.manifest_base(); t0 = time.monotonic()
    rep = dict(PASS=False, checks={})
    comb = combinatorial()
    p3.dump(out / 'combinatorial.json', comb)
    by = {r['name']: r for r in comb}
    r51 = by['record_51']
    rep['checks']['check_B_record_51'] = dict(size_sorted=r51['size_sorted'], m_only_guarded=r51['survivors_m_only'],
                                             m_only_unguarded=r51['survivors_m_only_unguarded'],
                                             PASS=(r51['size_sorted'], r51['survivors_m_only'],
                                                   r51['survivors_m_only_unguarded']) == (96, 4, 0))
    rep['checks']['encoding_agrees'] = dict(checked=sum(r['encoding_checked'] for r in comb),
                                           mismatches=sum(r['encoding_mismatches'] for r in comb),
                                           every_map_has_survivor=all(r['survivors'] > 0 for r in comb))
    rep['checks']['survivors'] = {r['name']: r['survivors'] for r in comb}
    with mp.Pool(int(os.environ.get('WORKERS', '8'))) as pool:
        rows = pool.map(_pinned, pinned_units(), chunksize=1)
    p3.dump(out / 'pinned.json', rows)
    pin = {}
    for r in rows:
        n = r['name']
        if n.endswith('_canonical'):
            want = [26, 39, 9, -4] if '_9_' in n else [24, 36, 8, -4]
            ok = (r['status'] == 'OPTIMAL' and r['survives'] and r.get('m_matches') and r.get('v_matches')
                  and r.get('EMBEDDED') and r.get('V_E_F_chi') == want)
        elif n.endswith('_no_breaking'):
            ok = r['status'] == 'OPTIMAL' and r.get('EMBEDDED')
        else:
            ok = r['status'] == 'INFEASIBLE' and not r['survives']
        pin[n] = dict(status=r['status'], PASS=bool(ok))
    rep['checks']['pinned'] = pin
    f = add_breaking(p3.Formula(7, edges=21))
    r = solve(f, float(os.environ.get('L1_CAP', '1200')))
    l1 = dict(status=r['status'], seconds=r['seconds'])
    if 'cells' in r:
        d = p3.decode(r['chi'], r['cells'], 7)
        l1.update(gp_ok=p3.gp_ok(r['chi'], 8), decode_ok=d['ok'],
                  k7=bool(d['ok'] and all(sorted(c) == [k for k in range(7) if k != i] for i, c in d['links'].items())))
        p3.dump(out / 'L1_model.json', dict(l1, chi=p3.chi_json(r['chi']), cells=r['cells'], links=d.get('links')))
    rep['checks']['L1_7_21'] = l1
    c = rep['checks']
    rep['PASS'] = bool(c['check_B_record_51']['PASS'] and c['encoding_agrees']['mismatches'] == 0
                       and c['encoding_agrees']['every_map_has_survivor'] and all(v['PASS'] for v in pin.values())
                       and l1['status'] == 'OPTIMAL' and l1.get('gp_ok') and l1.get('k7'))
    p3.dump(out / 'controls.json', rep)
    man.update(wall_seconds=round(time.monotonic() - t0, 1),
               outputs_sha256={q.name: p3.sha(q) for q in out.iterdir()},
               sources_sha256={str(q.relative_to(ROOT)): p3.sha(q) for q in (Path(__file__).resolve(), P3_PATH, STAGE_A,
                                                                               CENSUS_8_2)})
    p3.dump(out / 'manifest.json', man)
    print(json.dumps(rep, indent=1, default=str))


# ----------------------------------------------------------------------------- rungs

CAP = {'8_30': 225, '9_39': 450}


def units(rung):
    F, E = map(int, rung.split('_'))
    return [dict(id='%s_c%02d' % (rung, c), F=F, E=E, cube=c, cap=CAP[rung]) for c in range(16)]


def run_unit(u, out):
    if os.environ.get('P3_CAP'):                    # pilot: every unit cut to this cap
        u = dict(u, cap=min(u['cap'], float(os.environ['P3_CAP'])))
    t0 = time.monotonic()
    f = add_breaking(p3.Formula(u['F'], edges=u['E'], cube=p3.cube(u['F'], u['cube'])))
    build = round(time.monotonic() - t0, 2)
    r = solve(f, max(1.0, u['cap'] - (time.monotonic() - t0)))
    rec = dict(u, build_seconds=build, constraints=len(f.model.Proto().constraints), status=r['status'],
               solve_seconds=r['seconds'])
    if 'cells' in r:
        d = p3.decode(r['chi'], r['cells'], u['F'])
        model = dict(chi=p3.chi_json(r['chi']), cells=r['cells'], m={'%d,%d' % k: x for k, x in r['m'].items()},
                     v=r['v'], gp_ok=p3.gp_ok(r['chi'], u['F'] + 1), decode_ok=d['ok'], decode_reason=d['reason'],
                     links=d.get('links'))
        p3.dump(out / (u['id'] + '.model.json'), model)
        rec['model'] = {k: model[k] for k in ('gp_ok', 'decode_ok', 'decode_reason')}
    rec['wall_seconds'] = round(time.monotonic() - t0, 1)
    return rec


def shard(rung, s, n, out):
    out.mkdir(parents=True, exist_ok=True)
    done = set()
    for q in out.parent.glob('*/results.jsonl'):
        done |= {json.loads(line)['id'] for line in q.read_text().splitlines() if line.strip()}
    man = p3.manifest_base(); man.update(rung=rung, shard=s, shards=n, p3_sha256=p3.sha(P3_PATH))
    p3.dump(out / ('manifest-%d.json' % int(time.time())), man)
    for i, u in enumerate(units(rung)):
        if i % n != s or u['id'] in done:
            continue
        if (out.parent / 'stop.requested').exists():
            break
        rec = run_unit(u, out)
        with (out / 'results.jsonl').open('a') as fh:
            fh.write(json.dumps(rec, default=str) + '\n')


def summary(results):
    rows = [json.loads(line) for q in sorted(Path(results).glob('*/results.jsonl')) for line in q.read_text().splitlines()
            if line.strip()]
    rep = dict(units=len(rows), status={s: sum(r['status'] == s for r in rows) for s in sorted({r['status'] for r in rows})},
               core_seconds=round(sum(r['wall_seconds'] for r in rows), 1),
               max_build_seconds=max((r['build_seconds'] for r in rows), default=None),
               decided=sorted((r['id'], r['solve_seconds']) for r in rows if r['status'] == 'INFEASIBLE'),
               models=[r['id'] for r in rows if 'model' in r])
    print(json.dumps(rep, indent=1))
    return rep


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['controls', 'shard', 'summary'])
    ap.add_argument('rest', nargs='*')
    a = ap.parse_args()
    if a.mode == 'controls':
        controls(Path(a.rest[0]))
    elif a.mode == 'shard':
        shard(a.rest[0], int(a.rest[1]), int(a.rest[2]), Path(a.rest[3]))
    else:
        summary(a.rest[0])
