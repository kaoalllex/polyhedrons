# warm search: move the lines of a fan a little, carry the cells, anneal them gently.  usage: warm.py DELTA SECONDS STEPS SEED THOT TCOLD KEEPFILE a,b a,b ...
import sys
from fans import *
d,sec,st,sd,th,tc,kf=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3],int(sys.argv[4]),sys.argv[5],sys.argv[6],sys.argv[7]; P=[tuple(map(float,x.split(','))) for x in sys.argv[8:]]
A0=np.array([2/a-1 for a,_ in P]); B0=np.array([2/b-1 for _,b in P]); k=len(P)+1; F=Fans(k,sd,d); rng=F.rng; q=k-1; tag='warm_%d_%d'%(k,sd); t0=time.time()
def run(Q):
    """Q: list of (A, B, cells) -> list of (energy, cells or None)"""
    open(tag+'.txt','w').write(''.join(raw(planes(bundle(A,B,d)),c)+'\n' for A,B,c in Q)); out=tag+'.keep'
    if os.path.exists(out): os.remove(out)
    env=dict(os.environ,SOL=tag+'.txt',FIXP='1',HOT='1',KEEP='12',KEEPTO=out,RB='1',SG='-1',PD='.5',PR='0',MD='1',EM='60',ES='0',TRY='1000000',TD='1e-15',TV='1e-16',ZM='0')
    r=subprocess.run(['./anw','D2',','.join('g'*k),'3600',str(rng.integers(1,10**6)),th,tc,st,'1','1','1.6','1.6','1'],env=env,text=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE).stderr
    R=[(99.,None)]*len(Q)
    if os.path.exists(out):
        for l in open(out): w=l.split(); R[int(w[0])]=(float(w[1]),list(map(int,w[w.index('cells')+1:])))
    for l in r.splitlines():
        w=l.split()
        if w[:1]==['T'] and w[2]!='deg' and abs(float(w[2]))<1e-6: R[int(w[1])]=(0.,R[int(w[1])][1])
    return R
def mut(A,B):
    for _ in range(300):
        s=rng.choice([.01,.03,.1,.25]); m=rng.random(q)<rng.choice([.25,.6]); a=np.exp(np.log(A)+rng.normal(0,s,q)*m); r=np.log(A/B)+rng.normal(0,s*.6,q)*m; b=a/np.exp(r); z=(a+1)/(b+1)
        if np.all(np.diff(a)<0) and np.all(np.diff(b)<0) and np.all(np.diff(z)>0) and np.all(np.diff(r)>0) and b.min()>1 and a.max()<60: return a,b
    return A,B
S0=[(A0,B0,list(map(int,l.split()[k*4+2:]))) for l in open(kf)]; pop=[(e,A,B,c) for (A,B,_),(e,c) in zip(S0,run(S0)) if c]; print('start',[p[0] for p in pop],flush=True); best=min(p[0] for p in pop); n=0; seen=collections.defaultdict(lambda:99.)
while time.time()-t0<sec and best>1e-6:
    Q=[]
    for _ in range(16): e,A,B,c=pop[min(rng.integers(0,len(pop)),rng.integers(0,len(pop)))]; Q.append((*mut(A,B),c))
    for (A,B,_),(e,c) in zip(Q,run(Q)):
        n+=1
        if c is None: continue
        kl=' '.join(F.cls(A,B)); seen[kl]=min(seen[kl],e); pop.append((e+1e-4*rng.random(),A,B,c))
        if e<best-1e-3: best=e; print('%4.0f s runs %d lowest %.1f %s %s'%(time.time()-t0,n,e,kl,lines(A,B)),flush=True); open(tag+'.best','a').write('%.2f %s\n'%(e,raw(planes(bundle(A,B,d)),c)))
    pop.sort(key=lambda p:p[0]); pop=pop[:24]
print('end %.0f s runs %d classes %d'%(time.time()-t0,n,len(seen)),' | '.join('%s %.1f'%(c,e) for c,e in sorted(seen.items(),key=lambda x:x[1])[:8]))
