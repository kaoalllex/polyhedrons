"""E-261212-02: four new inward orientations, each with and without the eleven-line cut library (PLAN.md).
The encoder, the cut loop, the exact checks and the old control groups are imported unchanged from E-261212-01/orient12.py.
New here: the orbit selection, the library with its semantic remapping, and a driver whose limits cover every subprocess.
Usage: paired.py launch prepare|controls|target|audit     driver
       paired.py unit NAME OUTDIR                         one worker
       paired.py hash                                     write inputs.json"""
import json, os, platform, resource, signal, subprocess, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CHECKS = ROOT / 'reviews/strategy-review-2026-12-12-checks'
ORBITS = ROOT / 'reviews/strategy-review-2026-12-10-codex-checks'
sys.path.insert(0, str(CHECKS))
import audit, reuse                                          # archived review checks; they import the old encoder as `lab`
lab = audit.lab
sha, read = lab.sha, audit.read
RESULTS = HERE / 'results'
UNITS = json.loads((HERE / 'matrix.json').read_text())       # launch order, balanced between the versions
PARENTS = ('P1', 'P2')
OFFSET = dict(P1=0, P2=4)                                    # first archived target shard of each parent
POOL = dict(P1=6480, P2=6044)                                # reuse.log
# seconds: caps per unit and stage ceilings in core-s; then the shared totals
CAP = dict(prepare=60, controls=60, target=179.5, audit=60)
ROOM = dict(prepare=80, controls=240, target=1440, audit=120)
CORE_ALL, WALL_ALL, PRICE = 1800, 600, 180
CONTROLS = ['small'] + [f'{kind}_{p}' for p in PARENTS for kind in ('planted', 'full64', 'partial')]
EXPECTED = dict(small=9, planted=12, full64=2, partial=2)    # checks per control unit, both versions together


# ---- inputs ----
def input_files():
    old = lab.HERE.relative_to(ROOT)
    for p in PARENTS:
        yield f'witnesses/external_s1_g11/{p}.json'
        yield f'literature/fransys-face-neighborly-polyhedra/{p}.json'
        for end in ('json', 'cells.json'):
            yield f'{old}/results/controls1/full64_{p}/{p}_V64.{end}'
    for k in range(8):
        for f in ('cuts.jsonl', 'result.json', 'manifest.json'):
            yield f'{old}/results/target/shard{k}/{f}'
    yield f'{old}/orient12.py'
    for f in ('audit.py', 'reuse.py', 'reuse.log'):
        yield str((CHECKS / f).relative_to(ROOT))
    for f in ('orbits.log', 'orient.log'):
        yield str((ORBITS / f).relative_to(ROOT))
    for f in ('ladder_exact', 'solid_first', 'solid_fast', 'solid_cpsat', 'planes', 'geomsat', 'gauss_degree', 'gauss_gate',
              'control_rost_vigh', 'verify_solid'):
        yield f'code/{f}.py'
    for f in ('planted', 'nesting'):
        yield str((lab.OLD / f'{f}.py').relative_to(ROOT))
    for f in ('pilot.py', 'verify_independent.py'):
        yield str((lab.INDEP.parent / f).relative_to(ROOT))
    yield 'verification/verify_candidate.py'
    yield 'experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json'


def input_hashes():
    return {f: sha(ROOT / f) for f in sorted(input_files())}


# ---- stage 0: the four inputs ----
def eligible(a, q):
    """Bounded cells left after closure: a cell needs every neighbour on the inward side of their common plane."""
    side = [1 if q >> i & 1 else -1 for i in range(a.n)]
    need = {c: [d for i in range(a.n) if c[i] != side[i] and (d := c[:i] + (side[i],) + c[i + 1:]) in a.cells]
            for c in a.bounded}
    ok = set(need)
    while bad := {c for c in ok if any(d not in ok for d in need[c])}:
        ok -= bad
    return ok


