"""How the solids with 11 faces follow from the solid with 8 faces on eight of their planes: for every kind of cell, how often it is solid and empty.

    python3 cellrule.py solids-11.txt BASESOL8          # BASESOL8: basesol.cpp of ../2026-12-24-balanced-planes compiled for 8 planes"""
import collections, sys
from common import base_solids, cells, inner, read
sols=list(read(sys.argv[1])); tab=collections.Counter(); tab2=collections.Counter(); used=0
for n,P,C in sols:
    S=cells(P); sg=inner(P,C,S)
    for j in range(3):
        D=(4+2*j,5+2*j,10); keep=[i for i in range(n) if i not in D]; P8=[P[i] for i in keep]; B=base_solids(P8,sys.argv[2])
        f=lambda m: sum((m>>k&1)<<i for i,k in enumerate(keep)); s8=f(sg)
        B=[b for b,s in B if s==s8]
        if not B: continue
        ok=[]
        for b in B:
            bad=0
            for c in S:
                z=c^sg; new=[z>>D[0]&1,z>>D[1]&1]; x=z>>10&1; i=f(c) in b; sol=c in C
                if not i and not any(new) and sol: bad+=1
                if i and all(new) and x and not sol: bad+=1
            ok.append((bad,b))
        bad,b=min(ok,key=lambda t:t[0]); used+=1; tab2['bases %d, rule violations %d'%(len(B),bad)]+=1
        for c in S:
            z=c^sg; core=bin(~c&15).count('1')
            if core>1: continue
            # new sheet on the side of ab / cd: U = the one with the inner side on ab
            a0=(sg>>D[0]&1)==0; u,d=(z>>D[0]&1,z>>D[1]&1) if a0 else (z>>D[1]&1,z>>D[0]&1); x=z>>10&1
            lev=bin(f(z)).count('1'); tab[(f(c) in b,u,d,x,lev,core),c in C]+=1
print('solids',len(sols),'base solids used',used,dict(tab2))
keys=sorted({k for k,_ in tab}); free=0; tot=0
agg=collections.Counter()
for k in keys: agg[k[:4],True]+=tab[k,True]; agg[k[:4],False]+=tab[k,False]
print('in base, new U inner, new D inner, x inner: solid / empty')
for k in sorted({k for k,_ in agg}): print('  ',k,agg[k,True],agg[k,False])
print('with the number of inner base planes: mixed classes only')
for k in keys:
    if tab[k,True] and tab[k,False]: print('  ',k,tab[k,True],tab[k,False]); free+=tab[k,True]+tab[k,False]
    tot+=tab[k,True]+tab[k,False]
print('cells in mixed classes',free,'of',tot)
print('determined classes (in base, U, D, x, inner base planes, core planes with the cell outside): solid / empty')
for k in keys:
    if not (tab[k,True] and tab[k,False]): print('  ',k,'total inner',sum(k[1:4])+k[4],'SOLID' if tab[k,True] else 'empty',tab[k,True]+tab[k,False])
