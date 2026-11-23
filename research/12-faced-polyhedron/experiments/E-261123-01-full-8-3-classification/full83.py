"""E-261123-01: the full cubic (8, 3) census and the plain pass (PLAN.md).

  full83.py step0                    the two truncated-solid fixtures (fixtures/*_9.json): built file checks, the
                                     unpinned plain formula at 10 elements, the bridge -> results/step0/summary.json
  full83.py census F G [--retry] [--budget CORE_S] [--wall S] [--workers W]
                                     the input-slice units of census.extra_graphs(F, k) not yet run (with --retry: one
                                     unit per input left incomplete), W at a time -> results/census_F_G/u/, run.jsonl
  full83.py merge F G [--prune]      the units -> census.json (per-input completion, strata, controls) and
                                     admissible_F_G.json; --prune deletes the per-unit records once all controls pass
  full83.py build [--check]          the formula records of every admissible class not matched to a stage-A record;
                                     chunk 0 (stratified by extra-edge degree sequence) -> maps/c0.json, queue_c0.json
  full83.py price RESULTS...         the rest's projected core-s and wall from chunk 0's results -> stdout (JSON)
  full83.py split K [--check]        the rest in K chunks -> maps/c1..cK.json, queue_c1..cK.json, chunks.json
  full83.py followup RESULTS...      queue_retry.json (TIMEOUT units, cap 600 s), queue_models.json (SAT units not
                                     realized, seeds 1-30)
  full83.py summary RESULTS...       coverage of every admissible class, statuses per stratum, controls -> stdout
  full83.py table RESULTS            the lean per-unit table units.tsv and the hashes of the shard files (units.json)

Census coverage: census.run on all of census.extra_graphs(8, 8) (E-261103-01, PROVED-1); formulas: the plain sub-map
formula of tranche.submap_formula, 9 elements, the code's orientation, kissat seed 0, through run.sh (run_b.sh)."""
from collections import Counter, defaultdict
from fractions import Fraction
import functools
import hashlib
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys
import time

os.environ.setdefault('NO_PROOF', '1')  # pilot reads it at import: every UNSAT is UNSAT-SOLVER
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P6 = ROOT / 'experiments/E-261117-04-equivelar-price-pilot'
sys.path.insert(0, str(P6))
import p6  # noqa: E402  (stageb, pilot, control_rost_vigh, omsat on sys.path)
import tranche  # noqa: E402
sys.path.insert(0, str(ROOT / 'verification'))
import verify_candidate  # noqa: E402

B, S, pilot = p6.B, p6.S, p6.pilot
KISSAT = Path.home() / 'bin/kissat'
MZ = ROOT / 'experiments/E-261107-01-s5-nine-plane-solid-first-pilot/results/0/mizhaev_E36.output.candidate.json'
CUTS = {'roest_vigh': ([7, 14, 21, -57], [2, 6, 3]), 'mizhaev': ([1, 2, 3, -1113], [3, 2, 0])}
STEP0_VEFC, STEP0_PAIRS = (26, 39, 9, -4), dict(single=23, double=8, absent=5)

UNITS = {(8, 3): 60, (8, 2): 3}
UNIT_SECONDS, RETRY_SECONDS, WORKERS, CENSUS_BUDGET = 600, 1800, 10, 4 * 3600
STAGE_A_MAPS, STAGE_A_RESULTS = P6 / 'maps/stageA.json', P6 / 'results/stageA'
REF_8_2 = ROOT / 'experiments/E-261103-01-s5-map-census/results/maps_8_2.json'
CHUNK0_SEED, CHUNK0_SIZE, CHUNK0_MIN, CONSISTENCY = 2611230101, 2000, 5, 20
SHARDS, SOLVER_CAP, CHECKER_CAP, RETRY_CAP, MODEL_SEEDS = 10, 60, 360, 600, range(1, 31)
PRICE_MARGIN, LAB_WALL_S = 1.5, 50 * 60


# ---------------------------------------------------------------- step 0: the 10-element truncated-solid fixtures

def source(name):
    if name == 'roest_vigh':
        H, links = p6.control_rost_vigh.build()
        return H, [links[i] for i in range(8)]
    d = json.loads(MZ.read_text())
    return d['planes'], [d['links'][str(i)] for i in range(8)]


def point(planes, faces):
    """The common point of three planes (a x + b y + c z + d = 0), exact."""
    M = [[Fraction(x) for x in planes[f][:3]] for f in faces]
    rhs = [-Fraction(planes[f][3]) for f in faces]

    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    D = det(M)
    return tuple(det([[rhs[r] if c == j else M[r][c] for c in range(3)] for r in range(3)]) / D for j in range(3))