def select(ck, out, name):
    rows = lab.planes(name); a = lab.base.arrangement(rows); masks = lab.screen(a)
    turns = [[rows.index([s * x, t * y, s * t * z, d]) for x, y, z, d in rows] for s, t in ((1, -1), (-1, 1), (-1, -1))]
    orbits = {frozenset([q] + [sum(1 << p[i] for i in range(a.n) if q >> i & 1) for p in turns]) for q in masks}
    ck.add(f'{name} orbits partition the survivors',
           set().union(*orbits) == set(masks) and sum(map(len, orbits)) == len(masks), survivors=len(masks))
    line = f'{name} orbits {len(orbits)} by size {sorted(Counter(map(len, orbits)).items())}'
    ck.add(f'{name} archived orbit counts', line in (ORBITS / 'orbits.log').read_text().splitlines(), line=line)
    count = {q: len(eligible(a, q)) for q in masks}
    line = f'eligible cells min/max {min(count.values())} {max(count.values())}'
    log = (ORBITS / 'orient.log').read_text()
    ck.add(f'{name} archived eligible range', line in log[log.index(name + '\n'):].splitlines()[:3], line=line)
    ranking = sorted((count[min(o)], min(o), sorted(o)) for o in orbits if len(o) == 4)
    chosen = {}
    for slot, rank in (('first', 1), ('median', (len(ranking) + 1) // 2)):
        cells, mask, orbit = ranking[rank - 1]
        chosen[slot] = dict(rank=rank, of=len(ranking), mask=mask, eligible=cells, orbit=orbit,
                            base_sha256=lab.Formula(a, lab.V_MAX, True, [mask]).base_sha)
    ck.add(f'{name} representatives are new', not {c['mask'] for c in chosen.values()} & set(lab.MASKS))
    (out / 'selection.json').write_text(json.dumps(dict(planes=name, chosen=chosen, ranking=ranking)) + '\n')


# ---- stage 0: the library ----
def segments(F):
    """Literal -> its segments as (face, line, two endpoint triples); every copy of a shared literal is listed."""
    table = defaultdict(set)
    for face, edges in enumerate(F.graphs):
        for u, v, l in edges:
            table[l].add((face, *sorted(set(u) & set(v)), u, v))
    assert all(l > 0 for l in table)
    return {l: frozenset(s) for l, s in table.items()}


def impossible(faces, clause):
    """Independent necessity test. With the positive literals false and the negated ones true, some face has no component
    that meets all eleven lines and holds every copy of every forced segment."""
    tail, forced = {l for l in clause if l > 0}, {-l for l in clause if l < 0}
    for edges in faces:
        if not tail | forced <= {l for _, _, l in edges}:
            continue
        up = {}

        def find(x):
            while up.setdefault(x, x) != x:
                up[x] = x = up[up[x]]
            return x
        for u, v, l in edges:
            if l not in tail:
                up[find(u)] = find(v)
        lines, homes = defaultdict(set), defaultdict(set)
        for u, v, l in edges:
            if l not in tail:
                lines[find(u)].add(frozenset(u) & frozenset(v)); homes[l].add(find(u))
        if not any(len(ls) == 11 and all(homes[l] == {c} for l in forced) for c, ls in lines.items()):
            return True
    return False


def library(ck, out, name):
    rows = lab.planes(name); a = lab.base.arrangement(rows)
    table, graphs, pool, sources = None, None, set(), []
    for k, mask in enumerate(lab.MASKS, OFFSET[name]):
        d = audit.RESULTS / f'target/shard{k}'
        r, m, F = read(d / 'result.json'), read(d / 'manifest.json'), lab.Formula(a, lab.V_MAX, True, [mask])
        if table is None:
            audit.check_edges(F, a)                          # decodes the CNF: each literal is the parity of its four cells
            table, graphs, faces = segments(F), [reuse.index(g) for g in F.graphs], F.graphs
        ck.add(f'{name} source mask {mask}', (r['planes'], r['mask']) == (name, mask) and F.base_sha == r['base_sha256']
               and all(sha(d / f) == m['outputs'][f] for f in ('cuts.jsonl', 'result.json')) and segments(F) == table)
        n = 0
        for line in (d / 'cuts.jsonl').read_text().splitlines():
            for cut in json.loads(line):
                n += 1; original = frozenset(cut)
                subsets = {c for c in reuse.strengthen(graphs, cut) if c <= original} | {original}
                pool.add(min((len(c), tuple(sorted(c))) for c in subsets))
        sources.append(dict(shard=k, mask=mask, cuts=n))
    pool = [list(c) for _, c in sorted(pool)]
    ck.add(f'{name} pooled count', len(pool) == POOL[name], clauses=len(pool), literals=sum(map(len, pool)))
    ck.add(f'{name} every clause necessary (second implementation)', all(impossible(faces, c) for c in pool))
    ck.add(f'{name} second implementation rejects shortened clauses', not impossible(faces, [-next(iter(table))])
           and any(not impossible(faces, c[:-1]) for c in pool[:200] if c[-1] > 0))
    sys.path.insert(0, str(lab.OLD))
    import nesting
    _, _, h, parent, _, _ = nesting.setup(str(ROOT / f'literature/fransys-face-neighborly-polyhedra/{name}.json'))
    found = set(map(tuple, read(audit.RESULTS / f'controls1/full64_{name}/{name}_V64.cells.json')))
    at = {(i, j, *(tuple(sorted((i, j, z))) for z in ends)): sv for (i, j), segs in a.ones.items() for sv, *ends in segs}
    for label, S in (('published solid', parent), ('archived V=64 control', found)):
        on = {}
        for l, keys in table.items():
            bits = set()
            for _, i, j, u, v in keys:
                sv = at[i, j, u, v]
                bits.add(sum(all(c[k] == s for k, s in enumerate(sv) if k not in (i, j)) for c in S) % 2)
            on[l], = bits                                    # copies of one literal must agree
        ck.add(f'{name} {label} satisfies the pool', h == rows and all(any(on[abs(l)] == (l > 0) for l in c) for c in pool),
               cells=len(S), edges_on=sum(on.values()))
    (out / 'pool.json').write_text(json.dumps(dict(
        planes=name, sources=sources, clauses_sha256=clauses_sha(pool), clauses=pool,
        segments=[[l, sorted(table[l])] for l in sorted(table)])) + '\n')


def clauses_sha(clauses):
    F = lab.Formula.__new__(lab.Formula); F.clauses = clauses; F.start_hash()
    return F.hash.hexdigest()


def strengthened(name):
    """The old formula class plus the ordered pool of its own parent, remapped by segment identity."""
    class Strengthened(lab.Formula):
        def __init__(self, a, bound, upper, masks, missing=()):
            super().__init__(a, bound, upper, masks, missing)
            assert not missing and a.n == 12, 'the eleven-line rule needs all 66 pairs'
            lib = read(RESULTS / f'prepare/library_{name}/pool.json')
            assert lib['planes'] == name and clauses_sha(lib['clauses']) == lib['clauses_sha256']
            tup = lambda s: (*s[:3], tuple(s[3]), tuple(s[4]))
            source = {l: frozenset(map(tup, keys)) for l, keys in lib['segments']}
            here = {keys: l for l, keys in segments(self).items()}
            assert set(source.values()) == set(here) and len(here) == len(source), 'segment identity'
            audit.check_edges(self, a)                       # polarity and meaning in this formula
            to = {l: here[keys] for l, keys in source.items()}
            self.pool = [[to[l] if l > 0 else -to[-l] for l in c] for c in lib['clauses']]
            self.pool_sha = clauses_sha(self.pool)
            self.renumbered = sum(l != k for l, k in to.items())

        def solve(self, fixed=(), extra=(), log=None):
            return super().solve(fixed, self.pool + list(extra), log)
    return Strengthened


# ---- units ----
def control(ck, out, name):
    kind, _, parent = name.partition('_')
    if kind == 'small':
        lab.small(ck, out)
    elif kind == 'partial':                                  # 64 pairs only: the library never applies
        lab.partial(ck, out, parent)
    else:
        plain = lab.Formula
        for version, cls in (('baseline', plain), ('enhanced', strengthened(parent))):
            sub = out / version; sub.mkdir()
            part = lab.Checks(sub); lab.Formula = cls
            getattr(lab, kind)(part, sub, parent)
            ck.rows += [dict(r, version=version) for r in part.rows]


def target(ck, out, name):
    t0 = time.monotonic()
    parent, slot, version = name.split('_')
    case = read(RESULTS / f'prepare/select_{parent}/selection.json')['chosen'][slot]
    res = dict(unit=name, planes=parent, slot=slot, version=version, mask=case['mask'], bound=lab.V_MAX, missing=[])
    lab.rv_controls(ck, out)
    if not ck.passed():
        return dict(res, status='CONTROL-FAILED')
    t1 = time.monotonic()
    rows = lab.planes(parent); a = lab.base.arrangement(rows)
    F = (strengthened(parent) if version == 'enhanced' else lab.Formula)(a, lab.V_MAX, True, [case['mask']])
    pool = getattr(F, 'pool', [])
    F.start_hash(); F.feed(pool)
    info = dict(res, base_clauses=len(F.clauses), base_sha256=F.base_sha, pool_clauses=len(pool),
                pool_sha256=getattr(F, 'pool_sha', None), renumbered=getattr(F, 'renumbered', None),
                augmented_sha256=F.hash.hexdigest(), control_wall=round(t1 - t0, 3), build_wall=round(time.monotonic() - t1, 3))
    (out / 'formula.json').write_text(json.dumps(info, indent=1) + '\n')
    if F.base_sha != case['base_sha256']:
        return dict(info, status='CONTROL-FAILED', why='base formula differs from the registered one')
    with (out / 'cuts.jsonl').open('w') as log:
        r, S = F.solve(log=log)
    info.update(r)
    if S is None:
        return info
    (out / 'model.cells.json').write_text(json.dumps(sorted(S)) + '\n')
    good, ex, rec = lab.exact(a, rows, S, r['V'])
    if rec:
        (out / 'candidate.json').write_text(json.dumps(rec) + '\n')
    return dict(info, status='MODEL-PASSES' if good and r['V'] <= lab.V_MAX else 'DISCREPANCY', exact=ex)


def recheck(ck, out, parent):
    """Rebuild every target formula from the encoder, the pool and the saved cuts; every live cut must separate its anchors."""
    a = lab.base.arrangement(lab.planes(parent))
    for name in (u for u in UNITS if u.startswith(parent)):
        d = RESULTS / 'target' / name
        info = read(d / 'formula.json')
        F = (strengthened(parent) if info['version'] == 'enhanced' else lab.Formula)(a, lab.V_MAX, True, [info['mask']])
        F.start_hash(); F.feed(getattr(F, 'pool', []))
        same = F.base_sha == info['base_sha256'] and F.hash.hexdigest() == info['augmented_sha256']
        graphs, batches = [audit.adjacency(g) for g in F.graphs], complete_rounds(d / 'cuts.jsonl')
        for batch in batches:
            F.feed(batch)
        full = read(d / 'result.json')['formula_sha256'] == F.hash.hexdigest() if (d / 'result.json').exists() else None
        ck.add(f'{name} hashes and cuts', same and full is not False and all(audit.separated(graphs, c) for b in batches for c in b),
               full_hash=full, rounds=len(batches), cuts=sum(map(len, batches)))


def complete_rounds(path):
    """Rounds of a cut log; a kill may leave one unfinished last line."""
    lines = path.read_text().split('\n')
    return [json.loads(x) for x in lines[:-1]]


def hang(out):
    """Timeout control: a blocking CaDiCaL call (17 pigeons, 16 holes) with a child process of its own."""
    from itertools import combinations
    from pysat.solvers import Solver
    child = subprocess.Popen(['sleep', '600'])
    (out / 'child.pid').write_text(str(child.pid))
    var = lambda p, h: 16 * p + h + 1
    cnf = [[var(p, h) for h in range(16)] for p in range(17)]
    cnf += [[-var(p, h), -var(q, h)] for h in range(16) for p, q in combinations(range(17), 2)]
    with Solver(name='cadical195', bootstrap_with=cnf) as solver:
        (out / 'solving').write_text('yes\n')
        solver.solve()


def unit(name, out):
    out = Path(out)
    if name == 'hang':
        hang(out); return
    lab.load()
    ck = lab.Checks(out); kind, _, parent = name.partition('_')
    if name in UNITS:
        res = target(ck, out, name)
    else:
        {'select': select, 'library': library, 'audit': recheck}.get(kind, control)(ck, out, name if name in CONTROLS else parent)
        (out / 'checks.json').write_text(json.dumps(ck.rows, indent=1) + '\n')
        good = ck.passed() and len(ck.rows) == EXPECTED.get(kind, len(ck.rows)) > 0
        res = dict(unit=name, status='PASS' if good else 'CONTROL-FAILED', checks=len(ck.rows))
    (out / 'result.json').write_text(json.dumps(res, indent=1) + '\n')
    print(json.dumps({k: v for k, v in res.items() if k != 'exact'}))


# ---- driver ----
def run_jobs(jobs, cap, room, deadline, stop_on=lambda row: None):
    """Start every job at once as its own process group. Kill on a job's cap, on `room` core-s, on the wall `deadline` or
    when stop_on(row) gives a reason. Returns ({name: row}, stop reason). A row always says why its job ended."""
    live, rows, stop = {}, {}, None
    env = dict(os.environ, OMP_NUM_THREADS='1', NUMBA_NUM_THREADS='1')

    def close(name, why, st, ru):
        p, start, began, job, log = live.pop(name); log.close()
        p.returncode = os.waitstatus_to_exitcode(st)
        wall, cpu, f = time.monotonic() - start, ru.ru_utime + ru.ru_stime, job['dir'] / 'result.json'
        if why != 'exit':
            status = 'UNKNOWN'
        elif job.get('checker'):
            status = f'exit {p.returncode}'
        else:
            status = read(f)['status'] if p.returncode == 0 and f.exists() else 'ERROR'
        rows[name] = dict(unit=name, status=status, ended_by=why, exit_status=p.returncode, wall_s=round(wall, 2),
                          cpu_s=round(cpu, 2), core_s=round(max(wall, cpu), 2), started_utc=began, finished_utc=lab.now())
        print({k: rows[name][k] for k in ('unit', 'status', 'ended_by', 'wall_s', 'cpu_s')}, flush=True)

    def kill(name, why):
        pid = live[name][0].pid
        try:
            os.killpg(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):        # it exited by itself and only waits to be reaped
            pass
        _, st, ru = os.wait4(pid, 0)
        close(name, why, st, ru)

    try:
        for job in jobs:
            log = job['log'].open('a')
            p = subprocess.Popen(job['cmd'], stdout=log, stderr=subprocess.STDOUT, start_new_session=True, env=env, cwd=ROOT)
            live[job['name']] = (p, time.monotonic(), lab.now(), job, log)
        while live:
            time.sleep(.05)
            for name in list(live):
                pid, st, ru = os.wait4(live[name][0].pid, os.WNOHANG)
                if pid:
                    close(name, 'exit', st, ru)
                    stop = stop or stop_on(rows[name])
                elif time.monotonic() - live[name][1] > cap:
                    kill(name, 'unit cap')
            used = sum(r['core_s'] for r in rows.values()) + sum(time.monotonic() - v[1] for v in live.values())
            if live and used > room:
                stop = stop or 'core limit'
            if live and time.monotonic() > deadline:
                stop = stop or 'wall limit'
            if stop:
                for name in list(live):
                    kill(name, 'stopped: ' + stop)
    finally:
        for name in list(live):
            kill(name, 'driver interrupted')
    return rows, stop


def conclude(names, rows, stop, done):
    """Exhaustion needs a decided status from every unit; anything else names what is open."""
    still = [n for n in names if n not in rows or rows[n]['status'] != done]
    return f'stopped: {stop}' if stop else 'incomplete: ' + ', '.join(still) if still else 'exhausted'


def job(name, d):
    d.mkdir()
    return dict(name=name, dir=d, log=d / 'unit.log', cmd=[sys.executable, str(Path(__file__).resolve()), 'unit', name, str(d)])


def timeout_control(run, room, deadline):
    """Control eight: a forced local timeout through the same job runner, reported by the same summary function."""
    d = run / 'timeout'; d.mkdir()
    rows, stop = run_jobs([job('hang', d / 'hang')], 10, room, deadline)
    row = rows['hang']; pid = int((d / 'hang/child.pid').read_text())
    gone = False
    for _ in range(40):                                      # a killed orphan is reaped within moments
        try:
            os.kill(pid, 0); time.sleep(.05)
        except ProcessLookupError:
            gone = True; break
    said = conclude(['hang'], rows, stop, 'UNSAT-SOLVER')
    checks = dict(solver_was_running=(d / 'hang/solving').exists(), unknown=row['status'] == 'UNKNOWN',
                  reason=row['ended_by'] == 'unit cap' and stop is None, killed=row['exit_status'] == -signal.SIGKILL,
                  no_child=gone, no_result=not (d / 'hang/result.json').exists(), summary=said == 'incomplete: hang')
    ok = all(checks.values())
    (d / 'result.json').write_text(json.dumps(dict(unit='timeout', status='PASS' if ok else 'CONTROL-FAILED', summary=said,
                                                   checks=checks, test_unit=row), indent=1) + '\n')
    return dict(row, unit='timeout', status='PASS' if ok else 'CONTROL-FAILED')


def check_objects(names, run, room, deadline):
    """The repository's entry point on every saved object, one at a time. Returns {label: True if as required}, rows."""
    good, rows = {}, {}
    for name in names:
        for f in sorted(set((run / name).rglob('*_V*.json')) | set((run / name).glob('candidate.json'))):
            if f.name.endswith('.cells.json'):
                continue
            rec = read(f); V = sum(map(len, rec['links'].values())) // 3
            for flags in [['--all-pairs']] + ([['--target', 'S0']] if f.name == 'candidate.json' and V == 44 else []):
                label = f'{f.relative_to(run)} {" ".join(flags)}'
                log = f.with_name(f'{f.stem}.{flags[-1].strip("-")}.checker.log')
                log.write_text(f'$ verify_candidate.py {f.name} {" ".join(flags)}\n')
                row, _ = run_jobs([dict(name=label, dir=f.parent, log=log, checker=True, cmd=[
                    sys.executable, str(ROOT / 'verification/verify_candidate.py'), str(f), *flags])], 30,
                    room - sum(r['core_s'] for r in rows.values()), deadline)
                rows.update(row); code = row[label]['exit_status']
                with log.open('a') as out:
                    out.write(f'exit {code}, ended by {row[label]["ended_by"]}\n')
                if '_partial_' in f.name:                    # embedded with 64 pairs, so all-pairs must fail
                    good[label] = code == 1 and '"EMBEDDED": true' in log.read_text() and '"PASS": false' in log.read_text()
                else:
                    good[label] = code == 0 and '"PASS": true' in log.read_text()
    return good, rows


def compare(rows, stop, prep):
    """The registered cost comparison of the two versions. Void unless every pair is complete and consistent."""
    lib = sum(u['core_s'] for u in prep['units'] if u['unit'].startswith('library'))
    capped = lambda r: r['ended_by'] == 'unit cap' and r['status'] == 'UNKNOWN'
    pairs, void, clash = [], [f'stopped: {stop}'] if stop else [], []
    for case in sorted({u.rsplit('_', 1)[0] for u in UNITS}):
        two = [rows.get(f'{case}_{v}') for v in ('baseline', 'enhanced')]
        files = [RESULTS / 'target' / f'{case}_{v}/formula.json' for v in ('baseline', 'enhanced')]
        if not all(two) or not all(r['status'] == 'UNSAT-SOLVER' or capped(r) for r in two):
            void.append(f'{case}: missing, interrupted or invalid unit')
        if not all(f.exists() for f in files) or len({read(f)['base_sha256'] for f in files}) != 1:
            void.append(f'{case}: no common base formula')
        if all(two) and {r['status'] for r in two} >= {'UNSAT-SOLVER'} and {r['status'] for r in two} & {'MODEL-PASSES', 'DISCREPANCY'}:
            clash.append(case)
        if all(two):
            wall, cost = [[PRICE if capped(r) else r[k] for r in two] for k in ('wall_s', 'core_s')]
            pairs.append(dict(case=case, status=[r['status'] for r in two], wall=wall, cost=cost, enhanced_wins=wall[1] < wall[0]))
    out = dict(library_core_s=round(lib, 2), pairs=pairs, conflicts=clash, void=void, valid=not void and not clash)
    if out['valid']:
        base, enh = sum(p['cost'][0] for p in pairs), lib + sum(p['cost'][1] for p in pairs)
        done, wins = sum(p['status'][1] == 'UNSAT-SOLVER' for p in pairs), sum(p['enhanced_wins'] for p in pairs)
        out.update(baseline_cost=round(base, 2), enhanced_cost=round(enh, 2), ratio=round(enh / base, 4), enhanced_done=done,
                   strict_wins=wins, promote=done == 4 and wins >= 3 and enh <= .75 * base)
    return out


def interrupted(*_):
    raise SystemExit('driver interrupted')


def launch(stage):
    t0 = time.monotonic()
    for s in (signal.SIGTERM, signal.SIGHUP, signal.SIGALRM):
        signal.signal(s, interrupted)
    ledger = RESULTS / 'budget.jsonl'
    past = [json.loads(x) for x in ledger.read_text().splitlines()]
    core0, wall0, code = sum(p['core_s'] for p in past), sum(p['wall_s'] for p in past), sha(__file__)
    before = {'controls': 'prepare', 'target': 'controls', 'audit': 'target'}.get(stage)
    if before:
        last = [p for p in past if p['stage'] == before][-1:]
        assert last and last[0]['code_sha256'] == code, f'{before} must have run with this code'
        assert stage == 'audit' or last[0]['gate'] == 'PASS', f'{before} gate not passed'
    inputs = input_hashes()
    assert inputs == read(HERE / 'inputs.json'), 'an input changed since the pre-registration'
    for f in ('paired.py', 'PLAN.md', 'matrix.json', 'inputs.json', 'run.sh'):
        assert not lab.git('status', '--porcelain', '--', str(HERE / f)), f'{f} is not committed'
    if stage in ('target', 'audit'):                         # what the controls tested is what the targets use
        for u in (f'{k}_{p}' for k in ('select', 'library') for p in PARENTS):
            m = read(RESULTS / f'prepare/{u}/manifest.json')
            assert all(sha(RESULTS / f'prepare/{u}' / f) == h for f, h in m['outputs'].items()), u
            inputs |= {f'{u}/{f}': h for f, h in m['outputs'].items() if f in ('selection.json', 'pool.json')}
    names = dict(prepare=[f'{k}_{p}' for k in ('select', 'library') for p in PARENTS], controls=CONTROLS, target=UNITS,
                 audit=[f'audit_{p}' for p in PARENTS])[stage]
    shared = sum(p['shared_core_s'] for p in past)
    room = min(CORE_ALL - core0, ROOM[stage] - (shared if stage == 'audit' else 0)) - 3
    if stage == 'target':
        assert CORE_ALL - core0 >= ROOM['target'] + 10, 'not enough core budget for eight full units'
        room = CORE_ALL - core0 - 10
    end = t0 + WALL_ALL - wall0                              # shutdown reserve: 8 s for units, 4 s for checkers
    assert end - t0 > CAP[stage] + 15, 'not enough wall budget'
    signal.alarm(int(end - time.monotonic()) - 2)
    run = RESULTS / stage; run.mkdir()                       # a stage runs once and is never overwritten
    freeze = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True, timeout=20).stdout
    (run / 'pip-freeze.txt').write_text(freeze)
    head = dict(experiment=HERE.name, stage=stage, commit=lab.git('rev-parse', 'HEAD'),
                branch=lab.git('rev-parse', '--abbrev-ref', 'HEAD'),
                tracked_changes=lab.git('status', '--porcelain', '--untracked-files=no').splitlines(), workers=1,
                host=' '.join((platform.system(), platform.release(), platform.machine())), cpus=os.cpu_count(),
                python=platform.python_version(), code_sha256=code, plan_sha256=sha(HERE / 'PLAN.md'),
                pip_freeze_sha256=sha(run / 'pip-freeze.txt'), launch_order=names, cap_s=CAP[stage], inputs=inputs)
    decided = 'UNSAT-SOLVER' if stage == 'target' else 'PASS'
    good, checkers, rows, stop, gate = {}, {}, {}, None, 'driver interrupted'
    try:
        rows, stop = run_jobs([job(n, run / n) for n in names], CAP[stage], room, end - 8, lambda r: None if r['status'] == decided
                              else f"{r['unit']} {r['status']}")
        spent = lambda: sum(r['core_s'] for r in (*rows.values(), *checkers.values()))
        if stage == 'controls' and not stop:
            rows['timeout'] = timeout_control(run, room - spent(), end - 8); names = names + ['timeout']
        good, checkers = check_objects([n for n in names if n != 'timeout'], run, room - spent() if stage != 'target' else
                                       CORE_ALL - core0 - 5 - spent(), end - 4)
        gate = conclude(names, rows, stop, decided)
        if stage != 'target' and gate == 'exhausted':
            gate = 'PASS' if all(good.values()) and len(good) == dict(controls=8).get(stage, 0) else 'FAIL: checker'
    finally:
        extra = {}
        if stage == 'target':
            for n, r in rows.items():
                f = run / n / 'cuts.jsonl'
                if f.exists():
                    r['cut_rounds'] = len(complete_rounds(f)); r['cuts'] = sum(map(len, complete_rounds(f)))
                    r['solver_calls'] = r['cut_rounds'] + 1
            extra['comparison'] = compare(rows, stop, next(p for p in past if p['stage'] == 'prepare'))
            if extra['comparison']['conflicts'] or any(r['status'] == 'MODEL-PASSES' for r in rows.values()) and not (good and all(good.values())):
                gate = 'DISCREPANCY'
        for n, r in rows.items():                            # after the last checker, so transcripts are covered
            d = run / n
            formula = read(d / 'formula.json') if (d / 'formula.json').exists() else {}
            outputs = {str(q.relative_to(d)): sha(q) for q in sorted(d.rglob('*')) if q.is_file() and q.name != 'manifest.json'}
            mine = {k: v for k, v in checkers.items() if k.startswith(n + '/')}
            (d / 'manifest.json').write_text(json.dumps(dict(head, **r, formula=formula, checkers=mine,
                                                             core_hours=round(r['core_s'] / 3600, 5), outputs=outputs), indent=1) + '\n')
        me = resource.getrusage(resource.RUSAGE_SELF); git = 1.0      # flat charge for git and pip freeze
        driver = me.ru_utime + me.ru_stime + git
        check = sum(r['core_s'] for r in checkers.values()); units = sum(r['core_s'] for r in rows.values())
        rec = dict(stage=stage, gate=gate, commit=head['commit'], code_sha256=code, finished_utc=lab.now(),
                   wall_s=round(time.monotonic() - t0 + .5, 2), core_s=round(units + check + driver, 2),
                   shared_core_s=round(driver + check + (units if stage in ('prepare', 'audit') else 0), 2),
                   units=list(rows.values()), checkers=good, **extra)
        with ledger.open('a') as f:
            f.write(json.dumps(rec) + '\n')
        signal.alarm(0)
    print(json.dumps({k: v for k, v in rec.items() if k != 'units'}, indent=1))
    print('total core_s', round(core0 + rec['core_s'], 2), 'of', CORE_ALL, '| total wall_s', round(wall0 + rec['wall_s'], 2),
          'of', WALL_ALL)


if __name__ == '__main__':
    if sys.argv[1] == 'unit':
        unit(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'hash':
        (HERE / 'inputs.json').write_text(json.dumps(input_hashes(), indent=1) + '\n')
    else:
        launch(sys.argv[2])
