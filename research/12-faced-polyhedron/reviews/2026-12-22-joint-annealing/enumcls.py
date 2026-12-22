import sys, collections, itertools
from fractions import Fraction as F
from classify import canon, solid_of
sys.path.insert(0, '../../code')
from ladder_exact import verify
cl = collections.OrderedDict(); sets = []
for k, l in enumerate(open(sys.argv[1])):
    w = l.split(); n = int(w[0]); cells = frozenset(map(int, w[n+2:])); r = solid_of(l)
    if r is None: print(k, 'not one disk per plane'); continue
    H, L = r; v = verify([list(map(F, h)) for h in H], L); c = canon(L); mult = collections.Counter(collections.Counter(L[a])[b] for a, b in itertools.combinations(range(n), 2))
    cl.setdefault(c, []).append(k); sets.append((k, cells)); print(k, 'cells', len(cells), 'embedded', v['EMBEDDED'], 'all pairs', v['all_pairs_adjacent'], v['V_E_F_chi'], 'genus', 1 - v['V_E_F_chi'][3]//2, 'faces', sorted(len(x) for x in L.values()), 'mult', dict(sorted(mult.items())), 'class', list(cl).index(c), flush=True)
print(len(cl), 'classes', [len(x) for x in cl.values()])
