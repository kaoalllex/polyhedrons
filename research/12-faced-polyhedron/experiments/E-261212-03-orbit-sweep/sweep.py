"""E-261212-03: one bounded baseline attempt for each of the 224 remaining inward orientation orbits (PLAN.md).
Encoder, cut loop, exact checks and old control groups come unchanged from E-261212-01/orient12.py, the checker loop and the
blocking test solver from E-261212-02/paired.py, the schedule from allocation.py. New here: the lane runner and the reconciliation.
Usage: sweep.py launch controls|target|audit     driver, each stage once
       sweep.py unit KIND OUTDIR [JSON]          one worker
       sweep.py hash                             write inputs.json"""
import contextlib, io, json, os, platform, resource, signal, subprocess, sys, time
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REVIEW = ROOT / 'reviews/strategy-review-2026-12-12b-checks'
PAIRED = ROOT / 'experiments/E-261212-02-paired-orientations'
sys.path[:0] = [str(HERE), str(PAIRED), str(REVIEW)]
import paired                                                # also puts the E-261212-01 encoder on the path, as `lab`
from allocation import CASES, LIMIT_NS, SECOND, SHARDS, allocate, allowance_ns
lab, sha, read = paired.lab, paired.sha, paired.read
RESULTS = HERE / 'results'
PARENTS = ('P1', 'P2')
OWN = ('sweep.py', 'allocation.py', 'PLAN.md', 'matrix.json', 'inputs.json', 'run.sh')
CORE_ALL, WALL_ALL = 1800, 600                               # owner's limits, all stages together
ROOM = dict(controls=240, target=1344, audit=216)            # core-s; audit shares its 216 with every driver and checker
MARGIN_NS = SECOND // 4                                      # kept inside every allowance for kill and reaping
HANG_NS = 5 * SECOND
EXPECTED = dict(small=9, planted=6, full64=1, partial=2)     # checks per old control unit
RV_SAT, RV_UNSAT = (dict(planes='RV', mask=240, bound=b) for b in (24, 20))


# ---- inputs ----
def input_hashes():
    files = set(paired.input_files()) | {str(p.relative_to(ROOT)) for p in (
        PAIRED / 'paired.py', *(REVIEW / f for f in ('archive.py', 'inventory.py', 'inventory.log', 'row_signs.py', 'row_signs.log')))}
    for p in PARENTS:
        files.add(str((PAIRED / f'results/prepare/select_{p}/selection.json').relative_to(ROOT)))
        for v in ('baseline', 'enhanced'):
            for f in ('checks.json', f'{p}_V64.json', f'{p}_V64.cells.json'):
                files.add(str((PAIRED / f'results/controls/full64_{p}/{v}/{f}').relative_to(ROOT)))
    return {f: sha(ROOT / f) for f in sorted(files)}


# ---- workers ----
def put(path, obj):
    """Atomic, so a kill never leaves a partial record."""
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj) + '\n'); tmp.replace(path)


def case(out, spec):
    """One fresh solver. The model is saved before anything else; its exact check is a separate job outside the case cap."""
    t0 = time.monotonic()
    a = lab.base.arrangement(lab.planes(spec['planes']))
    F = lab.Formula(a, spec['bound'], True, [spec['mask']])
    info = dict(spec, missing=[], status='STARTED', base_clauses=len(F.clauses), base_sha256=F.base_sha,
                build_wall=round(time.monotonic() - t0, 3))
    put(out / 'result.json', info)
    with (out / 'cuts.jsonl').open('w') as log:
        r, S = F.solve(log=log)
    if S is not None:
        put(out / 'model.cells.json', sorted(S))
        r['status'] = 'MODEL'
    put(out / 'result.json', dict(info, **r))