def corners(planes, links):
    """Every corner of every face: (face, its two neighbours there) -> the exact vertex."""
    return {(x, link[j], link[(j + 1) % len(link)]): point(planes, (x, link[j], link[(j + 1) % len(link)]))
            for x, link in enumerate(links) for j in range(len(link))}


def truncate(planes, links, cut, link8):
    """Cut off the one vertex on the positive side of `cut`: face 8 with link `link8`, and on each face of link8 the
    label 8 inserted between the other two at that corner (they are consecutive there exactly once)."""
    side = {v: sum(Fraction(a) * x for a, x in zip(cut, v + (1,))) for v in corners(planes, links).values()}
    above = [v for v, s in side.items() if s > 0]
    if len(above) != 1 or any(s == 0 for s in side.values()):
        raise ValueError('the cut must separate exactly one vertex and pass through none')
    if set(f for k, v in corners(planes, links).items() if v == above[0] for f in k) != set(link8):
        raise ValueError('the separated vertex is not the corner of the faces of link8')
    out = [list(link) for link in links]
    for i, x in enumerate(link8):
        others = {link8[i - 1], link8[(i + 1) % 3]}
        L = out[x]
        at = [j for j in range(len(L)) if {L[j], L[(j + 1) % len(L)]} == others]
        if len(at) != 1:
            raise ValueError(f'face {x}: the corner of {sorted(others)} is not unique')
        L.insert(at[0] + 1, 8)
    return [list(p) for p in planes] + [list(cut)], out + [list(link8)]


