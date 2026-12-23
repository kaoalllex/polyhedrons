"""Random planes with the same word as a known solid, then the exact search on each.
usage: wordtest.py FILE INDEX STEPS COUNT SEED SECONDS BIN KEEP TURN     KEEP=1 the word must stay, 0 free walk (control); TURN=1 partners of the half-turn move together
BIN: on_planes.cpp built for that number of planes as in ../2026-12-22-joint-annealing/on_planes.py"""
import sys, itertools, random, math, subprocess, time, os
from words import words
from fractions import Fraction as F
f,idx,steps,count,seed,sec,binf,keep,turn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),sys.argv[7],int(sys.argv[8]),int(sys.argv[9]); random.seed(seed)
L=[l for l in open(f) if l.strip()]; l=L[idx%len(L)]; a,h,c=l.split('|')[:3]; w=a.split(); n=int(w[0]); hh=[float(x) for x in h.split(',')]; H0=[[float(x)/y for x,y in zip(p.split(','),hh)] for p in w[1:n+1]]
def line(H): return '%d '%n+' '.join(','.join('%.17g'%x for x in p) for p in H)+' | 1,1,1,1 | 0'
W0=words(line(H0))[0]
def det(m):
    a,b,c,d=m; s=0
    def d3(p,q,r,i,j,k): return p[i]*(q[j]*r[k]-q[k]*r[j])-p[j]*(q[i]*r[k]-q[k]*r[i])+p[k]*(q[i]*r[j]-q[j]*r[i])
    return a[0]*d3(b,c,d,1,2,3)-a[1]*d3(b,c,d,0,2,3)+a[2]*d3(b,c,d,0,1,3)-a[3]*d3(b,c,d,0,1,2)
t0=time.time(); done=hit=0; res=[]
for k in range(count):
    if time.time()-t0>sec: break
    H=[p[:] for p in H0]; acc=0
    for s in range(steps):
        p=random.randrange(4,n); q=H[p][:]; z=[x*math.exp(.6*random.gauss(0,1)) if random.random()<.5 else x for x in q]
        if not turn: G=[r[:] for r in H]; G[p]=z
        elif p==n-1 and n%2: z[2]=z[0]; z[3]=z[1]; G=[r[:] for r in H]; G[p]=z
        else: m=p^1; G=[r[:] for r in H]; G[p]=z; G[m]=[z[2],z[3],z[0],z[1]]
        if max(abs(math.log(abs(x)/max(map(abs,z)))) for x in z)>9: continue
        if not keep or words(line(G))[0]==W0: H=G; acc+=1
    I=[[int(round(x/max(map(abs,p))*10**15)) for x in p] for p in H]; D=[det([I[i] for i in t]) for t in itertools.combinations(range(n),4)]
    if not all(D): continue
    fn='signs_%d_%d.tmp'%(os.getpid(),k); open(fn,'w').write(''.join('+' if d>0 else '-' for d in D)+'\n'); o=subprocess.run([binf,fn],capture_output=True,text=True).stdout.splitlines(); os.remove(fn); done+=1; hit+=len(o)>0; res.append(len(o))
print('index',idx,'keep' if keep else 'free','arrangements',done,'with a solid',hit,'solutions',res,'%.0f s'%(time.time()-t0))
