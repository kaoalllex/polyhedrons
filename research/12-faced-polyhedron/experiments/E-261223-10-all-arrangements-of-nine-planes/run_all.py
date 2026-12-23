"""All solids with nine pairwise adjacent faces: every arrangement of nine planes once (PLAN.md).
usage: run_all.py SHARD SHARDS | run_all.py status | run_all.py check      chunk c belongs to shard c mod SHARDS; a finished chunk is one line of results/SHARD/results.jsonl, a restart leaves it out"""
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, '..', '..', 'overnight', 'work', 'E-261223-10')
EIGHT = os.path.join(HERE, '..', 'E-261223-08-all-solids-with-eight-faces')
STOP = os.path.join(HERE, 'results', 'stop.requested')
COUNT, SHA = 9276595, 'bb7951a59d29adf1fbdba7c3ba78ab415bc796bab243e8edc3114bf4c8c68ea0'      # classes (Finschi and Fukuda) and SHA-256 of the sorted list
SIZE, SEEDS = 10000, (2063, 2132)                          # arrangements in a chunk; the two arrangements of eight planes that carry a solid


def program(folder, name):
    src = [open(os.path.join(folder, f), 'rb').read() for f in sorted(os.listdir(folder)) if f == name + '.cpp' or f.endswith('.hpp')]
    out = os.path.join(WORK, name + '-' + hashlib.sha256(b''.join(src)).hexdigest()[:8])
    if not os.path.exists(out):
        tmp = '%s.%d' % (out, os.getpid())
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-o', tmp, os.path.join(folder, name + '.cpp')], check=True)
        os.replace(tmp, out)
    return out


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest() if os.path.exists(path) else None


def lists(shard):
    """planes9.bin: all arrangements; seed.bin: those that contain an arrangement of eight planes with a solid.  Shard 0 makes them, the others wait."""
    full, seed, eight = (os.path.join(WORK, f) for f in ('planes9.bin', 'seed.bin', 'planes8.txt'))
    if shard == 0 and (sha(full) != SHA or not os.path.exists(seed)):
        subprocess.run([program(EIGHT, 'arrangements'), '8', eight], check=True)
        make = program(HERE, 'planes9')
        keys = set()
        for i in SEEDS:
            subprocess.run([make, eight, seed + '.part', '1', str(i), str(i + 1)], check=True)
            data = open(seed + '.part', 'rb').read()
            keys |= {data[j:j + 16] for j in range(0, len(data), 16)}
        open(seed + '.part', 'wb').write(b''.join(sorted(keys, key=lambda b: int.from_bytes(b, 'little'))))
        os.replace(seed + '.part', seed)
        if sha(full) != SHA:
            subprocess.run([make, eight, full + '.part', '8'], check=True)
            os.replace(full + '.part', full)
    for _ in range(120):
        if os.path.exists(full) and os.path.getsize(full) == 16 * COUNT and os.path.exists(seed):
            assert sha(full) == SHA, 'the list of arrangements is not the recorded one'
            return full, seed
        time.sleep(10)
    sys.exit('no list of arrangements')


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '[0-9]*', 'results.jsonl'))) for x in open(f) if x.endswith('\n')]


def main(shard, shards):
    os.makedirs(WORK, exist_ok=True)
    full, seed = lists(shard)
    solver = program(HERE, 'solids9')
    done = {(r['list'], r['first']) for r in records()}
    chunks = [(kind, path, i) for kind, path in (('seed', seed), ('all', full)) for i in range(0, os.path.getsize(path) // 16, SIZE)]
    for c, (kind, path, first) in enumerate(chunks):
        if c % shards != shard or (kind, first) in done:
            continue
        if os.path.exists(STOP):
            break
        last = min(first + SIZE, os.path.getsize(path) // 16)
        r = json.loads(subprocess.run(['nice', '-n', '5', solver, path, os.path.join(HERE, 'controls.txt'), str(first), str(last)], check=True, capture_output=True, text=True).stdout)
        assert r['arrangements'] == last - first and r['controls'] == 40 and r['controls_wrong'] == 0, r
        open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a').write(json.dumps(dict(list=kind, **r)) + '\n')
        real = [s for s in r['solutions'] if s['solid']['discs'] and s['solid']['corners'] and s['solid']['bounded']]
        print('%s %s %d to %d: %.0f s, %d solutions, %d pass the full test' % (time.strftime('%H:%M'), kind, first, last - 1, r['seconds'], len(r['solutions']), len(real)), flush=True)
        if real:
            print('SOLID WITH NINE FACES (signs only, run candidate-check): %s' % json.dumps(real[0]), flush=True)
            open(STOP, 'w').write('a solution was found\n')


def status():
    R = records()
    for kind in ('seed', 'all'):
        r = [x for x in R if x['list'] == kind]
        n, sec = sum(x['arrangements'] for x in r), sum(x['seconds'] for x in r)
        print('%s: %d arrangements done%s, %.1f core-hours, %.1f ms each, %d solutions, controls %d right, %d wrong%s' % (
            kind, n, ' of %d (%.1f %%)' % (COUNT, 100 * n / COUNT) if kind == 'all' else '', sec / 3600, 1000 * sec / max(n, 1), sum(len(x['solutions']) for x in r), sum(x['controls'] - x['controls_wrong'] for x in r), sum(x['controls_wrong'] for x in r),
            ', about %.1f core-hours left' % (sec / n * (COUNT - n) / 3600) if kind == 'all' and n else ''))



def check():
    """before anybody says "none": every arrangement of the recorded list in exactly one finished piece, the right ones were read, all controls right"""
    import numpy as np
    path = os.path.join(WORK, 'planes9.bin')
    assert sha(path) == SHA, 'the list of arrangements is not the recorded one'
    key = np.fromfile(path, '<u8').reshape(-1, 2)

    def mix(x):
        x = (x ^ x >> np.uint64(30)) * np.uint64(0xbf58476d1ce4e5b9)
        x = (x ^ x >> np.uint64(27)) * np.uint64(0x94d049bb133111eb)
        return x ^ x >> np.uint64(31)
    h = mix(key[:, 0] ^ mix(key[:, 1]))
    pieces = {}
    for r in records():
        if r['list'] == 'all':
            assert r['controls'] == 40 and r['controls_wrong'] == 0 and r['arrangements'] == r['last'] - r['first'], r
            assert int(r['sum'], 16) == int(h[r['first']:r['last']].sum()), ('wrong arrangements in piece', r['first'])
            assert pieces.setdefault(r['first'], (r['last'], r['nodes'], len(r['solutions']))) == (r['last'], r['nodes'], len(r['solutions'])), ('two different answers for piece', r['first'])
    at = 0
    while at in pieces:
        at = pieces[at][0]
    done = sum(b - a for a, (b, _, _) in pieces.items())
    print('%d pieces, %d arrangements, %s, %d solutions' % (len(pieces), done, 'COMPLETE' if at == COUNT == done else 'NOT complete, first gap at %d' % at, sum(k for _, _, k in pieces.values())))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    elif sys.argv[1] == 'check':
        check()
    else:
        main(int(sys.argv[1]), int(sys.argv[2]))
