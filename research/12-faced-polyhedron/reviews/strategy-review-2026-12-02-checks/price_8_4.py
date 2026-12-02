"""Cross-review 2026-12-02 (Claude), price probe: the plain 9-element sub-map formula (tranche.submap_formula, the
E-261123-01 formula) on a fixed-seed sample of the 112 genus-4 C4 classes of c4_slice.py (C4_classes_8_4.json), half per face-size profile;
kissat cap in seconds, no proofs. Every slice map has an orientation-reversing automorphism, so one orientation
suffices. Prices the slice; statuses are planning only, a SAT goes to candidate-check in the lab, not here.
Usage: ~/.venvs/polyhedra/bin/python -I price_8_4.py <research root> <c4_classes_8_4.json> <n> <cap s> <scratch>"""
import json
import multiprocessing as mp
import random
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]); MAPS = Path(sys.argv[2]); N = int(sys.argv[3]); CAP = int(sys.argv[4]); OUT = Path(sys.argv[5])
sys.path.insert(0, str(ROOT / 'experiments/E-261119-02-symmetric-nine-face-census'))
import controls_b  # noqa: E402,F401  (sys.path for tranche / pilot / omsat)
sys.path.insert(0, str(ROOT / 'experiments/E-261103-03-s5-exact-decision-8-2-9-3'))
import tranche  # noqa: E402
KISSAT = str(Path.home() / 'bin/kissat')


def solve(job):
    tag, links = job
    t0 = time.monotonic()
    c = tranche.submap_formula(8, dict(enumerate(links)))
    tb = time.monotonic() - t0
    with tempfile.NamedTemporaryFile('w', suffix='.cnf', dir=OUT, delete=True) as f:
        f.write(f'p cnf {c.nv} {len(c.clauses)}\n')
        f.write(''.join(' '.join(map(str, cl)) + ' 0\n' for cl in c.clauses))
        f.flush()
        t1 = time.monotonic()
        try:
            rc = subprocess.run([KISSAT, '-q', '-n', f'--time={CAP}', f.name], stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, timeout=CAP + 10).returncode
        except subprocess.TimeoutExpired:
            rc = 0
        ts = time.monotonic() - t1
    return dict(tag=tag, status={10: 'SAT', 20: 'UNSAT-SOLVER'}.get(rc, 'UNKNOWN'), vars=c.nv,
                clauses=len(c.clauses), build_s=round(tb, 2), solve_s=round(ts, 2))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    maps = json.loads(MAPS.read_text())
    rng = random.Random(2612020101)
    by = {}
    for i, links in enumerate(maps):
        by.setdefault(max(len(l) for l in links), []).append((i, links))
    jobs = []
    for big in sorted(by):
        for i, links in rng.sample(by[big], N // 2):
            jobs.append(('class %d, faces %d/%d' % (i, big, 21 - big), links))
    t = time.monotonic()
    with mp.Pool(min(8, len(jobs))) as pool:
        res = pool.map(solve, jobs, chunksize=1)
    for r in res:
        print(json.dumps(r))
    s = sorted(r['solve_s'] for r in res)
    print(json.dumps(dict(pool=len(maps), n=len(jobs), cap_s=CAP, statuses=Counter(r['status'] for r in res),
                          wall_s=round(time.monotonic() - t, 1), solve_mean=round(sum(s) / len(s), 3),
                          solve_max=s[-1], build_mean=round(sum(r['build_s'] for r in res) / len(res), 3))))
