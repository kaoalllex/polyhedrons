# macroscopic reading of a four-bundle solid.  usage: sections.py FILE LINE [bx,by,bz]    base = common plane of the bundle (default 1,1,1 after division by d)
import numpy as np, sys, itertools
from nested import V,D2
l=open(sys.argv[1]).read().split('\n')[int(sys.argv[2])].split(); n=int(l[0]); k=n//4; cells=set(int(x) for x in l[n+2:])
H=np.array([[float(x) for x in p.split(',')] for p in l[1:n+1]]); sd=np.sign(H[:,3]); rep=H[::4]/H[::4,3:4]; base=np.array([float(x) for x in sys.argv[3].split(',')]) if len(sys.argv)>3 else np.ones(3)
s0=np.sign(rep[0,:3]); assert np.all(sd==1) or np.all(sd==-1) or True
U=rep[:,:3]/base-1; E=1e-7
P=np.concatenate([np.concatenate([1+E*U[i],[1]])*D2 for i in range(k)])
# match the plane order inside each orbit with the file: sign patterns of the normal
P2=np.zeros_like(P)
for i in range(k):
    for a in range(4):
        h=H[4*i+a]/H[4*i+a,3]; b=[c for c in range(4) if np.all(np.sign(h[:3]*np.sign(base))==np.sign(D2[c,:3]))][0]; P2[4*i+a]=P[4*i+b]*sd[4*i+a]
bun=[[ [4*i+a for a in range(4) if np.allclose(np.sign(P2[4*i+a]*sd[4*i+a]),np.sign(D2[b]))][0] for i in range(k)] for b in range(4)]
H=P2; val=lambda p:H[:,:3]@p+H[:,3]
name=lambda i:'abcdefgh'[i]
out=lambda i,b,p:(H[bun[b][i],:3]@p+H[bun[b][i],3])*sd[bun[b][i]]     # >0: p is on the inner side of the sheet i of the bundle b
def setmask(p,free):   # free: dict plane -> bool (inner side)
    v=val(p); m=0
    for q in range(n):
        s=free[q] if q in free else v[q]*sd[q]>0
        if s==(sd[q]>0): m|=1<<q
    return m in cells
def stack(p):
    o=sorted(range(k),key=lambda i:-out(i,0,p)); r=''
    st=[setmask(p,{bun[0][i]:(o.index(i)<c) for i in range(k)}) for c in range(k+1)]
    for j in range(k): r+=('#' if st[j] else '.')+(name(o[j]) if st[j]!=st[j+1] else ' ')
    return r+('#' if st[k] else '.')
def grid(p,a):
    ro=sorted(range(k),key=lambda i:-out(i,0,p)); ca=sorted(range(k),key=lambda i:-out(i,a,p)); G=[]
    for r in range(k+1): G.append(''.join('#' if setmask(p,{**{bun[0][i]:ro.index(i)<r for i in range(k)},**{bun[a][i]:ca.index(i)<c for i in range(k)}}) else '.' for c in range(k+1)))
    return ro,ca,G
def pt(b): return np.array(b,float)@V/sum(b)
R={1:(1,2,0),2:(0,2,1),3:(0,1,2)}   # bundle a meets P0 in the line through V_i, V_j
if __name__=="__main__":
    for a,(i,j,o) in R.items():
        A,B=V[i],V[j]; ev=set()
        for x,y in itertools.combinations(range(k),2):
            for b,(q0,q1) in ((0,(A,B)),(a,(B,A))):
                w=U[x]-U[y]; f0,f1=w@q0,w@q1
                if abs(f0-f1)>1e-12: ev.add(round(f0/(f0-f1),6))
        if a==1: print('zeros of the pairs on L3, L1, L2 (0 = first vertex, 1 = second):'); 
        print('  L%d = P0 & P%d from V%d (0) to V%d (1): '%(a,a,i+1,j+1),' '.join('%s%s:%.3f'%(name(x),name(y),(U[x]-U[y])@A/((U[x]-U[y])@A-(U[x]-U[y])@B)) for x,y in itertools.combinations(range(k),2)))
        E0=[e for e in sorted(ev|{0.,1.})]; mids=[E0[0]-1]+[(u+v)/2 for u,v in zip(E0,E0[1:])]+[E0[-1]+1]; mids=[m for m,ok in zip(mids,[1]*len(mids)) if (len(sys.argv)<5 and 0<m<=.5000001) or len(sys.argv)>4]
        G=[]
        for m in mids: g=grid(A+(B-A)*m,a); G.append((m,)+g)
        print('     '+'  '.join(('%.2f'%g[0]).ljust(3+k) for g in G)); print('     '+'  '.join(('  '+''.join(name(c) for c in g[2])).ljust(3+k) for g in G))
        for r in range(k+1): print('     '+'  '.join(((name(g[1][r-1]) if r else ' ')+g[3][r]).ljust(3+k) for g in G))
    print('stacks of P0 from outside to inside: centre',stack(pt((1,1,1))))