def check_model(out, spec):
    """Exact check of a saved model from its cells alone; writes candidate.json for verify_candidate.py."""
    rows = lab.planes(spec['planes']); a = lab.base.arrangement(rows)
    S = set(map(tuple, read(out / 'model.cells.json')))
    links = None
    with contextlib.suppress(ValueError, KeyError, StopIteration):
        links = lab.base.extract_links(a, S)
    V = sum(map(len, links.values())) // 3 if links else None
    good, ex, rec = lab.exact(a, rows, S, V) if V else (False, dict(error='no links'), None)
    if rec:
        put(out / 'candidate.json', rec)
    n = a.n * (a.n - 1) // 2
    put(out / 'check.json', dict(V=V, exact=ex, ok=bool(good and V <= spec['bound'] and len(ex['multiplicities']) == n
                                                       and min(ex['multiplicities'].values()) > 0)))


def inventory(ck, out, kind, parent):
    """Surviving masks with eligible counts, and full D2 orbits; `base` and `indep` share only the integer rows."""
    rows = lab.planes(parent)
    if kind == 'base':
        a = lab.base.arrangement(rows)
        weights = {q: len(paired.eligible(a, q)) for q in lab.screen(a)}
        turns = [[rows.index([s * x, t * y, s * t * z, d]) for x, y, z, d in rows] for s, t in product((1, -1), repeat=2)]
        move = lambda q, p: sum(1 << p[i] for i in range(12) if q >> i & 1)
    else:
        import inventory as review
        weights = review.inventory(rows)
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            review.check(parent)
        ck.add('archived counts', said.getvalue().splitlines() == [
            x for x in (REVIEW / 'inventory.log').read_text().splitlines() if x.startswith(parent)])
        turns = list(product((1, -1), repeat=2))

        def move(q, turn):                                   # turn the twelve inward half-spaces, then read the bits back
            s, t = turn
            half = {tuple((1 if q >> i & 1 else -1) * x for x in r) for i, r in enumerate(rows)}
            half = {(s * x, t * y, s * t * z, d) for x, y, z, d in half}
            plus = [tuple(r) in half for r in rows]
            assert all(p != (tuple(-x for x in r) in half) for p, r in zip(plus, rows))
            return sum(1 << i for i, p in enumerate(plus) if p)
    orbits = sorted({tuple(sorted({move(q, p) for p in turns})) for q in weights})
    ck.add('orbits partition the survivors', sorted(q for o in orbits for q in o) == sorted(weights), survivors=len(weights))
    put(out / 'inventory.json', dict(weights=sorted(weights.items()), orbits=orbits))


def allocation(ck, out, run):
    tables = {}
    for kind in ('base', 'indep'):
        data = {p: read(next(Path(run).glob(f'lane*/{kind}_{p}/inventory.json'))) for p in PARENTS}
        tables[kind] = ({p: {q: n for q, n in d['weights']} for p, d in data.items()},
                        {p: sorted(map(tuple, d['orbits'])) for p, d in data.items()})
    ck.add('same masks and eligible counts', tables['base'][0] == tables['indep'][0])
    ck.add('same orbits', tables['base'][1] == tables['indep'][1])
    shards = allocate(*tables['base'])
    ck.add('same allocation', shards == allocate(*tables['indep']))
    ranked = sorted((c for s in shards for c in s), key=lambda c: (c.parent, len(c.orbit), c.eligible, c.mask))
    ck.add('224 cases, 28 per shard', [len(s) for s in shards] == [CASES] * SHARDS and len(set(ranked)) == 224)
    put(out / 'allocation.json', [[dict(id=f'{c.parent}_q{c.mask:04d}', planes=c.parent, mask=c.mask, bound=lab.V_MAX,
                                       eligible=c.eligible, orbit=c.orbit, rank=ranked.index(c), shard=k, position=i)
                                  for i, c in enumerate(s)] for k, s in enumerate(shards)])


def signs(ck, parent):
    import row_signs
    said, log = io.StringIO(), (REVIEW / 'row_signs.log').read_text()
    with contextlib.redirect_stdout(said):
        row_signs.check(parent)
    cut = log.index('P2 ')
    ck.add('archived row-sign transcript', said.getvalue() == (log[:cut] if parent == 'P1' else log[cut:]))


def signs2(ck, parent, run):
    """The same transport check on the least size-two mask, a class no earlier control touched."""
    import row_signs
    q = min(c['mask'] for s in read(Path(run) / 'allocation/allocation.json') for c in s
            if c['planes'] == parent and len(c['orbit']) == 2)
    cells = set(map(tuple, read(PAIRED / f'results/controls/full64_{parent}/baseline/{parent}_V64.cells.json')))
    row_signs.trial(lab.planes(parent), cells, q)
    ck.add('size-two mask transported', True, mask=q)


