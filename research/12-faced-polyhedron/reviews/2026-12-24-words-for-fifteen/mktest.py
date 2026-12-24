"""The known solids with 11 faces without x, as base with 8 faces + pair: they must pass every filter of pairx.cpp.

    python3 mktest.py solids-11.txt BASESOL8 > TEST; TEST=TEST DICT=pairdict.txt ./pairx10 base-8.txt 1 1 /dev/null"""
import sys
from common import base_solids, cells, inner, read
seen=set()
for n,P,C in read(sys.argv[1]):
    if tuple(P) in seen: continue
    seen.add(tuple(P)); S=cells(P); sg=inner(P,C,S)
    for j in range(3):
        D=(4+2*j,5+2*j,10); keep=[i for i in range(n) if i not in D]; P8=[P[i] for i in keep]; B=base_solids(P8,sys.argv[2]); f=lambda m: sum((m>>q&1)<<i for i,q in enumerate(keep)); s8=f(sg)
        for b,s in B:
            if s!=s8: continue
            Q=P8+[P[D[0]],P[D[1]]]; side=s8|((sg>>D[0]&1)<<8)|((sg>>D[1]&1)<<9)
            print('10 %s | 1,1,1,1 | %s | %d'%(' '.join(','.join('%.17g'%x for x in p) for p in Q),' '.join(map(str,sorted(b))),side))
