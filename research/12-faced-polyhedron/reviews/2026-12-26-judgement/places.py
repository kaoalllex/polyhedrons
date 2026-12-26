"""15 = 11 + 8 - 4: where does the new solid with 8 faces lie as in known solids?  Lists for ONLY of ../2026-12-25-blocks/glue.cpp, compiled with -DPLANES=15 -DNA=11 -DNB=8.
  on7.txt   it lies on the solid with 7 faces inside the 11 as the 8 lies on the 7 in the known solids with 11 faces
  on8.txt   it lies on the solid with 8 faces inside the 11 as two such solids lie in known solids with 12 faces
usage: python3 places.py FOLDER S12      S12: ../2026-12-25-blocks/state/s12.txt      standard library; about a minute, two cores"""
import collections
import itertools
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BLOCKS = os.path.join(HERE, '..', '2026-12-25-blocks')
OLD = '  if (getenv("ONLY")) { ifstream f(getenv("ONLY"));'
DUMP = '''  if (getenv("DUMP")) { FILE *f = fopen(getenv("DUMP"), "w"); auto signs = [&](const vector<Solid> &S, int n) { for (auto &s : S) { fprintf(f, "A "); for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = j + 1; k < n; k++) for (int l = k + 1; l < n; l++) fputc(s.A.chi[i][j][k][l] > 0 ? '+' : '-', f); fputc('\\n', f); } }; signs(SA, NA);
    for (auto &p : PL) { fprintf(f, "P %d %d %d", p.a, p.b, p.flips); for (int x : p.pa) fprintf(f, " %d", x); for (int x : p.pb) fprintf(f, " %d", x); fputc('\\n', f); } fclose(f); if (!getenv("TEST")) return 0; }
'''
folder, s12 = map(os.path.abspath, sys.argv[1:3])
S = {7: os.path.join(BLOCKS, 'solids-7.txt'), 8: os.path.join(BLOCKS, 'solids-8.txt'), 11: os.path.join(HERE, '..', '2026-12-24-words-for-fifteen', 'solids-11.txt')}


def build(n, a):
    """glue.cpp for a + 8 - 4 = n that also writes its solids and places"""
    text = open(os.path.join(BLOCKS, 'glue.cpp')).read()
    assert text.count(OLD) == 1
    source = os.path.join(folder, 'places%d.cpp' % n)
    with open(source, 'w') as f:
        f.write(text.replace(OLD, DUMP + OLD).replace('#include "blocks.hpp"', '#include "%s"' % os.path.join(BLOCKS, 'blocks.hpp')))
    return subprocess.Popen(['bash', os.path.join(HERE, '..', '2026-12-24-balanced-planes', 'cc.sh'), os.path.join(folder, 'places%d' % n), source, str(n), '-DNA=%d' % a, '-DNB=8'])


def table(n, a, known=None):
    """signs of the solids with a faces, places, and the right places: those where the known solids lie"""
    dump, right = os.path.join(folder, 'places%d.txt' % n), os.path.join(folder, 'right%d.txt' % n)
    env = dict(os.environ, DUMP=dump, BAL='0', **({'TEST': known, 'PLACES': right} if known else {}))
    subprocess.run([os.path.join(folder, 'places%d' % n), S[a], S[8], '1', '1', os.devnull], env=env, check=known is not None or None, stdout=subprocess.DEVNULL)
    rows = [line.split() for line in open(dump)]
    return [r[1] for r in rows if r[0] == 'A'], [tuple(map(int, r[1:])) for r in rows if r[0] == 'P'], [int(x) for x in open(right)] if known else None


def lay(small, places, right, m):
    """the right places carried over to the 11 planes; m planes of the small solid (pairs, then x for m = 7)"""
    big, all15, _ = fifteen
    at = {p: i for i, p in enumerate(all15)}
    index = {q: i for i, q in enumerate(itertools.combinations(range(11), 4))}
    four = list(itertools.combinations(range(m), 4))
    out = set()
    for t, signs in enumerate(big):
        for order in itertools.permutations(range(5), m // 2):
            for flip in range(1 << m // 2):
                names = [2 * order[i // 2] + (i & 1 ^ flip >> i // 2 & 1) for i in range(m // 2 * 2)] + [10] * (m & 1)
                word = ''
                for q in four:
                    z = [names[i] for i in q]
                    word += '+-'[(signs[index[tuple(sorted(z))]] == '-') ^ sum(z[i] > z[j] for i in range(4) for j in range(i + 1, 4)) & 1]
                for a in range(len(small)):
                    if small[a] in (word, word.translate(str.maketrans('+-', '-+'))):
                        for r in right:
                            s, b, f, p0, p1, b0, b1 = places[r]
                            if s == a:
                                out.add(at[t, b, f & 1 ^ flip >> p0 & 1 | (f >> 1 & 1 ^ flip >> p1 & 1) << 1, order[p0], order[p1], b0, b1])
    return sorted(out)


for pair in (((11, 7), (12, 8)), ((15, 11),)):
    assert not any(p.wait() for p in [build(*x) for x in pair])
fifteen = table(15, 11)
first = {}
for line in open(s12):
    first.setdefault(line.split('|')[0], line)
sample = os.path.join(folder, 'sample12.txt')
with open(sample, 'w') as f:
    f.writelines(list(first.values())[7::60])
for name, n, a, known in (('on7.txt', 11, 7, S[11]), ('on8.txt', 12, 8, sample)):
    small, places, right = table(n, a, known)
    found = lay(small, places, right, a)
    with open(os.path.join(folder, name), 'w') as f:
        f.write('\n'.join(map(str, found)) + '\n')
    print('%s: %d of %d places for 15; the %d right places of %d + 8 - 4 = %d (of %d) carried over; by the new solid %s' % (
        name, len(found), len(fifteen[1]), len(right), a, n, len(places), dict(collections.Counter('K%d' % (fifteen[1][i][1] + 1) for i in found))))
