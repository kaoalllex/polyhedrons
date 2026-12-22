"""Tightest places of a solid. usage: active.py SOLID.json COUNT"""
import json, sys, itertools, numpy as np
d=json.load(open(sys.argv[1])); H=np.array(d['planes'],float); L={int(k):v for k,v in d['links'].items()}; n=len(H); H/=np.linalg.norm(H[:,:3],axis=1)[:,None]
vid={}; F=[]
for X in range(n):
    l=L[X]; F.append([vid.setdefault(tuple(sorted((X,l[i],l[(i+1)%len(l)]))),len(vid)) for i in range(len(l))])
tri=sorted(vid,key=vid.get); V=np.array([np.linalg.solve(H[list(t),:3],-H[list(t),3]) for t in tri]); D=max(np.linalg.norm(a-b) for a in V for b in V)
mult={}
for X in range(n):
    for Y in L[X]: mult[X,Y]=mult.get((X,Y),0)+1
ed={}
for X in range(n):
    m=len(F[X])
    for i in range(m): ed.setdefault(tuple(sorted((F[X][i-1],F[X][i]))),(X,L[X][i]))
out=[]
for (a,b),(X,Y) in ed.items(): out.append((np.linalg.norm(V[a]-V[b])/D,'edge',(X,Y),'ends',sorted(set(tri[a])-{X,Y}),sorted(set(tri[b])-{X,Y}),'mult',mult[X,Y]))
def ss(p1,q1,p2,q2):
    d1=q1-p1; d2=q2-p2; r=p1-p2; a=d1@d1; e=d2@d2; f=d2@r; c=d1@r; b=d1@d2; den=a*e-b*b; s=np.clip((b*f-c*e)/den,0,1) if den>1e-14*a*e else 0; t=(b*s+f)/e
    if t<0: t=0; s=np.clip(-c/a,0,1)
    elif t>1: t=1; s=np.clip((b-c)/a,0,1)
    return np.linalg.norm(r+d1*s-d2*t)
E=list(ed)
for (a,b),(c,e) in itertools.combinations(E,2):
    if {a,b}&{c,e}: continue
    out.append((ss(V[a],V[b],V[c],V[e])/D,'edges',ed[a,b],ed[c,e],'mult',mult[ed[a,b]],mult[ed[c,e]]))
for v,p in enumerate(V):
    for X in range(n):
        if X in tri[v]: continue
        dist=H[X,:3]@p+H[X,3]; q=p-dist*H[X,:3]; k=np.argmax(abs(H[X,:3])); u,w=(k+1)%3,(k+2)%3; Q=V[F[X]]; ins=False
        for i in range(len(Q)):
            A,B=Q[i-1],Q[i]
            if (A[w]>q[w])!=(B[w]>q[w]) and q[u]<(B[u]-A[u])*(q[w]-A[w])/(B[w]-A[w])+A[u]: ins=not ins
        if ins: out.append((abs(dist)/D,'vertex',tri[v],'face',X))
out.sort(key=lambda t:t[0]); print('diameter',D,'extent',abs(V).max(0)); G={}
for o in out[:int(sys.argv[2])]: print('%.3g'%o[0],*o[1:])
N=H/abs(H[:,3:]); print(np.round(N[::4],5) if n==16 else np.round(N,4))