def recheck(ck, shard):
    """Rebuild every attempted formula of a shard from the encoder and the saved cuts; every cut must separate its anchors."""
    first, hashes = {}, {}
    for c in read(RESULTS / 'controls/allocation/allocation.json')[shard]:
        d = RESULTS / f'target/shard{shard}/{c["id"]}'
        if not (d / 'result.json').exists():
            continue
        if c['planes'] not in first:
            a = lab.base.arrangement(lab.planes(c['planes'])); F = lab.Formula(a, lab.V_MAX, True, [0])
            first[c['planes']] = a, F.clauses[13:], [paired.audit.adjacency(g) for g in F.graphs]
        a, rest, graphs = first[c['planes']]
        r, F = read(d / 'result.json'), lab.Formula(a, lab.V_MAX, True, [c['mask']])
        ok = (F.clauses[1:13] == [[i + 1 if c['mask'] >> i & 1 else -i - 1] for i in range(12)] and F.clauses[13:] == rest
              and F.base_sha == r['base_sha256'] and all(r[k] == c[k] for k in ('planes', 'mask', 'bound')))
        batches = paired.complete_rounds(d / 'cuts.jsonl')
        for batch in batches:
            F.feed(batch)
        done = r['status'] != 'STARTED'
        ok = ok and (not done or (r['formula_sha256'], r['calls'] - 1, r['cuts']) ==
                     (F.hash.hexdigest(), len(batches), sum(map(len, batches))))
        ok = ok and all(paired.audit.separated(graphs, x) for b in batches for x in b)
        hashes[c['id']] = dict(ok=ok, complete=done, rounds=len(batches), cuts=sum(map(len, batches)), sha256=F.hash.hexdigest())
    ck.add(f'shard {shard} hashes and cuts', all(h['ok'] for h in hashes.values()), cases=hashes)


def unit(kind, out, arg=None):
    out, spec = Path(out), json.loads(arg) if arg else None
    if kind == 'hang':
        paired.hang(out); return
    resource.setrlimit(resource.RLIMIT_CPU, (90, 90))        # a worker orphaned by a lost driver still ends
    lab.load()
    if kind in ('case', 'check'):
        dict(case=case, check=check_model)[kind](out, spec); return
    ck = lab.Checks(out); head, _, parent = kind.partition('_')
    if head in ('base', 'indep'):
        inventory(ck, out, head, parent)
    elif head == 'small':
        lab.small(ck, out)
    elif head in EXPECTED:
        getattr(lab, head)(ck, out, parent)
    else:
        dict(allocation=lambda: allocation(ck, out, spec), signs=lambda: signs(ck, parent),
             signs2=lambda: signs2(ck, parent, spec), audit=lambda: recheck(ck, spec))[head]()
    good = ck.passed() and len(ck.rows) == EXPECTED.get(head, len(ck.rows)) > 0
    put(out / 'result.json', dict(unit=kind, status='PASS' if good else 'CONTROL-FAILED', checks=len(ck.rows)))


# ---- lane runner ----
def job(run, name, kind, spec=None, **more):
    d = run / name                                           # spec goes to the worker as JSON
    cmd = [sys.executable, str(Path(__file__).resolve()), 'unit', kind, str(d)] + ([json.dumps(spec)] if spec is not None else [])
    return dict(name=name, dir=d, cmd=cmd, spec=spec, **more)


