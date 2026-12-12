"""E-261212-01: ordered inward-orientation encoder, controls and the eight target units (PLAN.md).
Adapted from reviews/strategy-review-2026-12-10-codex-checks (530c142d): same cell, edge and vertex literals; new here are
the upper vertex bound, the fixed mask as unit clauses, the saved cuts and the formula hashes.
Usage: orient12.py launch controls|target     driver with external kill timers and the shared budget
       orient12.py unit NAME OUTDIR           one worker (NAME: a key of CONTROLS, or shard0..shard7)"""
import contextlib, datetime, hashlib, io, itertools as it, json, os, platform, signal, subprocess, sys, time
from collections import Counter
from functools import reduce
from operator import and_
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OLD = ROOT / 'experiments/E-261209-01-genus-reduction-patches'
INDEP = ROOT / 'experiments/E-261103-05-s5-symmetric-solid-first/verify_independent.py'
INDEP_SHA = '4699042ea18cc391ddcf5b9a5f2dded08fcf5e6837f32829386b809e38deeff2'
MASKS = (0, 15, 240, 255)
SHARDS = [(p, m) for p in ('P1', 'P2') for m in MASKS]
MISSING = ((0, 11), (2, 4))
V_MAX = 60
# seconds: per control, per target unit, controls in total, everything in total, wall in total
CAP_CONTROL, CAP_TARGET, CORE_CONTROLS, CORE_ALL, WALL_ALL = 60, 150, 360, 1800, 600


def load():
    global base, Tables, Builder, verify, Solver, CardEnc, EncType
    sys.path[:0] = [str(ROOT / 'code'), str(INDEP.parent)]
    import pilot as base
    from solid_fast import Tables
    from geomsat import Builder
    from ladder_exact import verify
    from pysat.solvers import Solver
    from pysat.card import CardEnc, EncType


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---- encoder ----
def screen(a, missing=()):
    """Masks (bit i = positive side of plane i is inward) that leave every required line an eligible segment."""
    n, N = a.n, 1 << a.n
    full = (1 << N) - 1
    pos = [sum(1 << q for q in range(N) if q >> i & 1) for i in range(n)]
    side = lambda i, s: pos[i] if s == 1 else ~pos[i] & full
    ok = {c: full if c in a.bounded else 0 for c in a.cells}
    edges = [(c, d, side(i, d[i])) for c in sorted(a.bounded) for i in range(n)
             if (d := c[:i] + (-c[i],) + c[i + 1:]) in ok]
    for _ in range(n):
        for c, d, inward in edges:
            ok[c] &= ok[d] | ~inward
    lines = []
    for (i, j), segs in a.ones.items():
        line = 0
        for sv, _, _ in segs:
            w = list(sv)
            for w[i], w[j] in it.product((-1, 1), repeat=2):
                line |= ok[tuple(w)] & side(i, w[i]) & side(j, w[j])
        if (i, j) not in missing:
            lines.append(line)
    left = reduce(and_, lines)
    return [m for m in range(N) if left >> m & 1]


def invariant(rows, masks):
    for i in range(0, len(rows), 4):
        x, y, z, d = rows[i]
        assert {tuple(r) for r in rows[i:i + 4]} == {(s * x, t * y, s * t * z, d) for s in (-1, 1) for t in (-1, 1)}
    return [q for q in masks if all((q >> i) & 15 in (0, 15) for i in range(0, len(rows), 4))]


