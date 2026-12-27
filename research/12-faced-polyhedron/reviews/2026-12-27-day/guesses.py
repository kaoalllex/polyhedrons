"""guesses.py BASE N MAPS KEEP TRY SECONDS SHARD SHARDS OUT LOG      many short guesses with Kissat: near-solids of MAPS, every choice of KEEP orbits that touch all others, its outlines written into the formula BASE.cnf (onemap.py), at most TRY seconds each
Each guess is one line of LOG: result (SAT, UNSAT, open), seconds, missing orbits of the near-solid, number of the map, orbits.  A guess that has a line in LOG is not tried again.  Full maps go to OUT.  env MAXM, NOSYM, SEED (another order of variables), SOLVER
Faces in several pieces are refused by clauses, kept in BASE.torn"""
import os,sys,time,random,signal,fcntl
from itertools import combinations
from pysat.solvers import Solver
base,n,f,keep,tmax,sec,sh,shs,out,log=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]),sys.argv[9],sys.argv[10]
t00=time.time(); HALF='NOSYM' not in os.environ; MAXM=int(os.environ.get('MAXM','99')); SEED=int(os.environ.get('SEED','0')); NAME=os.environ.get('SOLVER','kissat404'); two=2 if HALF else 1; orb=(n+1)//2 if HALF else n
g=lambda x:x^1 if HALF and x<n//2*2 else x
def mir(e): a,b,c,d=map(g,e); return (a,b,c,d) if a<b else (b,a,d,c)
ids={}; ed=[]
for l in open(base+'.names'): z,*e=map(int,l.split()); e=tuple(e); ed.append((z,e)); ids[e]=z; ids[mir(e)]=z
def outlines(R):
    F=[]
    for x in range(n):
        r=R[x]; s=set()
        if len(set(r))<n-1: F.append(None); continue
        for i in range(len(r)):
            y,p,q=r[i],r[i-1],r[(i+1)%len(r)]; z=ids.get((x,y,p,q) if x<y else (y,x,q,p))
            if z is None: s=None; break
            s.add(z)
        F.append(s)
    return F
G=[]; seen=set(); L=[l for l in open(f).read().split('\n') if l]; i=0; m=0; k=-1
while i<len(L):
    if L[i][0]=='#': m=int(L[i].split()[2]); i+=1; continue
    R=[list(map(int,x.split()))[1:] for x in L[i+2:i+2+n]]; i+=2+n; k+=1
    if m>MAXM: continue
    F=outlines(R); ok=[o for o in range(orb) if all(F[x] is not None for x in range(n) if x//two==o)]
    for c in combinations(ok,keep):
        pos=frozenset().union(*(F[x] for x in range(n) if x//two in c)); key=(pos,c)
        if key in seen: continue
        seen.add(key); G.append((m,k,c,pos))
random.Random(1).shuffle(G); G.sort(key=lambda t:t[0]); done=set()
if os.path.exists(log):
    for l in open(log): w=l.split(); done.add((int(w[3]),tuple(map(int,w[4].split(',')))))
mine=[t for t in G[sh::shs] if (t[1],t[2]) not in done]
if sh==0: print(len(G),'guesses,',len(done),'done before',flush=True)
T=open(base+'.cnf').read().split('\n'); nv=int(T[0].split()[2]); C=[list(map(int,l.split()))[:-1] for l in T[1:] if l]; del T; tl=set()
def more():
    r=[]
    if os.path.exists(base+'.torn'):
        for l in open(base+'.torn'):
            if l.endswith(' 0\n'):
                c=tuple(map(int,l.split()))[:-1]
                if c not in tl: tl.add(c); r.append(list(c))
    return r
if SEED:
    rnd=random.Random(SEED); perm=list(range(1,nv+1)); rnd.shuffle(perm); p=[0]+perm; back=[0]*(nv+1)
    for i in range(1,nv+1): back[p[i]]=i
    C=[[p[l] if l>0 else -p[-l] for l in c] for c in C]; rnd.shuffle(C)
else: p=back=list(range(nv+1))
def decode(M):
    E=set()
    for z,e in ed:
        if z in M: E|={e,mir(e)}
    after={}; Lm=[]; new=[]
    for x,y,c,d in E: after[x,c,y]=(x,y,c,d); after[y,d,x]=(x,y,c,d)
    for x in range(n):
        left={e for e in E if x in e[:2]}; rings=[]
        while left:
            e=s0=min(left); ring=[]
            while True:
                left.discard(e); y,nx=(e[1],e[3]) if e[0]==x else (e[0],e[2]); ring.append((y,e)); e=after[x,y,nx]
                if e==s0: break
            rings.append(ring)
        if len(rings)>1:
            for q in rings:
                nb={y for y,_ in q}; nb|={g(y) for y in nb} if g(x)==x else set()
                if len(nb)<n-1: new.append(sorted({-ids[e] for _,e in q}))
            new.append(sorted({-ids[e] for q in rings for _,e in q}))
        Lm.append([y for y,_ in rings[0]])
    return Lm,new
def child(t):
    m,k,c,pos=t; kept={x for x in range(n) if x//two in c}; unit=[[z if z in pos else -z] for z,e in ed if e[0] in kept or e[1] in kept]; own=[]
    while True:
        s=Solver(name=NAME,bootstrap_with=C+[[p[l] if l>0 else -p[-l] for l in q] for q in own+unit]); r=s.solve()
        if not r: os._exit(20)
        M={back[l] for l in s.get_model() if 0<l<=nv}; s.delete(); Lm,new=decode(M)
        if not new:
            with open(out,'a') as o: o.write('# missing 0 edges %d from map %d with %d missing, orbits %s\n%d\n%s\n'%(sum(map(len,Lm))//2,k,m,','.join(map(str,c)),n,' '.join(str(g(a)) for a in range(n)))+''.join(' '.join(map(str,[len(r)]+r))+'\n' for r in Lm))
            os._exit(10)
        own+=new
        with open(base+'.torn','a') as o: fcntl.flock(o,fcntl.LOCK_EX); o.write(''.join(' '.join(map(str,q))+' 0\n' for q in new))
cnt={'SAT':0,'UNSAT':0,'open':0}; spent=0
for t in mine:
    if time.time()-t00>sec: break
    C+=[[p[l] if l>0 else -p[-l] for l in q] for q in more()]; b=time.time(); pid=os.fork()
    if not pid: child(t)
    st=None
    while time.time()-b<tmax:
        q,w=os.waitpid(pid,os.WNOHANG)
        if q: st=os.waitstatus_to_exitcode(w); break
        time.sleep(.05)
    if st is None: os.kill(pid,signal.SIGKILL); os.waitpid(pid,0)
    r={10:'SAT',20:'UNSAT',None:'open'}.get(st,'error'); cnt[r]=cnt.get(r,0)+1; spent+=time.time()-b
    with open(log,'a') as o: o.write('%s %.1f %d %d %s\n'%(r,time.time()-b,t[0],t[1],','.join(map(str,t[2]))))
    if r=='SAT': print('*** SAT after %.1f s: map %d with %d missing orbits, orbits %s'%(time.time()-b,t[1],t[0],t[2]),flush=True)
print('shard',sh,':',cnt,'of',len(mine),'guesses, %.1f s each, %.0f s'%(spent/max(1,sum(cnt.values())),time.time()-t00),flush=True)
