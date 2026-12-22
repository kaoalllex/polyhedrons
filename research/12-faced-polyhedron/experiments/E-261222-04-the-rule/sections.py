# macroscopic reading of a nested four-bundle solid: usage sect.py FILE LINE k a1,b1 ...   planes are regenerated with a tiny bundle width, the cells are taken from the file
import numpy as np, sys
from gen import *
def load(f,ln): 
    l=open(f).read().split('\n')[ln].split(); n=int(l[0]); return n,set(int(x) for x in l[n+2:])
n,cells=load(sys.argv[1],int(sys.argv[2])); k=int(sys.argv[3]); L=[tuple(float(x) for x in s.split(',')) for s in sys.argv[4:]]
E=1e-6; Us=bundle(L,.3,E); H=planes(Us); ax=['x','y','z']
def lab(i): return i+1
# stack over a point p of P0 with p.(1,1,1)=-1
def stack(p):
    f=-(Us@p); o=sorted(range(k),key=lambda i:f[i])              # inside = larger x+y+z ; sheet i lies at offset f_i along (1,1,1)/3
    f=np.array(f); z=[f[i] for i in o]; m0=0
    v=H[:,:3]@p+H[:,3]; base=sum(1<<i for i in range(n) if i%4!=0 and v[i]>0); s=[]
    for c in range(k+1):
        m=base
        for r,i in enumerate(o):
            if r<c: m|=1<<(4*i)
        s.append(m in cells)
    return ''.join(('#' if s[j] else '.')+(str(lab(o[j])) if s[j]!=s[j+1] else ' ') for j in range(k))+('#' if s[k] else '.')
def pt(b): return np.array(b,float)@V/sum(b)
br=[0]+[x[0] for x in L]+[1.]
S=[pt((q/4,1-q/2,q/4)) for q in [(u+v)/2 for u,v in zip(br,br[1:])]]
print('P0, stacks from outside to inside. corner V2, strips from V2 to the middle:',' | '.join(stack(p) for p in S),' centre',stack(pt((1,1,1))),'V1',stack(pt((.98,.01,.01))),'V3',stack(pt((.01,.01,.98))),'M2',stack(pt((.49,.02,.49))))
for nm,i,j,o in (('beyond L3',1,0,2),('beyond L1',1,2,0)):
    r=[]
    for u,v in zip(br,br[1:]): 
        b=[0]*3; b[i]=1-(u+v)/4+.0005; b[j]=(u+v)/4; b[o]=-.0005; r.append(stack(pt(b)))
    b=[0]*3; b[i]=.2; b[j]=.8005; b[o]=-.0005; r.append(stack(pt(b))); print(' ',nm,'from V2 to the far end:',' | '.join(r))
print('  beyond L2',stack(pt((.5,-.001,.501))),' behind V1',stack(pt((1.002,-.001,-.001))),'V2',stack(pt((-.001,1.002,-.001))),'V3',stack(pt((-.001,-.001,1.002))))
def grid(p,a,b=0):   # p on the common line of bundle b (0) and bundle a: k+1 by k+1 states; rows = sheets of P0 from outside, columns = sheets of Pa from outside
    fr=H[[4*i for i in range(k)]]@np.r_[p,1]; fa=H[[4*i+a for i in range(k)]]@np.r_[p,1]
    ro=sorted(range(k),key=lambda i:-fr[i]); ca=sorted(range(k),key=lambda i:-fa[i])   # the sheet with the largest value is crossed first when coming from outside
    oth=sum(1<<q for q in range(n) if q%4 not in (0,a) and H[q,:3]@p+H[q,3]>0); G=[]
    for r in range(k+1):
        row=''
        for c in range(k+1):
            m=oth|sum(1<<(4*ro[x]) for x in range(r))|sum(1<<(4*ca[x]+a) for x in range(c)); row+='#' if m in cells else '.'
        G.append(row)
    return [lab(i) for i in ro],[lab(i) for i in ca],G
def show(t,a,ps):
    print(t); G=[grid(p,a) for p in ps]
    print('   '+'   '.join('  '+' '.join(map(str,g[1])).ljust(2*k) for g in G))
    for r in range(k+1): print('   '+'   '.join((str(g[0][r-1]) if r else ' ')+' '+' '.join(g[2][r]).ljust(2*k) for g in G))
for t,a,i,j in (('line L3 = P0 & P3, from V2 to the middle',3,1,0),('line L1 = P0 & P1, from V2 to the middle',1,1,2)):
    ps=[]
    for u,v in zip(br,br[1:]): b=[0]*3; b[i]=1-(u+v)/4; b[j]=(u+v)/4; ps.append(pt(b))
    show(t+' (rows: sheets of P0, columns: sheets of the other bundle, both from outside)',a,ps)
show('line L2 = P0 & P2, middle',2,[pt((.5,0,.5))])
