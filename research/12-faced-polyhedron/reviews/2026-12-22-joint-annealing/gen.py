import sys, collections
from classify import solid_of
c = collections.Counter()
for f in sys.argv[2:]:
    for k, l in enumerate(open(f)):
        if k >= int(sys.argv[1]): break
        r = solid_of(l)
        if r is None: c['pieces'] += 1; continue
        L = r[1]; E = sum(len(L[x]) for x in range(len(L)))//2; c[(len(L), 'E', E, 'genus', (E//3 - len(L) + 2)//2)] += 1
print(dict(c))