class Formula:
    """Necessary conditions for an embedded cubic surface on the planes of `a`; V equals or is at most `bound`."""
    def __init__(self, a, bound, upper, masks, missing=()):
        T = Tables(a); C = Builder(a.n); add = C.clauses.append
        self.cells, self.masks, self.n = T.cells, list(masks), a.n
        c = [C.new() for _ in T.cells] + [-C.T]                  # index -1 is the exterior
        if len(self.masks) == 1:
            for i in range(a.n):
                add([i + 1 if self.masks[0] >> i & 1 else -(i + 1)])
        else:
            for m in sorted(set(range(1 << a.n)) - set(self.masks)):
                add([-(i + 1) if m >> i & 1 else i + 1 for i in range(a.n)])
        b = []
        for i, u, d in zip(T.fplane, T.fup, T.fdn):
            q = int(i) + 1
            add([-q, -c[d], c[u]]); add([q, -c[u], c[d]])        # occupancy may only rise towards the inward side
            b.append(C.XOR(c[d], c[u]))
        e = []
        for (r, s), (t, u) in zip(T.FX, T.FY):
            lit, also = C.XOR(b[r], b[s]), C.XOR(b[t], b[u])
            add([-lit, also]); add([lit, -also]); e.append(lit)
        verts = {t: C.new() for t in a.P}
        through = {t: [] for t in a.P}
        self.graphs = [[] for _ in range(a.n)]
        j = 0
        for (x, y), seq in a.ones.items():
            edge = e[j:j + len(seq)]; j += len(seq)
            if (x, y) in missing:
                for lit in edge:
                    add([-lit])
            else:
                add(edge)
            points = [tuple(sorted((x, y, z))) for z in [s[1] for s in seq] + [seq[-1][2]]]
            for u, v, l in zip(points, points[1:], edge):
                self.graphs[x].append((u, v, l)); self.graphs[y].append((u, v, l))
            for t, left, right in zip(points, [-C.T] + edge, edge + [-C.T]):
                w = C.XOR(left, right)
                add([-w, verts[t]]); add([w, -verts[t]])
                through[t].append(C.AND([left, right]))
        for ls in through.values():
            for u, v in it.combinations(ls, 2):
                add([-u, -v])
        self.verts = list(verts.values())
        card = CardEnc.atmost if upper else CardEnc.equals
        self.clauses = C.clauses + card(self.verts, bound=bound, top_id=C.nv, encoding=EncType.totalizer).clauses
        self.c = c[:-1]
        self.start_hash()
        self.base_sha = self.hash.hexdigest()

    def start_hash(self):
        self.hash = hashlib.sha256()
        self.feed(self.clauses)

    def feed(self, clauses):
        for cl in clauses:
            self.hash.update((' '.join(map(str, cl)) + ' 0\n').encode())

    def cuts(self, M):
        """A simple face has one boundary cycle: two selected parts need a selected segment between them."""
        for g in self.graphs:
            active = [(u, v, l) for u, v, l in g if l in M]
            rem = {x for u, v, _ in active for x in (u, v)}
            while rem:
                part = {min(rem)}
                while (out := part | {z for u, v, _ in active if u in part or v in part for z in (u, v)}) != part:
                    part = out
                rem -= part
                if rem:
                    yield ([-next(l for u, v, l in active if u in part), -next(l for u, v, l in active if u in rem)]
                           + [l for u, v, l in g if (u in part) != (v in part)])

    def fix(self, S):
        return [v if k in S else -v for k, v in zip(self.cells, self.c)]

    def solve(self, fixed=(), extra=(), log=None):
        """SAT only for a model without a pending cut. Several masks are tried in order as assumptions."""
        t0, ncut, calls = time.monotonic(), 0, 0
        out = lambda **k: dict(k, cuts=ncut, calls=calls, solve_wall=round(time.monotonic() - t0, 3),
                               clauses=len(self.clauses), base_sha256=self.base_sha,
                               formula_sha256=self.hash.hexdigest())
        self.start_hash(); self.feed(extra); self.feed([l] for l in fixed)
        with Solver(name='cadical195', bootstrap_with=self.clauses + list(extra)) as solver:
            for m in self.masks:
                signs = [] if len(self.masks) == 1 else [i + 1 if m >> i & 1 else -(i + 1) for i in range(self.n)]
                while True:
                    calls += 1
                    if not solver.solve(assumptions=signs + list(fixed)):
                        break
                    M = set(solver.get_model())
                    bad = list(self.cuts(M))
                    if not bad:
                        return out(status='SAT', mask=m, V=sum(v in M for v in self.verts)), \
                            {k for k, v in zip(self.cells, self.c) if v in M}
                    ncut += len(bad); solver.append_formula(bad); self.feed(bad)
                    if log:
                        log.write(json.dumps(bad) + '\n'); log.flush()
        return out(status='UNSAT-SOLVER', masks=len(self.masks)), None


