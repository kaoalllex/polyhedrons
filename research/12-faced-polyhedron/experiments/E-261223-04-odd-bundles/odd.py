"""One formula for all solids whose planes lie near the four faces of a tetrahedron, with given bundle sizes.
usage: odd.py K0,K1,K2,K3 SECONDS [FREE]      FREE = bundles with free lines, for example 0 or 0,3 (default: all, the whole class); the lines of the other bundles are those of the rule for even n (rule.py)
Prints one line; solutions (signs and cells) go to results/SIZES_FREE.sol. MAX = wanted number of solutions (environment, default 1, 0 = all). Bundle X comes first in the numbering for X = 0, and so on; the plane at infinity is number n.
Signs of determinants of four planes in the limit of thin bundles: a plane that is alone in its bundle may be replaced by the first plane of the bundle (bundles.patch); four different bundles have the sign of the tetrahedron.
The sheets of a free bundle are named by their order at one corner, so every solid is counted once per symmetry of the tetrahedron and not once per name."""
import hashlib
import itertools
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
SOURCE = os.path.join(EXP, 'E-261223-01-nine-faces-one-formula', 'explore', 'anygroup.cpp')
PATCH = os.path.join(HERE, 'bundles.patch')
CADICAL = os.path.expanduser('~/.cache/sat-build/cadical')
WORK = os.path.join(EXP, '..', 'overnight', 'work', 'E-261223-04')
sys.path.insert(0, os.path.join(EXP, 'E-261222-04-the-rule'))
import rule  # noqa: E402


def solver():
    key = hashlib.sha256(open(SOURCE, 'rb').read() + open(PATCH, 'rb').read()).hexdigest()[:8]
    out = os.path.join(WORK, 'bundles-' + key)
    if not os.path.exists(out):
        os.makedirs(WORK, exist_ok=True)
        subprocess.run(['patch', '-s', '-o', out + '.cpp', SOURCE, PATCH], check=True)
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-I' + CADICAL + '/src', '-o', out, out + '.cpp', CADICAL + '/build/libcadical.a'], check=True)
    return out


def ordered(t, s):
    """the set t in increasing order and the sign of its determinant when s is the sign in the given order"""
    t = list(t)
    for a in range(4):
        for b in range(3 - a):
            if t[b] > t[b + 1]:
                t[b], t[b + 1], s = t[b + 1], t[b], -s
    return '%d %d %d %d %d\n' % (*t, s)


def det(m):
    a, b, c, d = m
    s = [a[i] * b[j] - a[j] * b[i] for i, j in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))]
    t = [c[i] * d[j] - c[j] * d[i] for i, j in ((2, 3), (1, 3), (1, 2), (0, 3), (0, 2), (0, 1))]
    return s[0] * t[0] - s[1] * t[1] + s[2] * t[2] + s[3] * t[3] - s[4] * t[4] + s[5] * t[5]


def known(K, free):
    """lines for FIX: the tetrahedron, the names in the free bundles, and the rule for all sets without two sheets of a free bundle"""
    n, lead = sum(K), [sum(K[:x]) for x in range(4)]
    rows = {ordered((*lead, )[:4], 1)}
    for x, s in ((3, 1), (2, -1), (1, 1), (0, -1)):              # infinity is the sum of the four faces
        rows.add(ordered([lead[y] for y in range(4) if y != x] + [n], s))
    for x in free:
        y, z = [u for u in range(4) if u != x][:2]
        rows |= {ordered((i, j, lead[y], lead[z]), 1) for i, j in itertools.combinations(range(lead[x], lead[x] + K[x]), 2)}
    if len(free) < 4:
        H = rule.planes(K)[0] + [(0, 0, 0, 1)]
        label = [x for x in range(4) for _ in range(K[x])] + [4]
        turn = 1 if det([H[i] for i in lead]) > 0 else -1
        first, sign = lead + [n], {}
        for t in itertools.combinations(range(n + 1), 4):
            sign[t] = turn if det([H[i] for i in t]) > 0 else -turn
        for t in sign:
            l = [label[i] for i in t]
            assert sign[tuple(sorted(i if l.count(label[i]) > 1 else first[label[i]] for i in t))] == sign[t], 'the planes of the rule are not thin enough'
            if not any(l.count(x) > 1 for x in free):
                rows.add(ordered(t, sign[t]))
    return sorted(rows)


def main(sizes, seconds, free='0,1,2,3'):
    K, F = [int(x) for x in sizes.split(',')], sorted(int(x) for x in free.split(','))
    name = os.path.join(WORK, '%s_%s' % (sizes, free))
    program = solver()
    open(name + '.fix', 'w').writelines(known(K, F))
    env = dict(os.environ, NOGAUGE='1', BUNDLES=sizes, FIX=name + '.fix')
    r = subprocess.run(['nice', '-n', '10', program, '1', str(sum(K)), seconds], env=env, capture_output=True, text=True)
    e = r.stderr.strip().split('\n')
    if '\nsolution' in r.stdout:
        open(os.path.join(HERE, 'results', '%s_%s.sol' % (sizes, free)), 'w').write(r.stdout)
    print('%-10s free %-7s | %2d faces, %s | %s' % (sizes, free, sum(K), e[0].split(':')[1].split(',')[0].strip(), e[-1].split(':', 1)[1].strip()), flush=True)


if __name__ == '__main__':
    main(*sys.argv[1:])