def run_lanes(lanes, rows, room, deadline, stop_on):
    """Run each lane's jobs one after another, all lanes side by side. The allowance rule caps every job; a local cap gives
    UNKNOWN and the lane goes on. stop_on(job, row), `room` core-s or the wall `deadline` end everything. Fills rows by name
    (a job without a row was never started) and returns the stop reason."""
    env = dict(os.environ, OMP_NUM_THREADS='1', NUMBA_NUM_THREADS='1')
    done, spent, live, stop = [0] * len(lanes), [0] * len(lanes), {}, None

    def close(k, why, st, ru):
        p, start, cap, began, log = live.pop(k); log.close()
        p.returncode = os.waitstatus_to_exitcode(st)
        wall, cpu = time.monotonic_ns() - start, round((ru.ru_utime + ru.ru_stime) * SECOND)
        j = lanes[k][done[k]]; f = j['dir'] / 'result.json'
        if p.returncode == 0:                                # it ended by itself, even if the kill was already on its way
            why = 'exit'
        if (j['dir'] / 'model.cells.json').exists():
            status = 'MODEL'
        elif why == 'exit':
            status = read(f)['status'] if p.returncode == 0 and f.exists() else 'ERROR'
        else:
            status = 'UNKNOWN' if why == 'local cap' else 'INTERRUPTED'
        done[k] += 1; spent[k] += max(wall, cpu)
        rows[j['name']] = dict(status=status, ended_by=why, exit_status=p.returncode, lane=k, position=done[k] - 1,
                               allowance_ns=cap, wall_ns=wall, cpu_ns=cpu, charge_ns=max(wall, cpu), started_utc=began,
                               finished_utc=lab.now())
        print(j['name'], status, why, round(max(wall, cpu) / SECOND, 2), flush=True)
        return stop_on(j, rows[j['name']])

    def kill(k, why):
        pid = live[k][0].pid
        with contextlib.suppress(ProcessLookupError, PermissionError):   # it may only wait to be reaped
            os.killpg(pid, signal.SIGKILL)
        _, st, ru = os.wait4(pid, 0)
        return close(k, why, st, ru)

    try:
        while True:
            for k, lane in enumerate(lanes):
                if k in live or done[k] == len(lane):
                    continue
                j = lane[done[k]]; cap = min(allowance_ns(done[k], spent[k]), j.get('cap_ns', LIMIT_NS))
                if cap <= MARGIN_NS:                         # no time left on this shard: the rest stays NOT RUN
                    continue
                start, began = time.monotonic_ns(), lab.now()
                j['dir'].mkdir(parents=True); log = (j['dir'] / 'unit.log').open('w')
                live[k] = (subprocess.Popen(j['cmd'], stdout=log, stderr=subprocess.STDOUT, start_new_session=True, env=env,
                                            cwd=ROOT), start, cap, began, log)
            if not live:
                return stop
            time.sleep(.01)
            for k in list(live):
                p, start, cap = live[k][:3]
                pid, st, ru = os.wait4(p.pid, os.WNOHANG)
                if pid:
                    stop = close(k, 'exit', st, ru) or stop
                elif time.monotonic_ns() - start > cap - MARGIN_NS:
                    stop = kill(k, 'local cap') or stop
            if live and sum(spent) + sum(time.monotonic_ns() - v[1] for v in live.values()) > room * SECOND:
                stop = stop or 'core limit'
            if time.monotonic() > deadline and (live or any(d < len(l) for d, l in zip(done, lanes))):
                stop = stop or 'wall limit'
            if stop:
                for k in list(live):
                    kill(k, 'stopped: ' + stop)
                return stop
    finally:
        for k in list(live):
            kill(k, 'driver interrupted')


def verdict(names, rows, stop):
    """Exhaustion needs UNSAT-SOLVER from every name."""
    count = Counter(rows[n]['status'] if n in rows else 'NOT RUN' for n in names)
    said = f'stopped: {stop}' if stop else 'exhausted' if count == {'UNSAT-SOLVER': len(names)} else 'incomplete'
    return said, dict(sorted(count.items()))


def verify_models(run, jobs, rows, room, deadline):
    """Exact check and verify_candidate.py on every model; the status becomes MODEL-PASSES or DISCREPANCY. Returns core-s."""
    cost = 0
    for j in jobs:
        if rows.get(j['name'], {}).get('status') != 'MODEL':
            continue
        check = job(run, j['name'], 'check', j['spec'], checker=True, log=j['dir'] / 'check.log')
        one, _ = paired.run_jobs([check], 30, room - cost, deadline)
        cost += one[j['name']]['core_s']
        good, more = paired.check_objects([j['name']], run, room - cost, deadline)
        cost += sum(r['core_s'] for r in more.values())
        f = j['dir'] / 'check.json'
        passed = f.exists() and read(f)['ok'] and bool(good) and all(good.values())
        rows[j['name']].update(status='MODEL-PASSES' if passed else 'DISCREPANCY', checkers=good)
    return cost


