"""All solids with eight pairwise adjacent faces: every arrangement of eight planes once (PLAN.md).
usage: run_all.py SHARD SHARDS | run_all.py status      chunk c belongs to shard c mod SHARDS; a finished chunk is one line of results/SHARD/results.jsonl, a restart leaves it out"""
import collections
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, '..', '..', 'overnight', 'work', 'E-261223-08')
CADICAL = os.path.expanduser('~/.cache/sat-build/cadical')
STOP = os.path.join(HERE, 'results', 'stop.requested')
SIZE, COUNT = 12, {7: 11, 8: 2628}                        # arrangements in a chunk, number of classes (Finschi and Fukuda)
CHUNKS = [(7, 0, 11)] + [(8, i, min(i + SIZE, COUNT[8])) for i in range(0, COUNT[8], SIZE)]


def program(name, libs=()):
    src = [open(os.path.join(HERE, f), 'rb').read() for f in (name + '.cpp', 'arrangements.hpp')]
    out = os.path.join(WORK, name + '-' + hashlib.sha256(b''.join(src)).hexdigest()[:8])
    if not os.path.exists(out):
        tmp = '%s.%d' % (out, os.getpid())
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-I' + CADICAL + '/src', '-o', tmp, os.path.join(HERE, name + '.cpp'), *libs], check=True)
        os.replace(tmp, out)
    return out


def arrangements(n):
    """the file with one line of signs per class, made once by every shard for itself and compared by its fingerprint"""
    out = os.path.join(WORK, 'planes%d.%d.txt' % (n, os.getpid()))
    log = subprocess.run([program('arrangements'), str(n), out], check=True, capture_output=True, text=True).stdout
    assert 'n = %d: %d classes' % (n, COUNT[n]) in log, log
    data = open(out, 'rb').read()
    os.replace(out, os.path.join(WORK, 'planes%d.txt' % n))
    return hashlib.sha256(data).hexdigest()


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '[0-9]*', 'results.jsonl'))) for x in open(f) if x.endswith('\n')]


def main(shard, shards):
    os.makedirs(WORK, exist_ok=True)
    sums = {n: arrangements(n) for n in COUNT}
    print('arrangements: %s' % {n: (COUNT[n], s[:12]) for n, s in sums.items()}, flush=True)
    solver = program('solids', [CADICAL + '/build/libcadical.a'])
    done = {(r['planes'], r['first']) for r in records()}
    for c, (n, first, last) in enumerate(CHUNKS):
        if c % shards != shard or (n, first) in done:
            continue
        if os.path.exists(STOP):
            break
        t = time.monotonic()
        r = subprocess.run(['nice', '-n', '5', solver, os.path.join(WORK, 'planes%d.txt' % n), str(first), str(last)], env=dict(os.environ, SHOW='1'), check=True, capture_output=True, text=True).stdout.split('\n')
        rec = dict(planes=n, first=first, last=last, list_sha256=sums[n], solids=[x for x in r if x.startswith('arrangement ')], summary=next(x for x in r if 'arrangements:' in x), wall=round(time.monotonic() - t, 1))
        open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a').write(json.dumps(rec) + '\n')
        print('%s %d planes, %d to %d: %d solids, %.0f s' % (time.strftime('%H:%M'), n, first, last - 1, len(rec['solids']), rec['wall']), flush=True)


def status():
    R = records()
    for n in COUNT:
        r = [x for x in R if x['planes'] == n]
        kinds = collections.Counter((s.split()[3], s.split()[5], 'infinity confirmed' in s) for x in r for s in x['solids'])
        print('%d planes: %d of %d arrangements done, %.0f core-min, solids by (corners, map, infinity confirmed): %s' % (n, sum(x['last'] - x['first'] for x in r), COUNT[n], sum(x['wall'] for x in r) / 60, dict(kinds)))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    else:
        main(int(sys.argv[1]), int(sys.argv[2]))
