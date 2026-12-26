"""The hub recipe for solids with 11 faces (claude-2.md, section 3), written again from its formulas: random planes, our complete search, exact checks, exact comparison with the 12 known types.
usage: python3 hub.py FOLDER [CORES]      FOLDER holds solids11, made with
  bash ../2026-12-24-balanced-planes/cc.sh FOLDER/solids11 ../2026-12-25-blocks/solids.cpp 11      (needs numpy and scipy, about a minute on 6 cores)"""
import collections
import functools
import itertools
import json
import math
import os
import random
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'experiments', 'E-261225-01-beam-on-twelve-faces'))
import beam  # noqa: E402   the two exact checks
W = os.path.abspath(sys.argv[1])
beam.WORK = W
Q=list(itertools.combinations(range(11),4))
def det(m):
    a,b,c,d=m; s=lambda i,j:a[i]*b[j]-a[j]*b[i]; t=lambda i,j:c[i]*d[j]-c[j]*d[i]
    return s(0,1)*t(2,3)-s(0,2)*t(1,3)+s(0,3)*t(1,2)+s(1,2)*t(0,3)-s(1,3)*t(0,2)+s(2,3)*t(0,1)
def chi(P): return {q:(1 if det([P[i] for i in q])>0 else -1) if det([P[i] for i in q]) else 0 for q in Q}
def par(q):
    s=1
    for u in range(4):
        for w in range(u+1,4): s*=1 if q[u]<q[w] else -1
    return s
def key(P):
    P=[[int(x) for x in p] for p in P]; c=chi(P)
    if 0 in c.values(): return 'degenerate'
    g=lambda *q: par(q)*c[tuple(sorted(q))]
    best=None
    for x in range(11):
        for y in range(11):
            if x==y: continue
            rest=[z for z in range(11) if z!=x and z!=y]
            for r in rest:
                t={z:g(x,y,r,z) for z in rest if z!=r}
                o=[r]+sorted(t,key=functools.cmp_to_key(lambda i,j:-g(x,y,i,j)*t[i]*t[j]))
                for oo in (o,[o[0]]+o[:0:-1]):
                    n=[x,y]+oo; e=[1]*11       # turn planes over and mirror so that fixed places become +
                    f=lambda a,b,u,v: g(n[a],n[b],n[u],n[v])*e[a]*e[b]*e[u]*e[v]
                    G=f(0,1,2,3)
                    for z in range(4,11): e[z]=f(0,1,2,z)*G
                    m=None
                    for bits in range(16):
                        ee=[e[i]*(-1 if i<4 and bits>>i&1 else 1) for i in range(11)]
                        for z in range(4,11): ee[z]=g(n[0],n[1],n[2],n[z])*ee[0]*ee[1]*ee[2]*g(n[0],n[1],n[2],n[3])*ee[0]*ee[1]*ee[2]*ee[3]
                        s=g(n[0],n[1],n[2],n[3])*ee[0]*ee[1]*ee[2]*ee[3]
                        k=[]
                        for q in ((0,1,3,4),(0,2,3,4),(1,2,3,4)): k.append(s*g(*[n[i] for i in q])*ee[q[0]]*ee[q[1]]*ee[q[2]]*ee[q[3]])
                        if k==[1,1,1]: m=(ee,s); break
                    if m is None: continue
                    ee,s=m; w=0
                    for q in Q: w=w*2+(s*g(*[n[i] for i in q])*ee[q[0]]*ee[q[1]]*ee[q[2]]*ee[q[3]]>0)
                    if best is None or w<best: best=w
    return best
def exact(line,name):
    f=os.path.join(W,name+'.json'); r=beam.exact(line,f)
    return r['pass'],key(json.load(open(f))['planes']) if r['pass'] else None
def draw(R):
    e,t=3e-3,2e-5; pt=lambda y,z,o:(1+o,y,-1+o,z); ln=lambda:t*math.exp(R.gauss(0,1))
    a1=math.exp(R.uniform(math.log(2),math.log(66))); a2=a1*R.uniform(.1,.7); b1=R.uniform(.5,2); d=math.exp(R.uniform(math.log(.003),math.log(.1)))
    P=[pt(a1,a2,ln()),pt(-1,1,ln()),pt(0,0,e),pt(b1,1+d,-ln()),pt(R.uniform(-1.4,-.2)*e,R.uniform(-.7,.5)*e,-R.uniform(.5,7/3)*e)]
    L=[]
    for p in P: L+=[p,(-p[0],-p[1],p[2],p[3])]
    return L+[(0,0,0,1)]
def work(seed):
    R=random.Random(seed); D=[draw(R) for _ in range(300)]; perm=' '.join(str(i^1 if i<10 else 10) for i in range(11))
    o=subprocess.run([os.path.join(W,'solids11')],input=''.join(' '.join(','.join('%.17g'%x for x in p) for p in d)+' | '+perm+'\n' for d in D),capture_output=True,text=True).stdout.split('\n')
    k=0; hits=[]; end=collections.Counter(); got=False
    for l in o:
        if l.startswith('END'): end[l]+=1; k+=1; got=False
        elif l.startswith('S ') and not got: got=True; hits.append(exact('11 '+' '.join(','.join('%.17g'%x for x in p) for p in D[k])+' | - | '+' '.join(l.split()[2:]),'hub-%d-%d'%(seed,k)))
    return len(D),dict(end),hits
def known(a): return exact(a[1],'known-%d'%a[0])[1]
if __name__=='__main__':
    n=0; H=[]; E=collections.Counter()
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 6) as p:
        names={k:i+1 for i,k in enumerate(dict.fromkeys(p.map(known,enumerate(open(os.path.join(HERE,'..','2026-12-24-words-for-fifteen','solids-11.txt'))))))}
        for a,e,h in p.imap_unordered(work,range(100,112)): n+=a; H+=h; E.update(e)
    print(n,'plane sets',dict(E),'with a solid',len(H),'pass both exact checks',sum(x[0] for x in H),'known types',len(names),'types met',dict(collections.Counter(names.get(x[1],'NEW') for x in H if x[0])))
