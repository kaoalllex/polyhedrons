# the six different faces of a shape, flat and to one scale, one row for each shape:  flat.py PICTURE.png "TITLE=OUT.txt@START.json" ...
import sys, json, numpy as np
def faces(f, s):
    if s: w=[list(map(float,l.split())) for l in open(f).read().strip().split('\n')]; H=np.array(w[1:13]); L=json.load(open(s))['links']
    else: d=json.load(open(f)); H=np.array(d['planes'],float); L=d['links']
    n=len(H); idx={}; V=[]; F=[]
    for X in range(n):
        c=[]
        for i,l in enumerate(L[str(X)]):
            t=tuple(sorted((X,l,L[str(X)][(i+1)%len(L[str(X)])])))
            if t not in idx: idx[t]=len(V); V.append(np.linalg.solve(H[list(t),:3],-H[list(t),3]))
            c.append(idx[t])
        F.append(c)
    V=np.array(V); D=max(np.linalg.norm(V-v,axis=1).max() for v in V); out=[]
    for X in range(0,n,2):
        h=H[X,:3]/np.linalg.norm(H[X,:3]); P=V[F[X]]/D; P=P-P.mean(0); u,sv,vt=np.linalg.svd(P-np.outer(P@h,h)); Q=P@vt[:2].T; Q-=(Q.max(0)+Q.min(0))/2; out.append((X+1,Q))
    return out
rows=sys.argv[2:]; U=250; o=[]; y=0
for r,a in enumerate(rows):
    t,_,p=a.partition('='); f,_,s=p.partition('@'); Fs=sorted(faces(f,s),key=lambda q:-np.ptp(q[1][:,0])); h=max(np.ptp(q[1][:,1]) for q in Fs)*U+16; o.append('<text x="12" y="%d" font-family="Helvetica" font-size="17" fill="#1b3a4b">%s</text>'%(y+22,t)); y+=30; x=12
    for X,Q in Fs:
        w=np.ptp(Q[:,0])*U; o.append('<polygon points="%s" fill="#8fc7e8" stroke="#1b3a4b" stroke-width="1.2" stroke-linejoin="round"/>'%' '.join('%.1f,%.1f'%(x+w/2+a*U,y+h/2-b*U) for a,b in Q)); x+=w+16
    y+=h+8; W=max(x,globals().get('W',0))
open(sys.argv[1],'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"><rect width="100%%" height="100%%" fill="white"/>%s</svg>'%(W,y,''.join(o))); print(int(W),int(y))
