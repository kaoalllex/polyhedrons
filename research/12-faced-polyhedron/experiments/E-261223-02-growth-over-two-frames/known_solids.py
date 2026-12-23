"""Every recorded solid with eight or more pairwise adjacent faces: pairs of frames without a common plane, and the patterns of these pairs (names as in patterns.txt).  One line per set of planes, exact signs.
usage: known_solids.py [FILE...]     without arguments: the solids recorded in the repository (needs numpy for the Roest-Vigh solid); FILE: more solids, JSON with "planes" or lines "n plane1 ... planen" (.txt)
known_solids.py control: how often other planes have such a pair
FLIPS=program flips (flips.cpp): solids without such a pair are changed by harmless flips until they have one """
import sys, json, itertools, os, random, subprocess
here = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(here)); sys.path[:0] = [here, R + '/code']
from grow import *
P = {l.strip() for l in open(here + '/patterns.txt')}
def signs(H): E = H + [INF]; return {t: sg(det4([E[i] for i in t])) for t in itertools.combinations(range(len(E)), 4)}
def sign(X, *t):
    t = list(t); s = 1
    for i in range(4):
        for j in range(3-i):
            if t[j] > t[j+1]: t[j], t[j+1] = t[j+1], t[j]; s = -s
    return s*X[tuple(t)]
def order(X, n, w, turn, e):         # the five planes of w and infinity in the order of the coefficients of e (None if two are equal); the vectors are turned so that they have a positive relation
    g = list(w) + [n]; c = lambda *t: sign(X, *t)*turn[t[0]]*turn[t[1]]*turn[t[2]]*turn[t[3]]; up = [0]*5
    for l, m in itertools.permutations(range(5), 2):
        r = [i for i in range(5) if i not in (l, m)]; inv = (sum(l > i for i in r) + m) % 2; s = c(e, *[g[i] for i in r])*c(*g[:4])*(-1 if inv else 1); up[l] += s > 0
        if not s: return None
    return sorted(range(5), key=lambda i: up[i])
def framed(X, n):                    # all frames
    r = []
    for w in itertools.combinations(range(n), 4):
        g = list(w) + [n]; c = [(-1)**i*sign(X, *[g[j] for j in range(5) if j != i]) for i in range(5)]; turn = [1]*(n+1)
        for i in range(4): turn[w[i]] = c[i]*c[4]
        if not all(c): continue
        o = [order(X, n, w, turn, e) for e in range(n) if e not in w]
        if all(o) and all(x in (o[0], o[0][::-1]) for x in o): r.append((w, o[0], turn))
    return r
def variants(X, n, F):               # names of the pattern for every pair of frames without a common plane, for all numberings
    out = set()
    for a, b in itertools.combinations(F, 2):
        if set(a[0]) & set(b[0]): continue
        turn = [x*y for x, y in zip(a[2], b[2])]
        for f, g in ((a, b), (b, a)):
            for o in (f[1], f[1][::-1]):
                for p in (g[1], g[1][::-1]):
                    d = lambda u, q, v, r: ''.join('+' if order(X, n, u[0], turn, v[0][i]) == q else '-' for i in r if i < 4)
                    out.add('%d %d %s %s' % (o.index(4), p.index(4), d(f, o, g, p), d(g, p, f, o)))
    return out & P
def add(name, H, cells):
    H = [[Q(str(x)) if isinstance(x, float) else Q(x) for x in h] for h in H]; n = len(H); X = signs(H); F = framed(X, n); pairs = sum(not set(a[0]) & set(b[0]) for a, b in itertools.combinations(F, 2)); note = ''
    if not pairs and cells and all(X.values()) and 'FLIPS' in os.environ:
        r = subprocess.run([os.environ['FLIPS'], '30000'], input='%d %d\n%s\n%d\n%s\n' % (n, len(X), '\n'.join('%d %d %d %d %d' % (*t, s) for t, s in X.items()), len(cells), ' '.join(map(str, cells))), capture_output=True, text=True).stdout.splitlines()
        if len(r) == 2: X = {t: 1 if c == '+' else -1 for t, c in zip(X, r[1])}; F = framed(X, n); note = ' after %s harmless flips' % r[0].split()[3]
    print(n, name, 'pairs', pairs, 'pattern', ' / '.join(sorted(variants(X, n, F))) or 'none', note, flush=True)
def both(f): d = json.load(open(f)); return d['planes'], d.get('cells')
J = lambda f: both(R + '/' + f)
def lines(f, name):
    seen = set()
    for i, l in enumerate(open(f)):
        x = l.split(); n = int(x[0]); k = tuple(sorted(tuple(round(float(v), 4) for v in h.split(',')) for h in x[1:1+n]))
        if k not in seen: seen.add(k); add('%s line %d' % (name, i + 1), [[Q(v) for v in h.split(',')] for h in x[1:1+n]], [int(v) for y in x[2+n:] for v in y.split(',') if v])
if sys.argv[1:] == ['control']:      # planes that carry no such solid: random ones, and the eight-face polyhedra of genus 0 to 2 in literature/
    def count(name, L):
        c = [framed(signs(H), len(H)) for H in L]; print(name, len(c), 'sets, with a pair', sum(any(not set(a[0]) & set(b[0]) for a, b in itertools.combinations(F, 2)) for F in c), ', with a frame', sum(map(bool, c)), flush=True)
    for n, N in ((8, 1000), (9, 400), (10, 300), (11, 300), (12, 200), (16, 60)): rng = random.Random(7); count('%d random planes' % n, [[[Q(round(rng.gauss(0, 1)*10**6)) for _ in range(4)] for _ in range(n)] for _ in range(N)])
    for g in range(3): count('polyhedra with 8 faces, genus %d' % g, [[[Q(x) for x in h] for h in json.loads(l)['planes']] for l in open(R + '/literature/fransys-eight-face-polyhedra/octahedra_genus%d.jsonl' % g)])
    sys.exit()
for f in sys.argv[1:]:
    if f.endswith('.txt'): lines(f, os.path.basename(f))
    else: add(os.path.basename(f), *both(f))
if len(sys.argv) == 1:
    add('Mizhaev', [list(map(int, p)) for p in json.load(open(R + '/literature/mizhaev2026-planes.json'))['planes_abcd_zero_form']], None)
    import control_rost_vigh as CR
    add('Roest-Vigh', CR.build()[0], None)
    for f in ('s1_10_genus6', 's1_11_genus8', 's1_12_genus10', 's1_16_genus21', 's1_24_genus55'): add(f, *J('witnesses/' + f + '.json'))
    E = 'experiments/E-261222-02-fifteen-faces-by-merging/results/'
    add('E-261222-02 11-merge-a_0', *J(E + 'pilot/11-merge-a_0.json')); add('E-261222-02 16_cdf9104c2943', *J(E + 'solids/16_cdf9104c2943.json'))
    for f in ('s1_10_genus6', 's1_11_genus8', 's1_12_genus10', 's1_16_genus21'): add(f + '_polished', *J('witnesses/' + f + '_polished.json'))
    for f in ('11-faces-16-solids.txt', '12-faces-16-solids.txt', '16-faces-112-solids.txt'): lines(R + '/reviews/2026-12-22-joint-annealing/families/' + f, f)
    lines(R + '/' + E + 'pilot/12-faces-79-solids.txt', '12-faces-79-solids.txt')
