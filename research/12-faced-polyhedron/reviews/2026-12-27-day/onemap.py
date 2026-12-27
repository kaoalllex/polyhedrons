"""One formula for all face maps at once: n planes with a half-turn (planes 2k, 2k+1 exchanged, the last one kept if n is odd), unknown outlines, unknown signs of all determinants of four planes.
After an idea of a blind session (Codex, 2026-12-27) for 15 faces; written anew for every n.
Unknown: edge (a,b,c,d), a < b: faces a, b share an edge with the corners abc and abd; in the outline of a the neighbours c, b, d follow each other, in that of b: d, a, c.
Rows of planes point outward, row n is (0,0,0,1).  Conditions: every two faces share an edge; every corner has its three edges; a corner is used once; the signs are an oriented matroid (order of the other rows around every two rows);
through a triple point that is no corner at most one of the three lines has an edge; at a corner the three folds and turns fit together.  Outlines with several rings are refused one after the other."""
import os,sys,time
from itertools import combinations,permutations,product
from collections import defaultdict
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
def parity(t): return (-1)**sum(a>b for a,b in combinations(t,2))
class One:
    def __init__(s,n,halfturn=True,adjacent=True,keep=False):
        s.keep=[] if keep else None; s.n=n; s.I=n; s.half=halfturn; s.kept=n-1 if halfturn and n%2 else None; s.ids={}; s.clauses=0; s.s=Cadical195(); s.t0=time.time(); s.one=s.var('one'); s.c([s.one])
        s.Q={}
        for t in combinations(range(n+1),4):
            u=tuple(map(s.g,t)); key=min(t,tuple(sorted(u))); v=s.var(('chi',key))
            if halfturn and tuple(sorted(u))==t and parity(u)==-1: v=0
            if key!=t: v*=parity(u)
            for p in permutations(t): s.Q[p]=parity(p)*v
        s.order(); s.E={}; H=range(n)
        for t in combinations(H,3):
            a,b,c=t
            if not s.Q[a,b,c,s.I]: continue
            l=[s.occ(a,b,c),s.occ(a,c,b),s.occ(b,c,a),s.corner(t)]
            for i,j in combinations(l,2): s.c([-i,-j])
        V=defaultdict(list); pair=defaultdict(set)
        for a,b in combinations(H,2):
            for c,d in permutations(set(H)-{a,b},2):
                e=(a,b,c,d)
                if e>s.mirror(e) or not s.Q[a,b,c,s.I] or not s.Q[a,b,d,s.I]: continue
                z=s.edge(e)
                for f in {e,s.mirror(e)}: V[f[0],f[1],f[3]].append(z); V[f[1],f[0],f[2]].append(z)
                pair[min((a,b),tuple(sorted(map(s.g,(a,b)))))].add(z)
        if adjacent:
            for p,o in pair.items(): s.c(sorted(o))
        s.T={}
        for t,o in V.items():
            v=s.T[s.turn(t)]=s.var(('vert',s.turn(t)))
            for z in o: s.c([-z,v])
            s.c([-v]+o)
            for x,y in combinations(o,2): s.c([-x,-y])
        for t,v in s.T.items():
            r=s.T.get(s.turn((t[1],t[0],t[2])))
            if r: s.c([-v,-r])
            s.c([-v,s.corner(tuple(sorted(t)))])
    def g(s,a): return a^1 if s.half and a<2*(s.n//2) else a
    def c(s,l):
        s.clauses+=1
        if s.keep is not None: s.keep.append(list(l))
        else: s.s.add_clause(l)
    def var(s,k): return s.ids.setdefault(k,len(s.ids)+1)
    def rep(s,t): return min(tuple(t),tuple(map(s.g,t)))
    def mirror(s,e): a,b,c,d=map(s.g,e); return (a,b,c,d) if a<b else (b,a,d,c)
    def turn(s,t):
        f=lambda a,b,c:[(a,b,c),(b,c,a),(c,a,b)]
        return min(f(*t)+f(*map(s.g,t)))
    def corner(s,t): return s.var(('corner',min(tuple(sorted(t)),tuple(sorted(map(s.g,t))))))
    def occ(s,a,b,c): return s.var(('occ',min((*sorted((a,b)),c),(*sorted((s.g(a),s.g(b))),s.g(c)))))
    def product(s,*x):      # variable for the product of signs
        if 0 in x: return 0
        sg=1; m=defaultdict(int)
        for v in x: sg*=1 if v>0 else -1; m[abs(v)]^=1
        l=sorted(k for k,o in m.items() if o)
        if not l: return sg*s.one
        if len(l)==1: return sg*l[0]
        k=('mul',*l); new=k not in s.ids; v=s.var(k)
        if new:
            for w in product([-1,1],repeat=len(l)):
                p=1
                for q in w: p*=q
                s.c([-i*q for i,q in zip(l,w)]+[v*p])
        return sg*v
    def order(s):           # around every two rows the others are in a cyclic order: all three-term Grassmann-Pluecker relations
        Q=s.Q; R0=range(s.n+1)
        for a,b in combinations(R0,2):
            if (a,b)>tuple(sorted(map(s.g,(a,b)))): continue
            R=[x for x in R0 if x not in (a,b)]; r=max(R,key=lambda i:(sum(1 for j in R if j!=i and Q[a,b,i,j]),i)); R.remove(r); N=[i for i in R if Q[a,b,i,r]]
            for p in set(R)-set(N):       # p is parallel to r
                i=N[0]
                for j in N[1:]:
                    x=s.product(Q[a,b,p,i],Q[a,b,r,i],Q[a,b,p,j],Q[a,b,r,j]); s.c([x])
            cmp={(i,j):s.product(Q[a,b,i,j],Q[a,b,i,r],Q[a,b,j,r]) for i,j in combinations(N,2)}
            for i,j,k in combinations(N,3):
                t=[x for x in (cmp[i,j],cmp[j,k],-cmp[i,k]) if x]
                if t: s.c(t); s.c([-x for x in t])
    def edge(s,e):
        if e in s.E: return s.E[e]
        a,b,c,d=e; z=s.E[e]=s.var(('edge',e)); Q=s.Q; I=s.I
        for i in (c,d): s.c([-z,s.corner((a,b,i))])
        for x in range(s.n):
            if x in e: continue
            f=s.product(Q[a,b,c,x],Q[a,b,c,I]); h=s.product(Q[a,b,d,x],Q[a,b,d,I]); o=[s.occ(a,b,x)] if Q[a,b,x,I] else []
            for i in (-1,1): s.c([-z,-i*f,i*h]+o)
        t0=s.product(Q[a,b,c,d],Q[a,b,c,I],Q[a,b,d,I])       # sign of the fold at this edge
        for t in ((a,c,b),(a,b,d)):
            k=Q[t[0],t[1],t[2],I]; w=[s.var(('fold',s.rep(q))) for q in ((t[0],t[1],t[2]),(t[1],t[2],t[0]),(t[2],t[0],t[1]))]; u=s.var(('fold',s.rep((b,a,c) if t[-1]==b else t)))
            s.c([-z,-t0,u]); s.c([-z,t0,-u])
            for i in (-1,1):
                s.c([-z,k]+[i*x for x in w])
                for x,y in combinations(w,2): s.c([-z,-k,-i*x,i*y])
        return z
    def key(s,e): return min(e,s.mirror(e))
    def outlines(s,M):       # None: some face has several rings (refused by clauses)
        E={e for e,z in s.E.items() if z in M}; E|=set(map(s.mirror,E)); 
        L=[]; bad=False
        for x in range(s.n):
            local={e for e in E if x in e[:2]}; rings=[]
            while local:
                e=e0=min(local); ring=[]
                while True:
                    local.discard(e); a,b,c,d=e; y,nx=(b,d) if a==x else (a,c); ring.append((y,e)); e=s.after[x,y,nx]
                    if e==e0: break
                rings.append(ring)
            if len(rings)>1:
                bad=True
                for r in rings:
                    if len({y for y,_ in r})<s.n-1 and len({y for y,_ in r}|{s.g(y) for y,_ in r if s.g(x)==x})<s.n-1: s.c([-s.E[s.key(e)] for _,e in r])
                s.c(sorted({-s.E[s.key(e)] for r in rings for _,e in r}))
            else: L.append([y for y,_ in rings[0]])
        return None if bad else L
    def solve(s,ass=(),lim=0):
        if lim: s.s.conf_budget(lim); return s.s.solve_limited(list(ass))
        return s.s.solve(list(ass))
    def find(s,ass=(),lim=0,sec=1e9):       # a map with one ring on every face, or False / None
        while True:
            r=s.solve(ass,lim)
            if r is not True: return r
            M=set(x for x in s.s.get_model() if x>0); E={e for e,z in s.E.items() if z in M}; E|=set(map(s.mirror,E)); s.after={}
            for a,b,c,d in E: s.after[a,c,b]=(a,b,c,d); s.after[b,d,a]=(a,b,c,d)       # on a: c then b; on b: d then a
            L=s.outlines(M)
            if L: return L
            if time.time()-s.t0>sec: return None
    def block(s,L): s.c([-s.E[s.key(e)] for e in {s.key(e) for e in edges(L)}])
def edges(L): return {(a,b,r[i-1],r[(i+1)%len(r)]) for a,r in enumerate(L) for i,b in enumerate(r) if a<b}
def read(f):
    B=[]; L=[l for l in open(f) if not l.startswith('#')]; i=0
    while i<len(L): k=int(L[i]); B.append((list(map(int,L[i+1].split())),[list(map(int,x.split()))[1:] for x in L[i+2:i+2+k]])); i+=2+k
    return B
if __name__=='__main__':
    """onemap.py N OUT.cnf [RINGS] [FILE.map INDEX f1,f2,..]     the formula as a file, OUT.names tells the edges.  RINGS: refuse faces of 3 .. RINGS edges from the start.  env HOLES: at most so many holes; NOSYM=1: no half-turn  FILE INDEX f1,..: the outlines of these faces and of their images are those of the map"""
    n=int(sys.argv[1]); out=sys.argv[2]; rings=int(sys.argv[3]) if len(sys.argv)>3 else 0; o=One(n,'NOSYM' not in os.environ,keep=True)
    if len(sys.argv)>4:
        g,L=read(sys.argv[4])[int(sys.argv[5])]; assert g==[o.g(a) for a in range(n)],'the faces 2k, 2k+1 must be images, the kept face the last one'
        keep={int(x) for x in sys.argv[6].split(',')}; keep|={o.g(x) for x in keep}; A={o.key(e) for e in edges(L)}; assert A<=set(o.E)
        for e,z in o.E.items():
            if e[0] in keep or e[1] in keep: o.c([z if e in A else -z])
    ek={}; seen=set()                       # on face x: corner p, edge to b, corner q
    for e,z in o.E.items():
        for a,b,c,d in {e,o.mirror(e)}: ek[a,c,b,d]=z; ek[b,d,a,c]=z
    for x in range(n):
        if x%2 and o.g(x)!=x: continue
        for k in range(3,rings+1):
            for t in permutations([y for y in range(n) if y!=x],k):
                if t[0]!=min(t): continue
                l=[ek.get((x,t[i-1],t[i],t[(i+1)%k])) for i in range(k)]
                if None not in l:
                    c=tuple(sorted({-z for z in l}))
                    if c not in seen: seen.add(c); o.c(list(c))
    if 'HOLES' in os.environ:                # at most so many holes: V = 4 HOLES - 4 + 2 N corners
        most=4*int(os.environ['HOLES'])-4+2*n; l=[v for k,v in o.ids.items() if k[0]=='corner']; w=[1 if tuple(sorted(map(o.g,k[1])))==k[1] else 2 for k in list(o.ids) if k[0]=='corner']; assert len(set(w))==1
        for c in CardEnc.atmost(l,most//w[0],top_id=len(o.ids),encoding=EncType.seqcounter).clauses: o.c(c)
        o.ids.update({('count',v):v for v in range(len(o.ids)+1,max(abs(x) for c in o.keep for x in c)+1)})
    with open(out,'w') as f: f.write('p cnf %d %d\n'%(len(o.ids),len(o.keep))); f.write(''.join(' '.join(map(str,c))+' 0\n' for c in o.keep))
    with open(out.replace('.cnf','.names'),'w') as f:
        for (a,b,c,d),z in o.E.items(): f.write('%d %d %d %d %d\n'%(z,a,b,c,d))
    print('n',n,len(o.ids),'variables',len(o.keep),'clauses')
