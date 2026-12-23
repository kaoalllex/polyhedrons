"""One formula for all solids near a tetrahedron with given bundles, given sides of the sheets and a given inside (PLAN.md).
usage: link.py SHARD [SHARDS] | link.py status      every process takes the next free unit of units.json: name, sides, inside, corners, seconds, wanted number of solutions (0 = all)
sides: one word per bundle, + outer sheet (solid towards the inside of the tetrahedron), - inner sheet, outer sheets first, for example ++--,+-,+-,+ ; inside: 1 solid, 0 empty
corners: {"i,j": "abb"} for two sheets of one bundle: which of them lies further outside at the three corners of their face, a = sheet i, b = sheet j; the corners are named by the opposite face, in increasing order
Outer sheets of a bundle are named by their order at one corner, and so are inner ones. Every solution becomes integer planes (planes.py of E-261223-04) and passes both exact checks. Records, start and stop as in grow.py of E-261223-05."""
import collections
import contextlib
import glob
import hashlib
import io
import itertools
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
WORK = os.path.join(EXP, '..', 'overnight', 'work', 'E-261223-06')
CADICAL = os.path.expanduser('~/.cache/sat-build/cadical')
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path.insert(0, os.path.join(EXP, 'E-261223-04-odd-bundles'))
from odd import ordered  # noqa: E402


def solver():
    src, patch = os.path.join(EXP, 'E-261223-01-nine-faces-one-formula', 'explore', 'anygroup.cpp'), os.path.join(HERE, 'sides.patch')
    out = os.path.join(WORK, 'link-' + hashlib.sha256(open(src, 'rb').read() + open(patch, 'rb').read()).hexdigest()[:8])
    if not os.path.exists(out):
        tmp = '%s.%d' % (out, os.getpid())             # shards that start together each build their own copy, the last rename wins
        subprocess.run(['patch', '-s', '-o', tmp + '.cpp', src, patch], check=True)
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-I' + CADICAL + '/src', '-o', tmp, tmp + '.cpp', CADICAL + '/build/libcadical.a'], check=True)
        os.replace(tmp, out)
    return out


def parity(t):
    return 1 if sum(a > b for a, b in itertools.combinations(t, 2)) % 2 == 0 else -1


def files(name, sides, inside, corners):
    """FIX and CELLS of the formula; planes are numbered bundle by bundle, infinity is the last one and the sum of the four faces"""
    W = sides.split(',')
    K = [len(w) for w in W]
    n, lead = sum(K), [sum(K[:x]) for x in range(4)]
    face = [x for x in range(4) for _ in range(K[x])]
    rows = {ordered(lead, 1)} | {ordered([lead[y] for y in range(4) if y != x] + [n], s) for x, s in ((3, 1), (2, -1), (1, 1), (0, -1))}
    for x in range(4):
        y, z = [u for u in range(4) if u != x][:2]
        rows |= {ordered((lead[x] + i, lead[x] + j, lead[y], lead[z]), 1) for i, j in itertools.combinations(range(K[x]), 2) if W[x][i] == W[x][j]}
    for pair, word in corners.items():
        i, j = map(int, pair.split(','))
        x = face[i]
        assert x == face[j] and i < j
        for z, c in zip([u for u in range(4) if u != x], word):
            u, v = [y for y in range(4) if y not in (x, z)]
            rows.add(ordered((i, j, lead[u], lead[v]), parity((x, z, u, v)) * (1 if c == 'a' else -1)))
    if len({r.rsplit(' ', 1)[0] for r in rows}) < len(rows):
        return None                                    # the corners contradict the names of the sheets
    open(name + '.fix', 'w').writelines(sorted(rows))
    with open(name + '.cells', 'w') as f:
        for o in range(1, 16):
            f.write('%d %d\n' % (sum(((1 << K[x]) - 1) << lead[x] for x in range(4) if o >> x & 1), o == 15 and inside))
    return dict(NOGAUGE='1', BUNDLES=','.join(map(str, K)), FIX=name + '.fix', CELLS=name + '.cells', SIDES=''.join(W)), n


def realize(sizes, fix, sol, out, lines):
    """planes.py with the signs that this formula was given"""
    import planes
    given = {tuple(map(int, r.split()[:4])): int(r.split()[4]) for r in open(fix)}
    planes.signs = lambda K, names, text: {**given, **{t: 1 if c == '+' else -1 for t, c in zip(names, text)}}
    text = io.StringIO()
    with contextlib.redirect_stdout(text):
        planes.main(sizes, sol, out, lines)
    return text.getvalue()


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '[0-9]*', 'results.jsonl'))) for x in open(f) if x.endswith('\n')]


