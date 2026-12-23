from pathlib import Path
from subprocess import run
from sys import executable


def verify(n, r, mode, name, cuts=None):
    cmd = ['./solve', str(n), str(r), str(mode), name+'.pin']
    if cuts:
        cmd.append(cuts)
    result = run(cmd, capture_output=True, check=True, text=True)
    stats = result.stderr.splitlines()
    out = result.stdout.splitlines()
    assert out and out[-1].startswith('vertices ')
    assert sorted(out[:-1]) == sorted(Path(name+'.pin').read_text().splitlines())
    if cuts:
        count = len(Path(cuts).read_text().splitlines())
        assert f'lazy {count} iter 0' in stats[-2] and stats[-1].startswith('verified ')
    print(name, cuts or 'all pairs', stats[-1], flush=True)


run([executable, '-B', 'check.py', 'm7', 'm8'], check=True)
for n in (7, 8):
    verify(n, 2, 0, 'm'+str(n))
run([executable, '-B', 'controls.py'], check=True)
for case,r in [('A',3), ('B',2)]:
    for suffix,mode in [('',-2), ('d',-4)]:
        base=case+suffix
        final=Path(base+'.stats').read_text().splitlines()[-1]
        assert final.startswith('result 20 ') or final.startswith('omitted ')
        for shape in ('convex','concave'):
            verify(9,r,mode,case+shape,base+'.cuts')
