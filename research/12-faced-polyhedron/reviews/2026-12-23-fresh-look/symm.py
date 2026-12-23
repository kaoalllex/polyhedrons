"""Keep only states that the half-turn a<->c, b<->d (planes 4,5 / 6,7 / ... exchanged, a last single plane fixed) leaves unchanged.  usage: symm.py IN OUT"""
import sys
k=t=0; seen=set()
with open(sys.argv[2],'w') as o:
    for l in open(sys.argv[1]):
        a,h,c=l.split('|')[:3]; n=int(a.split()[0]); S=set(map(int,c.split())); g=[2,3,0,1]+[i^1 if (i|1)<n-(n%2) else i for i in range(4,n)]; t+=1
        im=lambda s:sum(1<<g[p] for p in range(n) if s>>p&1)
        key=(tuple(sorted(S)),a[:200])
        if {im(s) for s in S}==S and key not in seen: seen.add(key); o.write(a+'|'+h+'| '+' '.join(map(str,sorted(S)))+'\n'); k+=1
print(sys.argv[1],t,'states,',k,'symmetric')