# ---- exact checks ----
def independent(record, V):
    """The standalone rational checker of E-261103-05 with only its expected counts changed."""
    assert sha(INDEP) == INDEP_SHA, 'review the changed checker before adapting it'
    text, n = INDEP.read_text(), len(record['planes'])
    for old, new in (('n == 8 and', f'n == {n} and'), ('(24, 36, 8, -4)', str((V, 3 * V // 2, n, n - V // 2)))):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    ns = {'__name__': 'independent'}
    exec(compile(text, str(INDEP), 'exec'), ns)
    try:
        r = ns['check'](json.loads(json.dumps(record)))
        return dict(verdict=r['verdict'], V_E_F_chi=r['V_E_F_chi'], genus=r['genus'])
    except (ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        return dict(verdict='REJECT', error=str(exc))


def exact(a, rows, S, V, missing=()):
    """(all conditions hold, summary, {planes, links}) for a selected set of cells."""
    try:
        links = base.extract_links(a, S)
    except (ValueError, KeyError, StopIteration) as exc:
        return False, dict(error=repr(exc)), None
    rec = dict(planes=base.integer_planes(rows), links=links)
    g = verify(rec['planes'], links, require_all_pairs=False)
    mult = {(i, j): links[i].count(j) for i, j in it.combinations(range(a.n), 2)}
    gaps = tuple(p for p, m in mult.items() if not m)
    ind = None if missing else independent(rec, V)
    good = (bool(g['EMBEDDED']) and gaps == tuple(missing) and sum(mult.values()) == 3 * V // 2
            and tuple(g['V_E_F_chi']) == (V, 3 * V // 2, a.n, a.n - V // 2)
            and (missing or ind['verdict'] == 'ACCEPT'))
    return bool(good), dict(EMBEDDED=bool(g['EMBEDDED']), V_E_F_chi=list(g['V_E_F_chi']), cells=len(S), missing=gaps,
                            multiplicities={f'{i},{j}': m for (i, j), m in mult.items()},
                            histogram=dict(sorted(Counter(mult.values()).items())), independent=ind), rec


# ---- units ----
def planes(name):
    if name == 'RV':
        with contextlib.redirect_stdout(io.StringIO()):
            import control_rost_vigh as rv
        return rv.build()[0]
    if name == 'Szilassi':
        src = ROOT / 'experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json'
        return [[round(1e9 * x) for x in h] for h in json.loads(src.read_text())['planes']]
    return json.loads((ROOT / f'witnesses/external_s1_g11/{name}.json').read_text())['planes']


class Checks:
    def __init__(self, out):
        self.out, self.rows = out, []

    def add(self, name, ok, **info):
        self.rows.append(dict(check=name, ok=bool(ok), **info))
        (self.out / 'checks.json').write_text(json.dumps(self.rows, indent=1) + '\n')
        print(name, 'ok' if ok else 'FAILED', json.dumps({k: info.get(k) for k in ('status', 'V', 'mask', 'solve_wall')}),
              flush=True)
        return bool(ok)

    def passed(self):
        return all(r['ok'] for r in self.rows)


def save(out, name, rec, S):
    (out / f'{name}.json').write_text(json.dumps(rec) + '\n')
    (out / f'{name}.cells.json').write_text(json.dumps(sorted(S)) + '\n')


def discover(ck, out, name, rows, V, order, missing=()):
    a = base.arrangement(rows)
    r, S = Formula(a, V, False, order, missing).solve()
    if S is None:
        ck.add(f'{name} recover V={V}', False, **r); return a, None
    good, ex, rec = exact(a, rows, S, V, missing)
    if rec:
        save(out, f'{name}_V{V}', rec, S)
    ck.add(f'{name} recover V={V}', good and r['V'] == V, **r, exact=ex)
    return a, S


def rv_controls(ck, out):
    """SAT and UNSAT controls through the target encoder (one mask, upper bound); every shard runs them."""
    rows = planes('RV'); a = base.arrangement(rows)
    r, S = Formula(a, 24, True, [240]).solve()
    good, ex, _ = exact(a, rows, S, r['V']) if S else (False, None, None)
    ck.add('RV mask 240 V<=24 SAT', good and r['V'] == 24, **r, exact=ex)
    r, S = Formula(a, 20, True, [240]).solve()
    ck.add('RV mask 240 V<=20 UNSAT', S is None, **r)


def small(ck, out):
    rows = planes('Szilassi'); a = base.arrangement(rows)
    discover(ck, out, 'Szilassi', rows, 14, screen(a))
    rows = planes('RV'); a = base.arrangement(rows); masks = screen(a); inv = invariant(rows, masks)
    ck.add('RV invariant masks', inv == [0, 240] and len(masks) == 16, masks=inv, survivors=len(masks))
    _, S = discover(ck, out, 'RV', rows, 24, inv + sorted(set(masks) - set(inv)))
    r, M = Formula(a, 20, False, masks).solve()
    ck.add('RV reject V=20', M is None, **r)
    if S:
        for bound, want in ((26, 'SAT'), (24, 'SAT'), (22, 'UNSAT-SOLVER')):     # 26 tests strict slack
            F = Formula(a, bound, True, masks); r, _ = F.solve(fixed=F.fix(S))
            ck.add(f'RV fixed V=24, bound {bound}', r['status'] == want, **r)
    rv_controls(ck, out)


def planted(ck, out, name):
    sys.path.insert(0, str(OLD))
    import nesting
    src = ROOT / f'literature/fransys-face-neighborly-polyhedra/{name}.json'
    a, T, h, parent, _, _ = nesting.setup(str(src))
    ck.add(f'{name} source planes equal the witness', h == planes(name), cells=len(parent))
    masks = screen(a); inv = invariant(h, masks)
    ck.add(f'{name} invariant masks', inv == list(MASKS) and len(masks) == {'P1': 404, 'P2': 434}[name], masks=inv,
           survivors=len(masks))
    F = Formula(a, 64, False, masks); r, S = F.solve(fixed=F.fix(parent))
    ck.add(f'{name} planted, natural five-run cap', S == parent, **r)
    three = []
    for i, g in enumerate(F.graphs):
        for j in range(i + 1, a.n):
            es = [l for u, v, l in g if j in u and j in v]
            assert len(es) == 9
            three += [[-es[k] for k in idx] + [es[k - 1] for k in idx if k] for idx in it.combinations(range(9), 4)]
    r, S = F.solve(fixed=F.fix(parent), extra=three)
    ck.add(f'{name} planted, at most three runs', S is None, **r)
    for bound, want in ((64, parent), (V_MAX, None)):
        F = Formula(a, bound, True, masks); r, S = F.solve(fixed=F.fix(parent))
        ck.add(f'{name} planted V=64, bound {bound}', S == want, **r)


def full64(ck, out, name):
    rows = planes(name); a = base.arrangement(rows); masks = screen(a); inv = invariant(rows, masks)
    discover(ck, out, name, rows, 64, inv + sorted(set(masks) - set(inv)))


def partial(ck, out, name):
    rows = planes(name); a = base.arrangement(rows); masks = screen(a, MISSING); inv = invariant(rows, masks)
    _, S = discover(ck, out, name + '_partial', rows, 60, inv + sorted(set(masks) - set(inv)), MISSING)
    if S:
        F = Formula(a, V_MAX, True, masks, MISSING); r, M = F.solve(fixed=F.fix(S))
        ck.add(f'{name} partial fixed, bound {V_MAX}, own pairs', M == S, **r)


CONTROLS = {'small': small}
for _n in ('P1', 'P2'):
    for _f in (planted, full64, partial):
        CONTROLS[f'{_f.__name__}_{_n}'] = lambda ck, out, f=_f, n=_n: f(ck, out, n)


def target(out, k):
    name, mask = SHARDS[k]
    res = dict(shard=k, planes=name, mask=mask, bound=V_MAX, missing=[])
    ck = Checks(out); rv_controls(ck, out)
    if not ck.passed():
        return dict(res, status='CONTROL-FAILED')
    rows = planes(name); a = base.arrangement(rows)
    if mask not in screen(a):
        return dict(res, status='CONTROL-FAILED', why='mask does not survive the screen')
    F = Formula(a, V_MAX, True, [mask])
    (out / 'formula.json').write_text(json.dumps(dict(res, clauses=len(F.clauses), base_sha256=F.base_sha)) + '\n')
    with (out / 'cuts.jsonl').open('w') as log:
        r, S = F.solve(log=log)
    res.update(r)
    if S is None:
        return res
    good, ex, rec = exact(a, rows, S, r['V'])
    (out / 'model.cells.json').write_text(json.dumps(sorted(S)) + '\n')
    if rec:
        (out / 'candidate.json').write_text(json.dumps(rec) + '\n')
    return dict(res, status='MODEL-PASSES' if good and r['V'] <= V_MAX else 'DISCREPANCY', exact=ex)


def unit(name, out):
    out = Path(out); load()
    if name.startswith('shard'):
        res = target(out, int(name[5:]))
    else:
        ck = Checks(out); CONTROLS[name](ck, out)
        res = dict(unit=name, status='PASS' if ck.passed() else 'CONTROL-FAILED')
    (out / 'result.json').write_text(json.dumps(res, indent=1) + '\n')
    print(json.dumps({k: v for k, v in res.items() if k != 'exact'}))


# ---- driver ----
def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%FT%TZ')


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True).stdout.strip()


def launch(stage):
    t0 = time.monotonic()
    ledger = HERE / 'results/budget.jsonl'; ledger.parent.mkdir(exist_ok=True)
    past = [json.loads(x) for x in ledger.read_text().splitlines()] if ledger.exists() else []
    core0, wall0, code = sum(p['core_s'] for p in past), sum(p['wall_s'] for p in past), sha(__file__)
    if stage == 'target':
        last = [p for p in past if p['stage'] == 'controls'][-1:]
        assert last and last[0]['gate'] == 'PASS' and last[0]['code_sha256'] == code, 'control gate not passed'
        assert not any(p['stage'] == 'target' for p in past), 'the target stage runs once'
        names, cap, room = [f'shard{k}' for k in range(8)], CAP_TARGET, CORE_ALL - core0
    else:
        names, cap, room = list(CONTROLS), CAP_CONTROL, CORE_CONTROLS - core0
    run = HERE / 'results' / (stage if stage == 'target' else f"controls{1 + sum(p['stage'] == stage for p in past)}")
    run.mkdir()                                              # never overwrite a recorded run
    env = dict(os.environ, OMP_NUM_THREADS='1', NUMBA_NUM_THREADS='1')
    head = dict(experiment=HERE.name, stage=stage, commit=git('rev-parse', 'HEAD'), branch=git('rev-parse', '--abbrev-ref', 'HEAD'),
                tracked_changes=git('status', '--porcelain', '--untracked-files=no').splitlines(), workers=1,
                host=' '.join((platform.system(), platform.release(), platform.machine())), cpus=os.cpu_count(),
                python=platform.python_version(), code_sha256=code, cap_s=cap,
                inputs={p: sha(ROOT / f'witnesses/external_s1_g11/{p}.json') for p in ('P1', 'P2')})
    (run / 'pip-freeze.txt').write_text(subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True,
                                                       text=True).stdout)
    live, rows = {}, {}

    def close(name, why, cpu):
        p, start, began, d, log = live.pop(name); log.close()
        wall = time.monotonic() - start
        f = d / 'result.json'
        status = json.loads(f.read_text())['status'] if why == 'exit' and p.returncode == 0 and f.exists() else \
            'UNKNOWN' if why != 'exit' else 'ERROR'
        rows[name] = dict(unit=name, status=status, ended_by=why, exit_status=p.returncode, wall_s=round(wall, 2),
                          cpu_s=round(cpu, 2), core_s=round(max(wall, cpu), 2))
        cuts = d / 'cuts.jsonl'
        if cuts.exists():
            rows[name]['cut_rounds'] = sum(1 for _ in cuts.open())
        files = {q.name: sha(q) for q in sorted(d.iterdir()) if q.name != 'manifest.json'}
        (d / 'manifest.json').write_text(json.dumps(dict(head, **rows[name], started_utc=began, finished_utc=now(),
                                                         core_hours=round(rows[name]['core_s'] / 3600, 5),
                                                         outputs=files), indent=1) + '\n')
        print(rows[name], flush=True)

    def kill(name, why):
        p = live[name][0]
        os.killpg(p.pid, signal.SIGKILL)
        _, st, ru = os.wait4(p.pid, 0); p.returncode = os.waitstatus_to_exitcode(st)
        close(name, why, ru.ru_utime + ru.ru_stime)

    stop = None
    try:
        for name in names:
            d = run / name; d.mkdir(); log = (d / 'unit.log').open('w')
            p = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), 'unit', name, str(d)], stdout=log,
                                 stderr=subprocess.STDOUT, start_new_session=True, env=env, cwd=ROOT)
            live[name] = (p, time.monotonic(), now(), d, log)
        while live:
            time.sleep(.05)
            for name in list(live):
                pid, st, ru = os.wait4(live[name][0].pid, os.WNOHANG)
                if pid:
                    live[name][0].returncode = os.waitstatus_to_exitcode(st)
                    close(name, 'exit', ru.ru_utime + ru.ru_stime)
                    if stage == 'target' and rows[name]['status'] != 'UNSAT-SOLVER':
                        stop = stop or f"{name} {rows[name]['status']}"
                elif time.monotonic() - live[name][1] > cap:
                    kill(name, 'unit cap')
            used = sum(r['core_s'] for r in rows.values()) + sum(time.monotonic() - v[1] for v in live.values())
            if used > room - 5 or wall0 + time.monotonic() - t0 > WALL_ALL - 15:
                stop = stop or 'shared budget'
            if stop:
                for name in list(live):
                    kill(name, 'stopped: ' + stop)
    finally:
        for name in list(live):
            kill(name, 'driver interrupted')
    checker = {}
    for name in names:                                       # the repository's entry point on every saved object
        d = run / name
        for f in sorted(set(d.glob('*_V*.json')) | set(d.glob('candidate.json'))):
            if f.name.endswith('.cells.json'):
                continue
            V = json.loads((d / 'result.json').read_text()).get('V') if f.name == 'candidate.json' else None
            for flags in [['--all-pairs']] + ([['--target', 'S0']] if V == 44 else []):
                q = subprocess.run([sys.executable, str(ROOT / 'verification/verify_candidate.py'), str(f), *flags],
                                   capture_output=True, text=True)
                with (d / 'verify.checker.log').open('a') as log:
                    log.write(f'$ verify_candidate.py {f.name} {" ".join(flags)}\n{q.stdout}{q.stderr}exit {q.returncode}\n')
                checker[f'{name}/{f.name} {" ".join(flags)}'] = q.returncode
    if stage == 'controls':
        want = {k: int('_partial_' in k) for k in checker}   # only the partial records must fail all-pairs
        good = all(r['status'] == 'PASS' for r in rows.values()) and checker == want and len(checker) == 6
        gate = 'PASS' if good else 'FAIL'
    else:
        gate = stop or 'exhausted'
    me = os.times()
    units, driver = sum(r['core_s'] for r in rows.values()), me.user + me.system + me.children_user + me.children_system
    driver = max(0, driver - sum(r['cpu_s'] for r in rows.values()))
    rec = dict(stage=stage, run=run.name, gate=gate, code_sha256=code, commit=head['commit'], finished_utc=now(),
               wall_s=round(time.monotonic() - t0, 2), core_s=round(units + driver, 2), driver_core_s=round(driver, 2),
               units=[rows[n] for n in names], checker_exit=checker)
    with ledger.open('a') as f:
        f.write(json.dumps(rec) + '\n')
    print(json.dumps({k: v for k, v in rec.items() if k != 'units'}, indent=1))
    print('total core_s', round(core0 + rec['core_s'], 2), 'of', CORE_ALL, '| total wall_s', round(wall0 + rec['wall_s'], 2),
          'of', WALL_ALL)


if __name__ == '__main__':
    if sys.argv[1] == 'unit':
        unit(sys.argv[2], sys.argv[3])
    else:
        assert sys.argv[1] == 'launch' and sys.argv[2] in ('controls', 'target')
        launch(sys.argv[2])
