"""Nine faces as a union of a few convex pieces with given planes (PLAN.md).   usage: pieces.py SHARD [SHARDS] | pieces.py status
Runner, records and stop rule are link.py of E-261223-06; here the formula and the way to integer planes are different.
A unit gives the pieces as strings of plane numbers, the first one is the tetrahedron 0123.  All planes have the solid on their positive side; the position of all planes and of infinity is free."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'E-261223-06-nine-between-eight-and-ten'))
import link  # noqa: E402
import realize  # noqa: E402


def files(name, sides, inside, pieces):
    n = len(sides)
    assert pieces.startswith('0123,') and set(pieces) - {','} == {str(i) for i in range(n)}
    open(name + '.fix', 'w').write('0 1 2 3 1\n0 1 2 %d 1\n0 1 3 %d -1\n0 2 3 %d 1\n1 2 3 %d -1\n' % (n, n, n, n))      # the tetrahedron 0123 is finite and lies on the positive side of its planes
    return dict(NOGAUGE='1', BUNDLES=','.join('1' * n), SIDES=sides, TERMS=str(pieces.count(',') + 1), PIECES=pieces, FIX=name + '.fix'), n


def planes(sizes, fix, sol, out, lines):
    want, text = {int(x) for x in lines.split(',')}, []
    for k, signs, cells in realize.solutions(sol, fix):
        if k in want:
            bad, r = realize.solid(len(sizes.split(',')), signs, cells, '%s%d.json' % (out, k))
            text.append('solution %d: %s' % (k, '%d signs wrong at best' % bad if r is None else 'planes, V E F chi %s, both exact checks %s' % (r[0], 'PASSED' if r[1] else 'FAILED')))
    return '\n'.join(text + ['', ''])


link.HERE, link.STOP, link.files, link.realize = HERE, os.path.join(HERE, 'results', 'stop.requested'), files, planes
link.WORK = os.path.join(HERE, '..', '..', 'overnight', 'work', 'E-261223-09')

if __name__ == '__main__':
    if sys.argv[1] == 'status':
        link.status()
    else:
        link.main(int(sys.argv[1]))
