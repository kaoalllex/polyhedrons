"""Read the E-261212-02 archive, recompute the paired gate and audit coverage.
No solver calls. Run in the research environment with assertions enabled.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
LAB = ROOT / 'experiments/E-261212-02-paired-orientations'
RESULTS = LAB / 'results'


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def manifest_check():
    runs = [json.loads(row) for row in (RESULTS / 'budget.jsonl').read_text().splitlines()]
    assert [(r['stage'], r['gate']) for r in runs] == [
        ('precommit', 'none'), ('prepare', 'PASS'), ('controls', 'PASS'),
        ('target', 'exhausted'), ('audit', 'PASS')]
    inputs = read(LAB / 'inputs.json')
    assert all(sha(ROOT / f) == h for f, h in inputs.items())
    print('hashed input files', len(inputs))
    expected = dict(prepare='f541464a', controls='f541464a', target='a112245b', audit='a112245b')
    n = files = 0
    units = {}
    for run in runs[1:]:
        stage = run['stage']
        root = RESULTS / stage
        assert run['commit'].startswith(expected[stage])
        assert sha(LAB / 'paired.py') == run['code_sha256']
        for unit in run['units']:
            d = root / unit['unit']
            m = read(d / 'manifest.json')
            assert all(m[key] == value for key, value in unit.items())
            assert all(Path(x).name in {'power.log', 'budget.jsonl'} for x in m['tracked_changes'])
            assert m['workers'] == 1 and m['commit'] == run['commit']
            assert m['code_sha256'] == run['code_sha256']
            assert m['plan_sha256'] == sha(LAB / 'PLAN.md')
            assert m['pip_freeze_sha256'] == sha(root / 'pip-freeze.txt')
            assert m['status'] == ('UNSAT-SOLVER' if stage == 'target' else 'PASS')
            assert all(m['inputs'][f] == h for f, h in inputs.items())
            for f, h in m['inputs'].items():
                if f not in inputs:
                    assert sha(RESULTS / 'prepare' / f) == h
            assert len(m['inputs']) == len(inputs) + (4 if stage in ('target', 'audit') else 0)
            assert m['outputs'] == {str(p.relative_to(d)): sha(p) for p in d.rglob('*')
                                    if p.is_file() and p.name != 'manifest.json'}
            files += len(m['outputs'])
            n += 1
            units[m['unit']] = m
    assert n == len(units) == 22
    print('manifests', n, 'hashed outputs', files)
    print('core-s / shared / wall-s', *(round(sum(x[k] for x in runs), 2)
                                       for k in ('core_s', 'shared_core_s', 'wall_s')))
    assert set(read(LAB / 'matrix.json')) == {r['unit'] for r in runs[3]['units']}
    timeout = read(RESULTS / 'controls/timeout/result.json')
    assert timeout['summary'].startswith('incomplete') and all(timeout['checks'].values())
    assert timeout['test_unit']['status'] == 'UNKNOWN'
    return units, runs[3]['comparison']


def gate(units, recorded):
    wins = base = extra = setup = rounds = cuts = caught = solve0 = solve1 = 0
    for parent in ('P1', 'P2'):
        lib = read(RESULTS / f'prepare/library_{parent}/pool.json')
        pool = [frozenset(c) for c in lib['clauses']]
        prep = units['library_' + parent]
        setup += max(prep['wall_s'], prep['cpu_s'])
        selection = read(RESULTS / f'prepare/select_{parent}/selection.json')
        ranking, chosen = selection['ranking'], selection['chosen']
        assert sorted(ranking) == ranking
        assert len({q for _, _, orbit in ranking for q in orbit}) == len(ranking) * 4
        for slot, pos in [('first', 1), ('median', (len(ranking) + 1) // 2)]:
            c = chosen[slot]
            assert [c['eligible'], c['mask'], c['orbit']] == ranking[pos - 1]
            assert c['mask'] == min(c['orbit'])
            key = parent + '_' + slot
            a, b = [units[key + '_' + v] for v in ('baseline', 'enhanced')]
            for m in (a, b):
                f = m['formula']
                assert m['ended_by'] == 'exit' and m['exit_status'] == 0
                assert (f['planes'], f['mask'], f['bound'], f['missing']) == (parent, c['mask'], 60, [])
                assert f['base_sha256'] == c['base_sha256']
                assert m['core_s'] == max(m['wall_s'], m['cpu_s'])
                d = RESULTS / 'target' / m['unit']
                r = read(d / 'result.json')
                assert r['status'] == m['status'] and r['calls'] == m['cut_rounds'] + 1
                assert all(r[k] == v for k, v in f.items())
                if m is a:
                    assert f['base_sha256'] == f['augmented_sha256'] and f['pool_clauses'] == 0
                    solve0 += r['solve_wall']
                else:
                    assert f['renumbered'] == 0 and f['pool_sha256'] == lib['clauses_sha256']
                    assert f['pool_clauses'] == len(pool) and m['cut_rounds'] == 0
                    solve1 += r['solve_wall']
            base += a['core_s']
            extra += b['core_s']
            wins += b['wall_s'] < a['wall_s']
            blocked = 0
            for line in (RESULTS / 'target' / a['unit'] / 'cuts.jsonl').read_text().splitlines():
                batch = json.loads(line)
                false = set().union(*batch)
                assert not any(-lit in false for lit in false)
                blocked += any(cl <= false for cl in pool)
                cuts += len(batch)
                rounds += 1
            print(parent, c['mask'], 'baseline, enhanced wall', a['wall_s'], b['wall_s'],
                  'known blocked / baseline rounds', blocked, a['cut_rounds'])
            caught += blocked
        others = [x[0] for i, x in enumerate(ranking, 1) if i not in (1, chosen['median']['rank'])]
        print(parent, 'remaining size-four', len(others), 'above tested median eligibility',
              sum(n > chosen['median']['eligible'] for n in others), 'range', min(others), max(others))
    print('live cuts', cuts, 'rounds', rounds, 'known blocked', caught)
    print('solve-only sums (s)', round(solve0, 3), round(solve1, 3))
    total = extra + setup
    passed = wins >= 3 and total <= .75 * base
    assert recorded['valid'] and recorded['enhanced_done'] == 4 and recorded['strict_wins'] == wins
    assert recorded['promote'] == passed and recorded['ratio'] == round(total / base, 4)
    print('baseline / enhanced / setup / enhanced total / allowed / ratio / wins / promote',
          *(round(x, 4) for x in (base, extra, setup, total, .75 * base, total/base)), wins, passed)


def controls():
    counts = Counter()
    for path in sorted((RESULTS / 'controls').rglob('*.checker.log')):
        verdict = json.loads(path.read_text().splitlines()[1].split(' ', 1)[1])
        assert verdict['EMBEDDED'] and verdict['PASS'] == ('partial' not in path.name)
        counts[verdict['PASS']] += 1
    print('checker PASS / expected partial failures', counts[True], counts[False])
    for parent in ('P1', 'P2'):
        for arm in ('baseline', 'enhanced'):
            ck, = read(RESULTS / f'controls/full64_{parent}/{arm}/checks.json')
            assert ck['ok'] and ck['exact']['independent']['verdict'] == 'ACCEPT'
            print(parent, arm, 'V64 mask / calls / cuts / solve only / cells',
                  ck['mask'], ck['calls'], ck['cuts'], ck['solve_wall'], ck['exact']['cells'])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    gate(*manifest_check())
    controls()