# ---- stages ----
def controls(run, rows, room, deadline):
    """Returns (gate, checks, core-s of checkers)."""
    old = [['base_P1', 'small'], ['base_P2', 'signs_P1'], ['indep_P1', 'signs_P2'], ['indep_P2'], ['full64_P1'], ['full64_P2'],
           ['planted_P1', 'partial_P1'], ['planted_P2', 'partial_P2']]
    lanes = [[job(run, f'lane{k}/timeout', 'hang', cap_ns=HANG_NS, want='UNKNOWN'),
              job(run, f'lane{k}/sat', 'case', RV_SAT, want='MODEL'),
              job(run, f'lane{k}/unsat', 'case', RV_UNSAT, want='UNSAT-SOLVER')]
             + [job(run, f'lane{k}/{u}', u, want='PASS') for u in units] for k, units in enumerate(old)]
    unexpected = lambda j, r: None if r['status'] == j['want'] else f"{j['name']} {r['status']}"
    spent = lambda: sum(r['charge_ns'] for r in rows.values()) / SECOND
    checks, cost = {}, 0
    if stop := run_lanes(lanes, rows, room, deadline, unexpected):
        return f'FAIL: {stop}', checks, cost
    late = [job(run, 'allocation', 'allocation', str(run), want='PASS')]
    if stop := run_lanes([late], rows, room - spent(), deadline, unexpected):
        return f'FAIL: {stop}', checks, cost
    late = [[job(run, f'signs2_{p}', f'signs2_{p}', str(run), want='PASS')] for p in PARENTS]
    if stop := run_lanes(late, rows, room - spent(), deadline, unexpected):
        return f'FAIL: {stop}', checks, cost

    # a model on lane 0 must stop the blocked lanes and leave every second job unstarted
    halt = [[job(run, f'stop/lane{k}/first', *(('hang',) if k else ('case', RV_SAT))),
             job(run, f'stop/lane{k}/second', 'case', RV_UNSAT)] for k in range(SHARDS)]
    trial = {}
    stop = run_lanes(halt, trial, room - spent(), deadline, lambda j, r: 'model' if r['status'] == 'MODEL' else None)
    said, count = verdict([j['name'] for l in halt for j in l], trial, stop)
    rows.update(trial)
    checks['stop on a model'] = said == 'stopped: model' and count == {'INTERRUPTED': 7, 'MODEL': 1, 'NOT RUN': 8}

    for k, lane in enumerate(lanes):
        d, r = lane[0]['dir'], rows[lane[0]['name']]; pid = int((d / 'child.pid').read_text())
        with contextlib.suppress(ProcessLookupError):
            for _ in range(40):
                os.kill(pid, 0); time.sleep(.05)
            checks[f'lane {k} child left'] = False
        names = [j['name'] for j in lane]
        checks[f'lane {k} timeout, then both answers'] = (
            (d / 'solving').exists() and not (d / 'result.json').exists() and r['ended_by'] == 'local cap'
            and r['exit_status'] == -signal.SIGKILL and r['charge_ns'] <= r['allowance_ns'] and rows[names[2]]['lane'] == k
            and verdict([names[0], names[2]], rows, None)[0] == 'incomplete' and verdict([names[2]], rows, None)[0] == 'exhausted')
    models = [lane[1] for lane in lanes] + [halt[0][0]]
    cost = verify_models(run, models, rows, room - spent(), deadline)
    checks['nine models pass'] = all(rows[j['name']]['status'] == 'MODEL-PASSES' and read(j['dir'] / 'check.json')['V'] == 24
                                     for j in models)
    good, more = paired.check_objects([j['name'] for l in lanes for j in l[3:]], run, room - spent() - cost, deadline)
    cost += sum(r['core_s'] for r in more.values())
    checks['six control objects'] = len(good) == 6 and all(good.values())
    return 'PASS' if all(checks.values()) else 'FAIL: ' + ', '.join(k for k, v in checks.items() if not v), checks, cost


