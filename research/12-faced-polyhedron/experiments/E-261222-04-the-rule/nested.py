# nested four-bundle arrangement: n = 4k planes, group D2.  usage: gen.py DELTA a1,b1[,sign] a2,b2 ...   (k-1 lines, coarsest first)  -> one line in the raw format, all cells void but one
# plane i of the bundle P0 = {x+y+z+1=0}: (1+u_i, 1); u_i - (rest) = w_i, whose zero line cuts the edges at V2 at the fractions a, b of the half-edges V2-M3, V2-M1.
import numpy as np, sys
V=np.array([[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
D2=np.array([[1,1,1,1],[1,-1,-1,1],[-1,1,-1,1],[-1,-1,1,1]],float)
def w(a,b): return np.linalg.solve(V,[2*(1-a)/a+1,-1,2*(1-b)/b+1])
def bundle(lines,delta,eps=.2):
    u=[]; base=np.zeros(3); sc=eps
    for l in lines:
        s=l[2] if len(l)>2 else 1; x=w(l[0],l[1]); x=x/np.linalg.norm(x)*s
        u.append(base+sc*x); sc*=delta                 # this sheet is far, the others stay near base
    u.append(base); return np.array(u)
def planes(u): return np.concatenate([np.concatenate([1+x,[1]])*D2 for x in u])
def raw(P,cells=(0,)):
    P=P/np.linalg.norm(P[:,:3],axis=1)[:,None]
    return '%d '%len(P)+' '.join(','.join('%.17g'%x for x in h) for h in P)+' cells '+' '.join(map(str,cells))
if __name__=='__main__':
    L=[tuple(float(x) for x in s.split(',')) for s in sys.argv[2:]]
    P=planes(bundle(L,float(sys.argv[1]))); n=len(P)
    print(raw(P,[(1<<n)-1]))
