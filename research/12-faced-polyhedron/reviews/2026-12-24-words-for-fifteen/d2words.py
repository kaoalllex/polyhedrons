"""Words with three half-turns for 4 + 4m planes (orders on ac and ad), for wordt.cpp; every two pairs of sheets must show one of the seven pair words of words.py (7) or one of those in the 12-face solids of the kind of P1 (p).

    python3 d2words.py 7 3 OUT          # 16 planes, 207 words; 7 2: 12 planes, 15 words"""
import itertools, os, sys, time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../2026-12-24-balanced-planes'))
import words as W
from words import *
S12={canon(sub(w,r)) for w in W12 for r in itertools.combinations(names(w),2)}
ALL=set(W.TWO); ALW={'7':ALL,'p':S12}[sys.argv[1]]; m=int(sys.argv[2])
# items (o,k): k=0 sheet, 1 image under r (a<->c,b<->d), 2 image under s (a<->b,c<->d), 3 under rs
def fullac(h): return h+[(o,k^1) for o,k in h[::-1]]
def fullad(h): return h+[(o,k^3) for o,k in h[::-1]]
def half_turn_word(ac,ad):
    # r-pairs: (o,0)-(o,1), (o,2)-(o,3); ad as it is; bd = s(ac)
    nm=lambda x: '%d.%d%s'%(x[0],x[1]&2,"'" if x[1]&1 else '')
    return ([nm(x) for x in ac],[nm(x) for x in ad],[nm((o,k^2)) for o,k in ac])
_m={}
def okpair(ac,ad,p,q):
    f=lambda v:[x for x in v if (x[0],x[1]>>1) in (p,q)]
    key=(tuple(f(ac)),tuple(f(ad)),tuple((o,k^2) for o,k in ac if (o,(k^2)>>1) in (p,q)))
    # normalise names
    nm={}; t=[]
    for part in key:
        for x in part:
            b=(x[0],x[1]>>1)
            if b not in nm: nm[b]=(len(nm),x[1]&1)
            t.append((nm[b][0],(x[1]&1)^nm[b][1]))
        t.append(None)
    t=tuple(t)
    if t not in _m:
        w=[[]]
        for x in t:
            if x is None: w.append([])
            else: w[-1].append('%d%s'%(x[0],"'" if x[1] else ''))
        w=tuple(w[:3]); s=half=w
        # canon wants the word with every sheet on ac before its partner allowed: names may start with either
        _m[t]=canon(w) in ALW
    return _m[t]
def cn(ac,ad):
    """canonical name of a D2 word: rename orbits, choose the representative k; swap of the roles of ac and bd is s itself; reversal is r"""
    best=None
    for rev in (0,):
        nm={}; t=[]
        for part in (ac,ad):
            for o,k in part:
                if o not in nm: nm[o]=(len(nm),k)
                t.append((nm[o][0],k^nm[o][1]))
        t=tuple(t); best=t if best is None or t<best else best
    # start from the other end / the other edge bd: apply s
    ac2=[(o,k^2) for o,k in ac]; 
    return best
def add(h1,h2,o):
    """h1: first half of ac, h2: first half of ad"""
    out=[]; old=[(x,y) for x in range(o) for y in (0,1)]
    def ins(h,choices):
        for c in choices:
            for i in range(len(h)+1):
                v=h[:i]+[(o,c[0])]+h[i:]
                for j in range(len(v)+1): yield v[:j]+[(o,c[1])]+v[j:]
    A=[]; seen=set()
    for v in ins(h1,[(0,2),(0,3)]):
        t=tuple(v)
        if t not in seen: seen.add(t); A.append(v)
    B=[]; seen=set()
    for v in ins(h2,[(0,1),(0,2),(3,1),(3,2)]):
        t=tuple(v)
        if t not in seen: seen.add(t); B.append(v)
    for u in A:
        ac=fullac(u)
        for v in B:
            ad=fullad(v)
            if not okpair(ac,ad,(o,0),(o,1)): continue
            if all(okpair(ac,ad,p,q) for p in old for q in ((o,0),(o,1))): out.append((u,v))
    return out
t0=time.time(); ws=add([],[],0); d={cn(fullac(u),fullad(v)):(u,v) for u,v in ws}; print('1 orbit',len(d),flush=True)
for o in range(1,m):
    n={}
    for u,v in d.values():
        for x,y in add(u,v,o): n.setdefault(cn(fullac(x),fullad(y)),(x,y))
    d=n; print(o+1,'orbits:',len(d),'words %.0f s'%(time.time()-t0),flush=True)
with open(sys.argv[3],'w') as f:
    for i,(u,v) in enumerate(d.values()): f.write('%d ; %s ; %s\n'%(i,' '.join('%d.%d'%x for x in fullac(u)),' '.join('%d.%d'%x for x in fullad(v))))
