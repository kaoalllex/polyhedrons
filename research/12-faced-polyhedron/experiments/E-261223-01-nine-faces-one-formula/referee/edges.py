from audit import read
from itertools import combinations, product
from collections import Counter

for order in (2,3):
    names,clauses=read('C'+str(order))
    ids={v:i for i,v in enumerate(names)}
    def rotate(i,k):
        return i if order==2 and i==8 else (i//order)*order+(i+k)%order
    def rep(indices):
        return min((tuple(sorted(rotate(i,k) for i in indices)),k) for k in range(order))
    expected=[]
    copies=0
    for a,b in combinations(range(9),2):
        if rep((a,b))[1]:
            continue
        choices=[]
        for c in set(range(9))-{a,b}:
            t,k=rep((a,b,c))
            if order==2 and t[2]==8 and t[0]//2==t[1]//2:
                continue
            copies+=int(k!=0)
            for s in (0,1):
                e=ids['edge',(a,b,c,s)]
                choices.append(e)
                octants=[]
                for x,y in product((0,1), repeat=2):
                    signs={rotate(a,k):x,rotate(b,k):y,rotate(c,k):s}
                    o=sum(signs[j]<<i for i,j in enumerate(t))
                    octants.append(ids['octant',t+(o,)])
                for pattern in product((-1,1),repeat=4):
                    if sum(pattern)%4==0:
                        expected.append([-e]+[i*z for i,z in zip(octants,pattern)])
        expected.append(choices)
    normal=lambda rows:Counter(tuple(sorted(c)) for c in rows)
    assert normal(expected)==normal(clauses['p'])
    print(order,'adjacency matched',len(expected),'nonrepresentative triples used',copies)