def target(run, plan, rows, room, deadline, reserve):
    lanes = [[job(run, f"shard{k}/{c['id']}", 'case', {x: c[x] for x in ('planes', 'mask', 'bound')}) for c in shard]
             for k, shard in enumerate(plan)]
    stop = run_lanes(lanes, rows, room, deadline, lambda j, r: None if r['status'] in ('UNSAT-SOLVER', 'UNKNOWN')
                     else f"{j['name']} {r['status']}")
    flat = [j for l in lanes for j in l]
    cost = verify_models(run, flat, rows, reserve, deadline + 60)
    return verdict([j['name'] for j in flat], rows, stop)[0], cost


def reconcile(run, plan, rows, gate):
    """One record per registered case, whatever happened to it, and the counts by parent and orbit size."""
    cases, table = [], {}
    for c in (c for shard in plan for c in shard):
        name = f"shard{c['shard']}/{c['id']}"; d = run / name
        r = dict(rows.get(name) or dict(status='NOT RUN', ended_by=gate))
        assert name not in rows or (r['lane'], r['position']) == (c['shard'], c['position'])
        if (d / 'result.json').exists():
            info = read(d / 'result.json')
            r.update({k: info[k] for k in ('V', 'build_wall', 'solve_wall', 'base_sha256', 'formula_sha256') if k in info})
        if (d / 'cuts.jsonl').exists():
            rounds = paired.complete_rounds(d / 'cuts.jsonl')
            r.update(cut_rounds=len(rounds), cuts=sum(map(len, rounds)))
        cases.append(dict(c, **r))
        table.setdefault(f"{c['planes']} size {len(c['orbit'])}", Counter())[r['status']] += 1
    ids = {c['id'] for c in cases}
    assert len(ids) == len(cases) == 224 and {n.split('/')[1] for n in rows} <= ids
    summary = {k: dict(cases=sum(v.values()), attempted=sum(v.values()) - v['NOT RUN'], decided=v['UNSAT-SOLVER'] + v['MODEL-PASSES'],
                       **v) for k, v in sorted(table.items())}
    (run / 'cases.jsonl').write_text(''.join(json.dumps(c) + '\n' for c in cases))
    (run / 'summary.json').write_text(json.dumps(summary, indent=1) + '\n')
    return summary


