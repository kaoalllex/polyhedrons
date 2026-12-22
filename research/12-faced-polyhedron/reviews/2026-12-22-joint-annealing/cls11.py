import sys, itertools, collections
from classify import solid_of, canon
fam = {}
for k, l in enumerate(open('pol/enum11s.txt')):
    if l.startswith('#'): continue
    r = solid_of(l); fam.setdefault(canon(r[1]), []).append(k)
print('family types', len(fam), [len(v) for v in fam.values()])
for f in sys.argv[1:]:
    for l in open(f):
        r = solid_of(l); L = r[1]; c = canon(L); m = collections.Counter(collections.Counter(L[a])[b] for a, b in itertools.combinations(range(len(L)), 2)); print(f, 'in the known family' if c in fam else 'NEW type', 'multiplicities', dict(sorted(m.items())), 'cells', len(l.split()) - 13)
