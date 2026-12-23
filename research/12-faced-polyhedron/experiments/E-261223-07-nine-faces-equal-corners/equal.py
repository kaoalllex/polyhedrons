"""Pillar form with the same order at two corners (PLAN.md).   usage: equal.py SHARD [SHARDS] | equal.py status
Runner, records, stop rule, planes and exact checks are link.py of E-261223-06; only the formula is different.
Planes: outer ones, inner ones, the three walls, infinity.  Corner c of the triangle (1, 2, 3) lies opposite to wall c.
A unit gives the word of sides from the highest to the lowest plane at the corners 1 and 2, and after a colon some planes from the highest to the lowest at corner 3; the rest of that order is free."""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'E-261223-06-nine-between-eight-and-ten'))
import link  # noqa: E402
from link import ordered, parity  # noqa: E402


def files(name, sides, inside, word):
    kinds = sides.split(',')[0]
    k = len(kinds)
    word, _, third = word.partition(':')
    n, lead = k + 3, [0, k, k + 1, k + 2]
    rows = {ordered(lead, 1)} | {ordered([lead[y] for y in range(4) if y != x] + [n], s) for x, s in ((3, 1), (2, -1), (1, 1), (0, -1))}
    planes = {c: iter([i for i in range(k) if kinds[i] == c]) for c in '+-'}
    place = {next(planes[c]): x for x, c in enumerate(word)}               # outer planes are named from the highest to the lowest, and so are inner ones
    assert len(place) == k
    for i, j in itertools.combinations(range(k), 2):
        up = 1 if place[i] < place[j] else -1
        rows |= {ordered((i, j, k + 1, k + 2), parity((0, 1, 2, 3)) * up), ordered((i, j, k, k + 2), parity((0, 2, 1, 3)) * up)}
    rows |= {ordered((i, j, k, k + 1), parity((0, 3, 1, 2))) for i, j in itertools.combinations(map(int, third.split(',')) if third else (), 2)}
    rows.add(ordered((0, 1, 2, k + 2), 1))                                 # a reflection that exchanges the corners 1 and 2 changes this sign and nothing else that is given
    open(name + '.fix', 'w').writelines(sorted(rows))
    with open(name + '.cells', 'w') as f:
        for o in range(1, 16):
            f.write('%d %d\n' % (sum(((1 << (k if x == 0 else 1)) - 1) << lead[x] for x in range(4) if o >> x & 1), o == 15))
    return dict(NOGAUGE='1', MONO='1', BUNDLES='%d,1,1,1' % k, FIX=name + '.fix', CELLS=name + '.cells', SIDES=kinds + '+++'), n


link.HERE, link.STOP, link.files = HERE, os.path.join(HERE, 'results', 'stop.requested'), files
link.WORK = os.path.join(HERE, '..', '..', 'overnight', 'work', 'E-261223-07')

if __name__ == '__main__':
    if sys.argv[1] == 'status':
        link.status()
    else:
        link.main(int(sys.argv[1]))