def pair_counts(links):
    m = Counter()
    for v, link in enumerate(links):
        for w in link:
            if v < w:
                m[v, w] += 1
    n = len(links)
    return dict(single=sum(c == 1 for c in m.values()), double=sum(c == 2 for c in m.values()),
                absent=n * (n - 1) // 2 - len(m))


def bare(path):
    rep = verify_candidate.verify_file(str(path))[0]
    return dict(EMBEDDED=bool(rep['EMBEDDED']), PASS=rep['PASS'], V_E_F_chi=list(rep.get('V_E_F_chi', ())),
                all_pairs_adjacent=bool(rep.get('all_pairs_adjacent')))


def step0():
    out = HERE / 'results/step0'
    out.mkdir(parents=True, exist_ok=True)
    (HERE / 'fixtures').mkdir(exist_ok=True)
    pilot.CADICAL, pilot.SOLVER_OPTS = str(KISSAT), []
    report, ok = {}, True
    for name, (cut, link8) in CUTS.items():
        planes, links = truncate(*source(name), cut, link8)
        fixture = HERE / 'fixtures' / f'{name}_9.json'
        pilot.dump(fixture, dict(planes=planes, links={str(i): v for i, v in enumerate(links)},
                                 note=f'E-261123-01 step 0: {name} (8, 3) solid, one convex vertex cut by {cut}; '
                                      f'face 8 link {link8} (I-261123-02)'))
        L = dict(enumerate(links))
        c = tranche.submap_formula(9, L)
        r = dict(fixture=str(fixture.relative_to(ROOT)), fixture_sha256=pilot.sha(fixture), built=bare(fixture),
                 pairs=pair_counts(links), pinned_violations=p6.violations(planes, L))
        r['solve'] = pilot.solve(c, out, name, SOLVER_CAP)
        if r['solve']['status'] == 'SAT':
            b = tranche.bridge(out, name, c, L, 'all-pairs')
            r['bridge'] = dict(stages={k: v.get('geometry', {}).get('EMBEDDED') for k, v in b['processing'].items()},
                               candidate=b['candidate'], all_pairs_rc=b.get('candidate_verify_rc'),
                               bridged=bare(out / f'{name}.candidate.json') if b['candidate'] else None)
        r['control_pass'] = (r['built']['PASS'] and tuple(r['built']['V_E_F_chi']) == STEP0_VEFC
                             and not r['built']['all_pairs_adjacent'] and r['pairs'] == STEP0_PAIRS
                             and r['pinned_violations'] == 0 and r['solve']['status'] == 'SAT'
                             and r['solve'].get('model_checked') is True)
        bridged = (r.get('bridge') or {}).get('bridged') or {}
        r['bridge_recovered'] = bool(bridged.get('PASS')) and tuple(bridged.get('V_E_F_chi', ())) == STEP0_VEFC
        ok = ok and r['control_pass']
        report[name] = r
    report['step0_pass'] = ok
    pilot.dump(out / 'summary.json', report)
    print(json.dumps(report, indent=1, default=str))
    return report


# ---------------------------------------------------------------- the census in input-slice units

def extra_count(n, g):
    return 3 * (n + 2 * g - 2) - n * (n - 1) // 2


@functools.cache
def inputs(n, g):
    return S.census.extra_graphs(n, extra_count(n, g))


def census_dir(n, g):
    """FULL83_RESULTS (tests) replaces results/; unit subprocesses inherit it."""
    return Path(os.environ.get('FULL83_RESULTS', HERE / 'results')) / f'census_{n}_{g}'


def unit_inputs(n, g, name):
    """Input indices of a unit: slice s<u> holds the indices = u mod UNITS, retry r<i> the one input i."""
    total = len(inputs(n, g))
    if name.startswith('s'):
        return list(range(int(name[1:]), total, UNITS[n, g]))
    return [int(name[1:])]


def unit_dir(n, g, name):
    return census_dir(n, g) / 'u' / name


def input_bits(d):
    """Per input position of a unit: (complete, classes of that input) from progress.txt; absent inputs not run."""
    bits, prev = [], 0
    p = d / 'progress.txt'
    for line in (p.read_text().splitlines() if p.exists() else []):
        if line.startswith('pattern '):
            f = dict(x.split('=') for x in line.split()[2:])
            bits.append((f['complete'] == '1', int(f['classes']) - prev))
            prev = int(f['classes'])
    return bits


def unit_state(d):
    m = d / 'manifest.json'
    if not m.exists():
        return None
    if json.loads(m.read_text()).get('exit_status') != 0:
        return 'error'
    res = next(d.glob('maps_*.json'), None)
    if res is None:
        return 'pruned'
    return 'complete' if json.loads(res.read_text())['complete'] else 'timeout'


def completion(n, g):
    """input index -> True once a slice or a retry unit completed it."""
    done = defaultdict(bool)
    for d in sorted((census_dir(n, g) / 'u').glob('*')):
        for i, (complete, _) in zip(unit_inputs(n, g, d.name), input_bits(d)):
            done[i] |= complete
    return done


def run_unit(n, g, name, seconds):
    graphs = inputs(n, g)
    S.census.run(n, g, seconds, unit_dir(n, g, name), graphs=[graphs[i] for i in unit_inputs(n, g, name)])


def census(n, g, retry=False, budget=CENSUS_BUDGET, wall=50 * 60, workers=WORKERS):
    """As p6.census_b: a unit starts only while the finished units' wall seconds plus one cap per running unit and its
    own cap stay within the core-s budget, its cap fits the wall left, and census_dir/stop.requested is absent."""
    root = census_dir(n, g); (root / 'u').mkdir(parents=True, exist_ok=True)
    cap = RETRY_SECONDS if retry else UNIT_SECONDS
    if retry:
        done = completion(n, g)
        todo = ['r%04d' % i for i in range(len(inputs(n, g))) if not done[i]
                and unit_state(unit_dir(n, g, 'r%04d' % i)) is None]
    else:
        todo = ['s%02d' % u for u in range(UNITS[n, g]) if unit_state(unit_dir(n, g, 's%02d' % u)) is None]

    def used():
        return sum(json.loads(m.read_text()).get('wall_seconds', 0) for m in (root / 'u').glob('*/manifest.json')
                   if json.loads(m.read_text()).get('finished_utc'))
    start, running, stop, errors = time.monotonic(), {}, None, []
    while todo or running:
        for name, proc in list(running.items()):
            if proc.poll() is not None:
                del running[name]
                if proc.returncode:
                    errors.append(name)
        if todo and not stop:
            if errors:
                stop = 'error'
            elif (root / 'stop.requested').exists():
                stop = 'stop.requested'
            elif time.monotonic() - start + cap > wall:
                stop = 'wall'
            elif not running and used() + cap > budget:
                stop = 'budget'
            if stop:
                todo = []
        while todo and len(running) < workers and used() + cap * (len(running) + 1) <= budget:
            name = todo.pop(0)
            running[name] = subprocess.Popen([sys.executable, __file__, 'unit', str(n), str(g), name, str(cap)],
                                             stdout=subprocess.DEVNULL)
        time.sleep(1)
    done = completion(n, g)
    line = dict(n=n, genus=g, retry=retry, unit_cap=cap, budget_core_s=budget, wall_cap_s=wall, workers=workers,
                wall_s=round(time.monotonic() - start, 1), aggregate_core_s=round(used(), 1),
                stop_reason=stop or 'done', errors=errors, inputs=len(inputs(n, g)),
                inputs_incomplete=sum(not done[i] for i in range(len(inputs(n, g)))))
    with (root / 'run.jsonl').open('a') as f:
        f.write(json.dumps(line) + '\n')
    print(json.dumps(line))
    return line


def degree_sequence(rec):
    deg = Counter()
    for a, b, m in rec['extra_edges']:
        deg[a] += m - 1; deg[b] += m - 1
    return ''.join(map(str, sorted((deg[v] for v in range(len(rec['links']))), reverse=True)))


def multigraph_invariant(edges, n):
    """Sorted extra degrees, sorted edge multiplicities and sorted component sizes (edges, vertices) of an extra-edge
    multigraph (endpoint pairs, repeated): an isomorphism invariant, cheaper than graph_code."""
    m = Counter(tuple(sorted(e)) for e in edges)
    deg, comp = Counter(), {}
    for (a, b), k in m.items():
        deg[a] += k; deg[b] += k
        ca, cb = comp.setdefault(a, {a}), comp.setdefault(b, {b})
        if ca is not cb:
            ca |= cb
            for v in cb:
                comp[v] = ca
    groups = {id(c): c for c in comp.values()}.values()
    sizes = sorted((sum(k for (a, _), k in m.items() if a in c), len(c)) for c in groups)
    return sorted((deg[v] for v in range(n)), reverse=True), sorted(m.values()), sizes


def rec_invariant(rec):
    return multigraph_invariant([(a, b) for a, b, m in rec['extra_edges'] for _ in range(m - 1)], len(rec['links']))


def lean(rec):
    return dict(code=rec['code'], links=rec['links'], aut_plus=rec['aut_plus'], reflexible=rec['reflexible'],
                degree_sequence=degree_sequence(rec), equivelar=p6.equivelar(rec['links']),
                free_half_turn=p6.free_half_turn(rec))


def merge(n, g, prune=False):
    """One streaming pass over the units: every class assigned to its input by the cumulative counts of progress.txt
    (its extra-edge invariant must be that input's), duplicates identical, per-input completion; the census controls;
    census.json and admissible_n_g.json (lean records, code order)."""
    root, graphs = census_dir(n, g), inputs(n, g)
    seen, adm, table, mismatch, wrong_input, all_recs = {}, {}, [], [], [], {}
    keep_all = (n, g) == (8, 2)
    eq_full, strata, done = {}, Counter(), defaultdict(bool)
    for d in sorted((root / 'u').glob('*')):
        state = unit_state(d)
        if state == 'pruned':
            raise SystemExit(f'{d} is pruned: {root}/census.json is final')
        idx, bits = unit_inputs(n, g, d.name), input_bits(d)
        row = dict(unit=d.name, state=state, inputs=len(idx), inputs_complete=sum(b for b, _ in bits))
        res = next(d.glob('maps_*.json'), None)
        if state in ('complete', 'timeout') and res is not None:
            r = json.loads(res.read_text())
            row.update(classes=r['classes'], seconds=r['seconds'])
            owner = [i for i, (_, k) in zip(idx, bits) for _ in range(k)]
            if len(owner) != len(r['maps']):
                wrong_input.append(d.name)
            for i, (complete, _) in zip(idx, bits):
                done[i] |= complete
            for i, m in zip(owner, r['maps']):
                h = B.code_sha(m['code'])
                rh = hashlib.sha256(json.dumps(m, sort_keys=True).encode()).hexdigest()
                if h in seen:
                    if seen[h] != rh:
                        mismatch.append(h)
                    continue
                seen[h] = rh
                if rec_invariant(m) != multigraph_invariant(graphs[i], n):
                    wrong_input.append(h)
                strata[degree_sequence(m), m['admissible']] += 1
                if keep_all:
                    all_recs[json.dumps(m['code'])] = m
                if p6.equivelar(m['links']):
                    eq_full[json.dumps(m['code'])] = m
                if m['admissible']:
                    adm[json.dumps(m['code'])] = lean(m)
        table.append(row)
    complete = all(done[i] for i in range(len(graphs)))
    by_deg = defaultdict(lambda: dict(classes=0, admissible=0))
    for (ds, a), k in strata.items():
        by_deg[ds]['classes'] += k; by_deg[ds]['admissible'] += k * a
    adm_aut = Counter((r['degree_sequence'], r['aut_plus']) for r in adm.values())
    out = dict(n=n, genus=g, inputs=len(graphs), complete=complete,
               inputs_incomplete=[i for i in range(len(graphs)) if not done[i]],
               classes=len(seen), admissible=len(adm),
               codes_sha256=hashlib.sha256('\n'.join(sorted(seen)).encode()).hexdigest(),
               admissible_codes_sha256=hashlib.sha256('\n'.join(sorted(B.code_sha(json.loads(t)) for t in adm))
                                                       .encode()).hexdigest(),
               core_s=round(sum(json.loads(m.read_text()).get('wall_seconds', 0)
                                for m in (root / 'u').glob('*/manifest.json')), 1),
               admissible_aut_plus=dict(sorted(Counter(r['aut_plus'] for r in adm.values()).items())),
               strata={ds: v for ds, v in sorted(by_deg.items(), key=lambda x: -x[1]['admissible'])},
               admissible_by_degree_sequence_and_aut=[[ds, a, k] for (ds, a), k in sorted(adm_aut.items(),
                                                                                         key=lambda x: -x[1])])
    controls = dict(no_unit_error=all(r['state'] != 'error' for r in table), no_record_mismatch=not mismatch,
                    every_class_from_its_input=not wrong_input, census_complete=complete)
    if (n, g) == (8, 2):
        ref = {json.dumps(m['code']): m for m in json.loads(REF_8_2.read_text())['maps']}
        controls['e261103_01_census_reproduced'] = all_recs == ref
    else:
        controls.update(census_controls(adm, eq_full))
    out['controls'] = controls
    adm_path = root / f'admissible_{n}_{g}.json'
    adm_path.write_text(json.dumps(dict(n=n, genus=g, note='E-261123-01: admissible classes, lean records',
                                        maps=[adm[t] for t in sorted(adm)]), separators=(',', ':')) + '\n')
    out['admissible_file_sha256'], out['admissible_file_bytes'] = pilot.sha(adm_path), adm_path.stat().st_size
    pilot.dump(root / 'census.json', dict(out, units=table))
    if prune and complete and all(v is True for v in controls.values()):
        for d in (root / 'u').glob('*'):
            for name in ('raw.jsonl', f'maps_{n}_{g}.json', 'pip-freeze.txt', 'enum_multi'):
                (d / name).unlink(missing_ok=True)
    print(json.dumps(out, indent=1))
    return out


def census_controls(adm, eq_full):
    """(8, 3): the 97 equivelar classes equal stage A's census record for record; both known maps and the six
    face-transitive classes present, the known ones admissible; the 790 free-C2 codes present and admissible; every
    admissible class with a free half-turn among them."""
    ref = {json.dumps(m['code']): m for m in json.loads((p6.CENSUS / 'maps_8_3.json').read_text())['maps']}
    ft = [json.dumps(m['code']) for m in json.loads(p6.FT.read_text())['maps']]
    known = set(S.known_8_3_codes().values())
    free = set(B.maps_of('C2_8_3'))
    present = set(eq_full) | set(adm)
    return dict(stage_a_equivelar_reproduced=eq_full == ref, known_admissible=known <= set(adm),
                face_transitive_present=set(ft) <= present, free_c2_present_admissible=free <= set(adm),
                free_half_turn_listed=all(t in free for t, r in adm.items() if r['free_half_turn']))


# ---------------------------------------------------------------- the plain formula pass

def stage_a():
    """canonical SHA-256 -> (stage-A record index, its recorded status)."""
    recs = json.loads(STAGE_A_MAPS.read_text())['maps']
    res = p6.results([STAGE_A_RESULTS])
    return {r['canonical_sha256']: (i, res[i]['status']) for i, r in enumerate(recs) if i in res}


def admissible():
    return json.loads((census_dir(8, 3) / 'admissible_8_3.json').read_text())['maps']


def record(r, known):
    t = json.dumps(r['code'])
    return dict(config='FULL_8_3', links=r['links'], canonical_sha256=B.code_sha(r['code']),
                degree_sequence=r['degree_sequence'], aut_plus=r['aut_plus'], equivelar=r['equivelar'],
                known=known.get(t), seed=0)


def plan_records():
    """Chunk 0 (the in-run positives: both known maps; CONSISTENCY stage-A records; then per extra-edge degree sequence
    max(CHUNK0_MIN, its share of CHUNK0_SIZE) new classes, a frozen draw) and the rest (stratum, then SHA-256 order)."""
    adm, sa = admissible(), stage_a()
    known = {v: k for k, v in S.known_8_3_codes().items()}
    recs = [record(r, known) for r in adm]
    recs.sort(key=lambda r: r['canonical_sha256'])
    new = [r for r in recs if r['canonical_sha256'] not in sa]
    old = [r for r in recs if r['canonical_sha256'] in sa]
    rng = random.Random(CHUNK0_SEED)
    first = [r for r in old if r['known']]
    first += rng.sample([r for r in old if not r['known']], CONSISTENCY)
    by = defaultdict(list)
    for r in new:
        by[r['degree_sequence']].append(r)
    for ds in sorted(by):
        k = min(len(by[ds]), max(CHUNK0_MIN, round(CHUNK0_SIZE * len(by[ds]) / len(new))))
        first += rng.sample(by[ds], k)
    chosen = {r['canonical_sha256'] for r in first}
    rest = [r for ds in sorted(by) for r in by[ds] if r['canonical_sha256'] not in chosen]
    for r in first:
        r['stage_a'] = sa.get(r['canonical_sha256'], (None,))[0]
    return first, rest, new, old, sa


def write(path, text, check):
    if check:
        assert path.read_text() == text, path
    else:
        path.parent.mkdir(exist_ok=True); path.write_text(text)


def queue(maps_file, recs, cap, label):
    c = dict(control_sha256=B.sha(p6.CONTROL), solver_cap=60, checker_cap=120)
    rows = [dict(index=f'control-rv8{neg}-s{s}', control=kind, **c)
            for neg, kind in [('', 'positive'), ('-neg', 'negative')] for s in range(SHARDS)]
    rows += [dict(index=i, seed=r['seed'], solver_cap=cap, checker_cap=CHECKER_CAP,
                  canonical_sha256=r['canonical_sha256']) for i, r in enumerate(recs)]
    return dict(target=f'E-261123-01 {label} {maps_file.stem}, kissat, no proof', target_check='all-pairs',
                case=[8, 3], maps_file=str(maps_file.relative_to(ROOT)), maps_sha256=B.sha(maps_file), shards=SHARDS,
                control_file=os.path.relpath(p6.CONTROL, B.RUNNER), lean_unsat=True, maps=rows)


def emit(name, recs, label, check, cap=SOLVER_CAP):
    path = HERE / 'maps' / f'{name}.json'
    write(path, json.dumps(dict(note=f'E-261123-01 {label}: plain sub-map formula records, seed 0', maps=recs),
                           separators=(',', ':')) + '\n', check)
    write(HERE / f'queue_{name}.json', json.dumps(queue(path, recs, cap, label), indent=1) + '\n', check)
    return dict(maps=name, records=len(recs), maps_sha256=B.sha(path), queue_sha256=B.sha(HERE / f'queue_{name}.json'))


def build(check=False):
    census_json = json.loads((census_dir(8, 3) / 'census.json').read_text())
    first, rest, new, old, sa = plan_records()
    neg = json.loads(p6.CONTROL.read_text())
    controls = dict(census_complete=census_json['complete'],
                    census_controls_pass=all(v is True for v in census_json['controls'].values()),
                    stage_a_all_matched=len(old) == len(json.loads(STAGE_A_MAPS.read_text())['maps']) == len(sa),
                    known_in_chunk0=sorted(r['known'] for r in first if r['known']) == ['mizhaev', 'roest_vigh'],
                    partition=len(first) + len(rest) == len({r['canonical_sha256'] for r in first + rest})
                    and {r['canonical_sha256'] for r in new} <= {r['canonical_sha256'] for r in first + rest}
                    and len(new) + len(old) == census_json['admissible'],
                    every_stratum_in_chunk0=set(r['degree_sequence'] for r in new)
                    <= set(r['degree_sequence'] for r in first),
                    pinned_positive_violations_zero=p6.violations(neg['planes'], {int(k): v for k, v in
                                                                                   neg['links'].items()}) == 0,
                    pinned_negative_violations_positive=p6.violations(neg['planes'], {int(k): v for k, v in
                                                                                       neg['negative_links'].items()}) > 0)
    info = emit('c0', first, 'chunk 0', check)
    counts = dict(admissible=census_json['admissible'], matched_stage_a=len(old), new=len(new), chunk0=len(first),
                  chunk0_new=len(first) - 2 - CONSISTENCY, rest=len(rest),
                  stage_a_statuses=dict(Counter(s for _, s in sa.values())))
    print(json.dumps(dict(controls=controls, counts=counts, chunk0=info), indent=1))
    return controls, counts


def price(dirs):
    """The rest's projection from chunk 0: per stratum the mean solver seconds (a TIMEOUT at its cap) times the rest's
    count, plus the mean per-unit overhead (ledger core-s minus solver seconds, over the units) times the rest's
    count; wall = core-s / SHARDS x PRICE_MARGIN; the chunk count keeps each chunk's wall within LAB_WALL_S."""
    first, rest, *_ = plan_records()
    res, sec = p6.results(dirs), defaultdict(list)
    for i, r in res.items():
        if isinstance(i, int):
            sec[first[i]['degree_sequence']].append(r['budget_seconds'] if r['status'] == 'TIMEOUT' else r['seconds'])
    ledger = sum(sum(json.loads(p.read_text()).values()) for d in dirs for p in [Path(d) / 'budget.json'] if p.exists())
    solver, units = sum(map(sum, sec.values())), sum(map(len, sec.values()))
    overhead = (ledger - solver) / units if units else 0
    todo = Counter(r['degree_sequence'] for r in rest)
    mean = {ds: sum(v) / len(v) for ds, v in sec.items()}
    core_s = sum(k * (mean.get(ds, max(mean.values())) + overhead) for ds, k in todo.items())
    wall = core_s / SHARDS * PRICE_MARGIN
    out = dict(rest=len(rest), sampled=units, ledger_core_s=round(ledger, 1), solver_s=round(solver, 1),
               overhead_s_per_unit=round(overhead, 3), projected_core_s=round(core_s),
               projected_wall_s=round(wall), chunks=max(1, math.ceil(wall / LAB_WALL_S)),
               within_formula_budget=core_s + ledger <= 12 * 3600, unpriced_strata=sorted(set(todo) - set(mean)))
    print(json.dumps(out, indent=1))
    return out


def split(k, check=False):
    _, rest, *_ = plan_records()
    size = math.ceil(len(rest) / k)
    info = [emit(f'c{j + 1}', rest[j * size:(j + 1) * size], f'chunk {j + 1} of {k}', check) for j in range(k)]
    write(HERE / 'chunks.json', json.dumps(dict(chunks=k, rest=len(rest), files=info), indent=1) + '\n', check)
    print(json.dumps(info, indent=1))
    return info


def chunk_results(dirs):
    """(maps name, index) -> (record, last result) over the result directories results/<queue>/ of the pass; a retry
    unit (its record's origin) replaces the TIMEOUT it retries; the models queue is left to `models_realized`."""
    out = {}
    for d in sorted(map(Path, dirs), key=lambda d: d.name == 'retry'):
        if d.name == 'models':
            continue
        q = json.loads((HERE / f'queue_{d.name}.json').read_text())
        recs = json.loads((ROOT / q['maps_file']).read_text())['maps']
        for i, r in p6.results([d]).items():
            if isinstance(i, int):
                rec = recs[i]
                out[tuple(rec['origin']) if 'origin' in rec else (Path(q['maps_file']).stem, i)] = (rec, r)
    return out


def models_realized(dirs):
    """origin -> realized by any seeded model (the models queue)."""
    out = defaultdict(bool)
    for d in map(Path, dirs):
        if d.name == 'models':
            recs = json.loads((HERE / 'maps/models.json').read_text())['maps']
            for i, r in p6.results([d]).items():
                if isinstance(i, int):
                    out[tuple(recs[i]['origin'])] |= p6.realized(r)
    return out


def followup(dirs):
    res = chunk_results(dirs)
    retry = [dict(rec, origin=list(k)) for k, (rec, r) in sorted(res.items()) if r['status'] == 'TIMEOUT']
    open_sat = [(k, rec) for k, (rec, r) in sorted(res.items()) if r['status'] == 'SAT' and not p6.realized(r)]
    if retry:
        emit('retry', retry, 'retry at 600 s', False, RETRY_CAP)
    if open_sat:
        emit('models', [dict(rec, seed=s, origin=list(k)) for k, rec in open_sat for s in MODEL_SEEDS],
             'SAT units not realized, kissat seeds 1-30', False)
    print(json.dumps(dict(retry=len(retry), sat_not_realized=[list(k) for k, _ in open_sat])))


def summary(dirs):
    """Coverage: every admissible class has a status from stage A or from this pass (a retry replaces a TIMEOUT);
    the in-run positives and consistency re-runs (records with a stage-A index) are reported apart and stage A's
    status stands for them; statuses per extra-edge degree sequence; SAT units with their bridge outcome; the pinned
    controls of every shard."""
    res, sa, models = chunk_results(dirs), stage_a(), models_realized(dirs)
    adm = {B.code_sha(r['code']): r for r in admissible()}
    status = {h: dict(source='stage A', status=s) for h, (_, s) in sa.items()}
    rerun = {}
    for key, (rec, r) in res.items():
        if rec.get('stage_a') is not None:
            rerun[rec['canonical_sha256']] = (rec, r)
            continue
        status[rec['canonical_sha256']] = dict(source=key[0], status=r['status'],
                                               realized=p6.realized(r) or models[key])
    ctrl = {k: r['status'] for d in dirs for k, r in p6.results([d]).items() if not isinstance(k, int)}
    per = defaultdict(Counter)
    for h, r in adm.items():
        per[r['degree_sequence']][status.get(h, {}).get('status', 'MISSING')] += 1
    sat = [dict(sha=h[:12], degree_sequence=adm[h]['degree_sequence'], **v) for h, v in sorted(status.items())
           if v['status'] == 'SAT']
    out = dict(admissible=len(adm), covered=sum(h in status for h in adm),
               statuses=dict(Counter(status[h]['status'] for h in adm if h in status)), sat=sat,
               known={rec['known']: dict(status=r['status'], realized=p6.realized(r),
                                         V_E_F_chi=p6.vefc(r) if p6.realized(r) else None)
                      for rec, r in rerun.values() if rec.get('known')},
               consistency=dict(Counter(f'{sa[h][1]}->{r["status"]}' for h, (rec, r) in rerun.items()
                                        if not rec.get('known'))),
               controls_pass=all(s == ('SAT' if '-neg' not in k else 'UNSAT-SOLVER') for k, s in ctrl.items()),
               controls=len(ctrl), strata={ds: dict(c) for ds, c in sorted(per.items())},
               solver_seconds=dict(total=round(sum(r['seconds'] for _, r in res.values()), 1),
                                   max=round(max((r['seconds'] for _, r in res.values()), default=0), 1)))
    print(json.dumps(out, indent=1))
    return out


def table(d):
    """The lean per-unit table of one queue's results (PLAN, Lean): results/<queue>/units.tsv (index, canonical
    SHA-256, status, solver seconds, formula SHA-256) and the SHA-256 of every shard's results.jsonl and
    progress.jsonl (units.json), so the full files may leave the checkout (overnight/move_raw.py)."""
    d = Path(d)
    rows = sorted(((r['map_index'], r['canonical_sha256'], r['status'], round(r['seconds'], 2), r['formula_sha256'])
                   for r in p6.results([d]).values()), key=lambda x: (isinstance(x[0], str), str(x[0]).zfill(6)))
    (d / 'units.tsv').write_text('index\tcanonical_sha256\tstatus\tseconds\tformula_sha256\n' + ''.join(
        '\t'.join(map(str, row)) + '\n' for row in rows))
    files = {str(f.relative_to(d)): pilot.sha(f) for f in sorted(d.glob('[0-9]*/*.jsonl'))}
    pilot.dump(d / 'units.json', dict(units=len(rows), statuses=dict(Counter(r[2] for r in rows)), files=files,
                                      units_tsv_sha256=pilot.sha(d / 'units.tsv')))
    print(json.dumps(dict(units=len(rows), files=len(files))))


if __name__ == '__main__':
    a = sys.argv[1:]
    cmd = a[0] if a else ''
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d  # noqa: E731
    if cmd == 'step0':
        step0()
    elif cmd == 'unit':
        run_unit(int(a[1]), int(a[2]), a[3], float(a[4]))
    elif cmd == 'census':
        census(int(a[1]), int(a[2]), '--retry' in a, float(opt('--budget', CENSUS_BUDGET)),
               float(opt('--wall', 50 * 60)), int(opt('--workers', WORKERS)))
    elif cmd == 'merge':
        merge(int(a[1]), int(a[2]), '--prune' in a)
    elif cmd == 'build':
        build('--check' in a)
    elif cmd == 'price':
        price(a[1:])
    elif cmd == 'split':
        split(int(a[1]), '--check' in a)
    elif cmd == 'followup':
        followup(a[1:])
    elif cmd == 'summary':
        summary(a[1:])
    elif cmd == 'table':
        table(a[1])
    else:
        sys.exit(__doc__)