def todo():
    done = {(r['name'], r['seconds']) for r in records()}
    return [u for u in json.load(open(os.path.join(HERE, 'units.json'))) if (u['name'], u['seconds']) not in done]


def claim(name):
    """one process per unit; the claim of a process that is gone does not count"""
    path = os.path.join(WORK, name + '.claim')
    for _ in range(2):
        try:
            with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY), 'w') as f:
                f.write(str(os.getpid()))
            return path
        except FileExistsError:
            try:
                os.kill(int(open(path).read() or 0) or os.getpid(), 0)
                return None
            except (ProcessLookupError, FileNotFoundError):
                if os.path.exists(path):
                    os.remove(path)
    return None


def unit(u, program):
    name = os.path.join(WORK, u['name'])
    made = files(name, u['sides'], u['inside'], u['corners'])
    assert made, 'the corners of %s contradict the names of the sheets' % u['name']
    env, n = made
    t = time.monotonic()
    with open(name + '.sol', 'w') as o, open(name + '.err', 'w') as e:
        q = subprocess.Popen(['nice', '-n', '5', program, '1', str(n), str(u['seconds'])], env=dict(os.environ, MAX=str(u['wanted']), **env), stdout=o, stderr=e)
        while q.poll() is None:
            time.sleep(1)
            if os.path.exists(STOP):
                q.terminate()
                q.wait()
                return None
    end = open(name + '.err').read().strip().split('\n')[-1].split(':', 1)[1].strip()
    count = sum(x.startswith('solution') for x in open(name + '.sol'))
    rec = {**u, 'faces': n, 'solutions': count, 'complete': end.startswith('complete'), 'wall': round(time.monotonic() - t), 'solver': end, 'solids': 0}
    if count:
        os.makedirs(os.path.join(HERE, 'results', 'solids'), exist_ok=True)
        keep = os.path.join(HERE, 'results', 'solids', u['name'])
        os.replace(name + '.sol', keep + '.sol')
        text = realize(env['BUNDLES'], env['FIX'], keep + '.sol', os.path.join(WORK, u['name'] + '_'), ','.join(map(str, range(1, 21))))
        rec['solids'], rec['tried'] = text.count('PASSED'), min(count, 20)
        rec['first'] = next((x for x in text.split('\n') if 'PASSED' in x), text.strip().split('\n')[-2])
    return rec


def main(shard):
    os.makedirs(WORK, exist_ok=True)
    program = solver()
    print('%d units left' % len(todo()), flush=True)
    while not os.path.exists(STOP):
        u, held = next(((u, c) for u in todo() if (c := claim(u['name']))), (None, None))
        if not u:
            break
        print('%s %s, at most %d s' % (time.strftime('%H:%M'), u['name'], u['seconds']), flush=True)
        try:
            r = unit(u, program)
            if r is None:
                break
            open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a').write(json.dumps(r) + '\n')
        finally:
            os.remove(held)
        print('%s %s: %d faces, %s%s' % (time.strftime('%H:%M'), u['name'], r['faces'], r['solver'], ' | solids %d of %d tried, %s' % (r['solids'], r['tried'], r['first']) if r['solutions'] else ''), flush=True)
        if r['faces'] == 9 and r['solutions']:
            print('%s WITH 9 FACES, all processes stop' % ('SOLID' if r['solids'] else 'SIGNS OF A SOLID'), flush=True)
            open(STOP, 'w').close()


def status():
    R, left = records(), todo()
    print('%d units done, %d left, at most %.1f core-hours' % (len(R), len(left), sum(u['seconds'] for u in left) / 3600))
    group = collections.defaultdict(list)
    for r in R:
        group[r['faces'], r['name'].split('_')[0]].append(r)
    for (n, g), r in sorted(group.items()):
        print('%2d faces, %-8s %3d formulas: %d complete without a solution, %d with solutions, %d open; %d solids (both exact checks); %.0f core-min' % (
            n, g, len(r), sum(x['complete'] and not x['solutions'] for x in r), sum(x['solutions'] > 0 for x in r), sum(not x['complete'] and not x['solutions'] for x in r), sum(x['solids'] for x in r), sum(x['wall'] for x in r) / 60))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    else:
        main(int(sys.argv[1]))
