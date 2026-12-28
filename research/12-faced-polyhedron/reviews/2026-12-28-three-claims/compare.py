"""Post-verdict replay only. Run after audit.py, with bytecode disabled."""
import os
import subprocess
import sys
import json
from collections import Counter
from pathlib import Path
from audit import base, new, inputs, surface, laws, rechart, integer

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[k] = '1'


def run(script,*args):
    p = subprocess.run([sys.executable,'-B',base/script,*args],text=True,capture_output=True)
    if p.returncode:
        raise ValueError(p.stdout+p.stderr)
    return p.stdout


def project():
    print(run('verification/verify_candidate.py',base/new,'--all-pairs').splitlines()[-1],flush=True)
    for j in range(8):
        for i,r in list(inputs(new))[j::8]:
            path = Path('.cell-%d.json'%i)
            with path.open('x') as out:
                json.dump(r,out)
            try:
                line = run('witnesses/verify_s1_cells.py',path)
                assert line.startswith('OK faces 16 V E F (112, 168, 16) chi -40'), (i,line)
            finally:
                path.unlink()
    print('31 cell checks OK')


def review():
    sys.path.insert(0,str(base/new.parent))
    import axiscode as author

    night = Path('experiments/E-261227-04-fifteen-from-eleven')
    files = [night/('bases'+s+'.txt') for s in ('7','8','11','12i')]
    files += [Path('experiments/E-261226-04-annealing-without-filters/results/solids-12.txt')]
    files += [Path('reviews/2026-12-22-joint-annealing/families')/s for s in
              ('12-faces-16-solids.txt','16-faces-112-solids.txt')]
    files += [night/'results/solids'/s for s in ('16-faces.json','16-faces-walk.json')]+[new]
    files += [p.relative_to(base) for p in sorted((base/'witnesses').glob('s1_*.json'))
              if 'cells' in json.loads(p.read_text())]
    words = set()
    total = Counter()
    for f in files:
        count = Counter()
        numeric = iter(author.lines(base/f)) if f.suffix=='.txt' else None
        for i,r in inputs(f):
            H,C = r['planes'],set(r['cells'])
            codes = [r['code'].replace('-',' ')] if 'code' in r else []
            if 'raw' in r:
                H,C = next(numeric)
                codes = None
                if f.parent==night:
                    r['planes'] = rechart([integer(h,10**12) for h in r['planes']],C,False)
            _,corners,codes,n = author.one((str(f),H,C,codes))
            size,g,w,b,axes = laws(f,r,surface(f,r))
            assert size==n and sum(corners.values())==2*(n+2*g-2), (f,i,corners,g)
            assert not b and not corners['concave'] and all(author.lawful(n,z) for z in codes)
            assert all(not e for s,c,e,z in axes), (f,i,axes)
            count.update(records=1,codes=len(codes),axes=len(axes),silent=sum(bool(a[0]) for a in axes))
            words.add(w)
        print(f.name,dict(count))
        total.update(count)
    print(total,'maps',len(words))


if __name__=='__main__':
    project() if 'project' in sys.argv else review()
