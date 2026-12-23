"""Growth of a solid by two planes: one plane becomes three nearly equal planes (PLAN.md).
usage: grow.py SHARD SHARDS | grow.py status      units from units.json: seed file, plane, seconds
One unit is one formula: all determinants with at most one new sheet and all thick cells are kept, the lines between the sheets, their order and the thin cells are free. Solutions become integer planes (sheets.py) and pass both exact checks.
Every finished unit adds a record to results/SHARD/results.jsonl; `launch.sh stop` ends the solver within seconds, and an unfinished unit runs again after the next start."""
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
EXPLORE = os.path.join(EXP, 'E-261223-01-nine-faces-one-formula', 'explore')
WORK = os.path.join(EXP, '..', 'overnight', 'work', 'E-261223-05')
CADICAL = os.path.expanduser('~/.cache/sat-build/cadical')
STOP = os.path.join(HERE, 'results', 'stop.requested')


def solver():
    src, patch = os.path.join(EXPLORE, 'anygroup.cpp'), os.path.join(HERE, 'positions.patch')
    out = os.path.join(WORK, 'grow-' + hashlib.sha256(open(src, 'rb').read() + open(patch, 'rb').read()).hexdigest()[:8])
    if not os.path.exists(out):
        tmp = '%s.%d' % (out, os.getpid())             # shards that start together each build their own copy, the last rename wins
        subprocess.run(['patch', '-s', '-o', tmp + '.cpp', src, patch], check=True)
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-I' + CADICAL + '/src', '-o', tmp, tmp + '.cpp', CADICAL + '/build/libcadical.a'], check=True)
        os.replace(tmp, out)
    return out


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '[0-9]*', 'results.jsonl'))) for x in open(f) if x.endswith('\n')]


def todo():
    done = {(r['seed'], r['plane'], r['seconds']) for r in records()}
    return [u for u in json.load(open(os.path.join(HERE, 'units.json'))) if tuple(u) not in done]


def unit(seed, p, seconds, program):
    d = json.load(open(os.path.join(HERE, 'seeds', seed + '.json')))
    n, name = len(d['planes']), os.path.join(WORK, '%s_%d' % (seed, p))
    json.dump({'planes': d['planes'], 'cells': d['cells']}, open(name + '.json', 'w'))
    subprocess.run([sys.executable, os.path.join(EXPLORE, 'bundle.py'), name + '.json', ','.join('3' if i == p else '1' for i in range(n)), name + '.fix', name + '.cells'], check=True, capture_output=True)
    with open(name + '.base', 'w') as f:
        f.write('%d %d\n' % (n, p))
        for h in d['planes']:
            m = max(abs(float(x)) for x in h[:3])
            f.write(' '.join(repr(float(x) / m) for x in h) + '\n')
    env = dict(os.environ, NOGAUGE='1', MAX='20', BASE=name + '.base', FIX=name + '.fix', CELLS=name + '.cells')
    t = time.monotonic()
    with open(name + '.sol', 'w') as o, open(name + '.err', 'w') as e:
        q = subprocess.Popen(['nice', '-n', '5', program, '1', str(n + 2), str(seconds)], env=env, stdout=o, stderr=e)
        while q.poll() is None:
            time.sleep(1)
            if os.path.exists(STOP):
                q.terminate()
                q.wait()
                return None
    end = open(name + '.err').read().strip().split('\n')[-1].split(':', 1)[1].strip()
    count = sum(x.startswith('solution') for x in open(name + '.sol'))
    rec = {'seed': seed, 'plane': p, 'seconds': seconds, 'faces': n + 2, 'solutions': count, 'complete': end.startswith('complete'), 'wall': round(time.monotonic() - t), 'solver': end, 'solid': False}
    if count:
        out = os.path.join(HERE, 'results', 'solids', '%d_from_%s_%d.json' % (n + 2, seed, p))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        r = subprocess.run([sys.executable, os.path.join(HERE, 'sheets.py'), name + '.json', str(p), name + '.fix', name + '.sol', out], capture_output=True, text=True)
        rec.update(solid=r.returncode == 0, planes=(r.stdout.strip().split('\n') or [''])[-1])
        if n + 2 > 11:                                 # signs without planes are kept too: another fit may find the planes
            os.replace(name + '.sol', os.path.join(HERE, 'results', 'solids', '%d_from_%s_%d.sol' % (n + 2, seed, p)))
    return rec


def main(shard, shards):
    os.makedirs(WORK, exist_ok=True)
    program = solver()
    mine = todo()[shard::shards]
    print('%d units' % len(mine), flush=True)
    for seed, p, seconds in mine:
        if os.path.exists(STOP):
            break
        print('%s %s plane %d, at most %d s' % (time.strftime('%H:%M'), seed, p, seconds), flush=True)
        r = unit(seed, p, seconds, program)
        if r is None:
            break
        open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a').write(json.dumps(r) + '\n')
        print('%s %s plane %d -> %d faces: %s%s' % (time.strftime('%H:%M'), seed, p, r['faces'], r['solver'], ' | ' + r['planes'] if r['solutions'] else ''), flush=True)
        if r['solid'] and r['faces'] == 13:
            print('SOLID WITH 13 FACES, all processes stop', flush=True)
            open(STOP, 'w').close()


def status():
    R, left = records(), todo()
    print('%d units done, %d left, at most %.1f core-hours' % (len(R), len(left), sum(u[2] for u in left) / 3600))
    for n in sorted({r['faces'] for r in R}):
        r = [x for x in R if x['faces'] == n]
        print('%d faces: %d formulas, %d complete without a solution, %d with solutions, %d open, %d SOLIDS (both exact checks)' % (
            n, len(r), sum(x['complete'] and not x['solutions'] for x in r), sum(x['solutions'] > 0 for x in r), sum(not x['complete'] and not x['solutions'] for x in r), sum(x['solid'] for x in r)))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    else:
        main(int(sys.argv[1]), int(sys.argv[2]))
