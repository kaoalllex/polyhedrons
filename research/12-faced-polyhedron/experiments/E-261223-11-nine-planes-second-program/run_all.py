"""The whole list of arrangements of nine planes with the reviewer's independent search (PLAN.md).
usage: run_all.py SHARD SHARDS | run_all.py status | run_all.py check      piece c belongs to shard c mod SHARDS; a finished piece is one line of results/SHARD/results.jsonl, a restart leaves it out"""
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST = os.path.join(HERE, '..', 'E-261223-10-all-arrangements-of-nine-planes')
sys.path.insert(0, FIRST)
import run_all as first                                      # only the list of arrangements and its hash come from there
from run_all import COUNT, SHA, SIZE

WORK = os.path.join(HERE, '..', '..', 'overnight', 'work', 'E-261223-11')
STOP = os.path.join(HERE, 'results', 'stop.requested')
CONTROLS, USE = os.path.join(FIRST, 'controls.txt'), 5       # controls before every piece, the next ones each time: all 40 in 8 pieces


def solver():
    src = [open(os.path.join(HERE, 'second.cpp'), 'rb').read(), open(os.path.join(FIRST, 'arrangements.hpp'), 'rb').read()]
    out = os.path.join(WORK, 'second-' + hashlib.sha256(b''.join(src)).hexdigest()[:8])
    if not os.path.exists(out):
        tmp = '%s.%d' % (out, os.getpid())
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-I', FIRST, '-o', tmp, os.path.join(HERE, 'second.cpp')], check=True)
        os.replace(tmp, out)
    return out


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '[0-9]*', 'results.jsonl'))) for x in open(f) if x.endswith('\n')]


def main(shard, shards):
    os.makedirs(WORK, exist_ok=True)
    full, _ = first.lists(shard)
    program = solver()
    done = {r['first'] for r in records()}
    for c, a in enumerate(range(0, COUNT, SIZE)):
        if c % shards != shard or a in done:
            continue
        if os.path.exists(STOP):
            break
        b = min(a + SIZE, COUNT)
        r = json.loads(subprocess.run(['nice', '-n', '5', program, full, CONTROLS, str(a), str(b), str(USE * (c // shards) % 40), str(USE)], check=True, capture_output=True, text=True).stdout)
        assert r['arrangements'] == b - a and r['controls'] == USE and r['controls_wrong'] == 0, r
        open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a').write(json.dumps(r) + '\n')
        print('%s %d to %d: %.0f s, %d solutions' % (time.strftime('%H:%M'), a, b - 1, r['seconds'], len(r['solutions'])), flush=True)
        if r['solutions']:
            print('SOLUTION WITH NINE FACES (signs only, run candidate-check): %s' % json.dumps(r['solutions'][0]), flush=True)
            open(STOP, 'w').write('a solution was found\n')


def status():
    R = records()
    n, sec = sum(r['arrangements'] for r in R), sum(r['seconds'] for r in R)
    print('%d arrangements done of %d (%.1f %%), %.1f core-hours, %.1f ms each with controls, %d solutions, controls %d right, %d wrong%s' % (
        n, COUNT, 100 * n / COUNT, sec / 3600, 1000 * sec / max(n, 1), sum(len(r['solutions']) for r in R), sum(r['controls'] - r['controls_wrong'] for r in R), sum(r['controls_wrong'] for r in R),
        ', about %.1f core-hours left' % (sec / n * (COUNT - n) / 3600) if n else ''))


def check():
    """before anybody says "none": every arrangement of the recorded list in exactly one finished piece, the right ones were read, all controls right"""
    import numpy as np
    path = os.path.join(first.WORK, 'planes9.bin')
    assert first.sha(path) == SHA, 'the list of arrangements is not the recorded one'
    key = np.fromfile(path, '<u8').reshape(-1, 2)

    def mix(x):
        x = (x ^ x >> np.uint64(30)) * np.uint64(0xbf58476d1ce4e5b9)
        x = (x ^ x >> np.uint64(27)) * np.uint64(0x94d049bb133111eb)
        return x ^ x >> np.uint64(31)
    h = mix(key[:, 0] ^ mix(key[:, 1]))
    pieces = {}
    for r in records():
        assert r['controls'] == USE and r['controls_wrong'] == 0 and r['arrangements'] == r['last'] - r['first'], r
        assert int(r['sum'], 16) == int(h[r['first']:r['last']].sum()), ('wrong arrangements in piece', r['first'])
        answer = (r['last'], r['nodes'], len(r['solutions']), r['before_infinity'])
        assert pieces.setdefault(r['first'], answer) == answer, ('two different answers for piece', r['first'])
    at = 0
    while at in pieces:
        at = pieces[at][0]
    done = sum(b - a for a, (b, _, _, _) in pieces.items())
    early = sum(k for _, _, _, k in pieces.values())       # sets of cells that passed everything before the test for infinity; that test never ran on the list if there is none
    print('%d pieces, %d arrangements, %s, %d solutions, %d sets before the test for infinity' % (len(pieces), done, 'COMPLETE' if at == COUNT == done else 'NOT complete, first gap at %d' % at, sum(k for _, _, k, _ in pieces.values()), early))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    elif sys.argv[1] == 'check':
        check()
    else:
        main(int(sys.argv[1]), int(sys.argv[2]))