def launch(stage):
    t0 = time.monotonic()
    for s in (signal.SIGTERM, signal.SIGHUP, signal.SIGALRM):
        signal.signal(s, paired.interrupted)
    ledger = RESULTS / 'budget.jsonl'
    past = [json.loads(x) for x in ledger.read_text().splitlines()]
    core0, wall0, code = sum(p['core_s'] for p in past), sum(p['wall_s'] for p in past), sha(__file__)
    inputs = input_hashes()
    assert inputs == read(HERE / 'inputs.json'), 'an input changed since the pre-registration'
    for f in OWN:
        assert not lab.git('status', '--porcelain', '--', str(HERE / f)), f'{f} is not committed'
    plan = None
    if stage != 'controls':
        gate = next(p for p in past if p['stage'] == 'controls')
        assert gate['gate'] == 'PASS' and gate['code_sha256'] == code, 'control gate not passed with this code'
        f = RESULTS / 'controls/allocation/allocation.json'
        assert not lab.git('status', '--porcelain', '--', str(f)) and sha(f) == gate['allocation_sha256'], 'allocation not frozen'
        plan = read(f); inputs['allocation.json'] = sha(f)
    shared = sum(p['shared_core_s'] for p in past)
    left = CORE_ALL - core0 - 5                              # 5 s for the driver itself
    room = dict(controls=min(ROOM['controls'], left), target=ROOM['target'], audit=min(ROOM['audit'] - shared, left))[stage]
    assert stage != 'target' or left >= ROOM['target'] + 40, 'not enough core budget for eight full shards'
    end = t0 + WALL_ALL - wall0
    need = dict(controls=60, target=260, audit=30)[stage]
    assert end - t0 > need, 'not enough wall budget'
    signal.alarm(int(end - time.monotonic()) - 6)
    deadline = end - 12 - (60 if stage == 'target' else 0)   # 60 s of wall kept for the exact check of a model
    run = RESULTS / stage; run.mkdir()                       # a stage runs once and is never overwritten
    freeze = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True, timeout=20).stdout
    (run / 'pip-freeze.txt').write_text(freeze)
    head = dict(experiment=HERE.name, stage=stage, commit=lab.git('rev-parse', 'HEAD'),
                branch=lab.git('rev-parse', '--abbrev-ref', 'HEAD'),
                tracked_changes=lab.git('status', '--porcelain', '--untracked-files=no').splitlines(), workers=1,
                host=' '.join((platform.system(), platform.release(), platform.machine())), cpus=os.cpu_count(),
                python=platform.python_version(), **{f'{Path(f).stem}_sha256': sha(HERE / f) for f in OWN},
                pip_freeze_sha256=sha(run / 'pip-freeze.txt'), inputs=inputs)
    rows, extra, gate, cost = {}, {}, 'driver interrupted', 0
    try:
        if stage == 'controls':
            gate, extra['checks'], cost = controls(run, rows, room, deadline)
        elif stage == 'target':
            gate, cost = target(run, plan, rows, room, deadline, left - ROOM['target'])
        else:
            jobs = [dict(job(run, f'shard{k}', 'audit', k), log=run / f'shard{k}/unit.log') for k in range(SHARDS)]
            for j in jobs:
                j['dir'].mkdir()
            units, stop = paired.run_jobs(jobs, 60, room, deadline)
            rows.update({n: dict(r, charge_ns=round(r['core_s'] * SECOND)) for n, r in units.items()})
            gate = 'PASS' if not stop and [r['status'] for r in rows.values()] == ['PASS'] * SHARDS else f'FAIL: {stop}'
    finally:
        if stage == 'controls' and (f := run / 'allocation/allocation.json').exists():
            extra['allocation_sha256'] = sha(f)
        if stage == 'target':
            extra['summary'] = reconcile(run, plan, rows, gate)
        for f in run.rglob('unit.log'):
            if not f.stat().st_size:
                f.unlink()
        for d in sorted(p for p in run.iterdir() if p.is_dir()):         # after the last checker, so transcripts are covered
            mine = {n: r for n, r in rows.items() if n.split('/')[0] == d.name}
            files = {str(q.relative_to(d)): sha(q) for q in sorted(d.rglob('*')) if q.is_file()}
            charge = sum(r['charge_ns'] for r in mine.values()) / SECOND
            put(d / 'manifest.json', dict(head, core_hours=round(charge / 3600, 6), gate=gate, units=mine, outputs=files))
        me = resource.getrusage(resource.RUSAGE_SELF)
        driver = me.ru_utime + me.ru_stime + 1               # flat second for git and pip freeze
        units = sum(r['charge_ns'] for r in rows.values()) / SECOND
        rec = dict(stage=stage, gate=gate, commit=head['commit'], code_sha256=code, finished_utc=lab.now(),
                   wall_s=round(time.monotonic() - t0 + .5, 2), core_s=round(units + cost + driver, 2),
                   shared_core_s=round(driver + (units if stage == 'audit' else 0) + (cost if stage == 'target' else 0), 2),
                   units=len(rows), **extra)
        with ledger.open('a') as f:
            f.write(json.dumps(rec) + '\n')
        signal.alarm(0)
    print(json.dumps(rec, indent=1))
    print('total core_s', round(core0 + rec['core_s'], 2), 'of', CORE_ALL, '| total wall_s', round(wall0 + rec['wall_s'], 2),
          'of', WALL_ALL)


if __name__ == '__main__':
    if sys.argv[1] == 'unit':
        unit(*sys.argv[2:5])
    elif sys.argv[1] == 'hash':
        (HERE / 'inputs.json').write_text(json.dumps(input_hashes(), indent=1) + '\n')
    else:
        assert sys.argv[1] == 'launch' and sys.argv[2] in ROOM
        launch(sys.argv[2])
