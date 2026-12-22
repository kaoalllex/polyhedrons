"""Inseparable pairs of planes (all signs agree) in the oriented matroid of planes + plane at infinity, contracted repeatedly. usage: insep.py FILE..."""
import sys, json, itertools
def det(A): return A[0][0] if len(A)==1 else sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)) if A[0][j])
for f in sys.argv[1:]:
    d=json.load(open(f)); H=[list(map(int,h)) for h in d['planes']]+[[0,0,0,1]]; n=len(H); S={}
    for q in itertools.combinations(range(n),4): v=det([H[i] for i in q]); S[q]=(v>0)-(v<0)
    def chi(q):
        s=1; q=list(q)
        for i in range(4):
            for j in range(3-i):
                if q[j]>q[j+1]: q[j],q[j+1]=q[j+1],q[j]; s=-s
        return s*S[tuple(q)]
    live=list(range(n)); groups={i:[str(i) if i<n-1 else 'inf'] for i in live}; log=[]
    while len(live)>5:
        P=[]
        for a,b in itertools.combinations(live,2):
            r={chi((a,)+t)*chi((b,)+t) for t in itertools.combinations([x for x in live if x not in (a,b)],3)}
            if len(r)==1: P.append((a,b,r.pop()))
        log.append((len(live),[('(%s)(%s)'%('+'.join(groups[a]),'+'.join(groups[b])),s) for a,b,s in P]))
        if not P: break
        a,b,_=P[0]; b,a=(b,a) if b!=n-1 else (a,b)          # drop b, keep a (never drop infinity)
        groups[a]=groups[a]+groups[b]; live.remove(b)
    print(f.split('/')[-1]); 
    for x in log: print('  ',x[0],'elements, inseparable:',x[1])
    print('   end',[groups[i] for i in live])
