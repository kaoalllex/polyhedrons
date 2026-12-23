"""Exact check of the solids found by fa.cpp: planes in homogeneous coordinates, h = plane at infinity.  usage: chk.py FILE [MAX] [OUTPREFIX]"""
import sys, json, os, collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); J=R+'/reviews/2026-12-22-joint-annealing'
src=os.path.abspath(sys.argv[1]); mx=int(sys.argv[2]) if len(sys.argv)>2 else 50; pre=os.path.abspath(sys.argv[3]) if len(sys.argv)>3 else None
os.chdir(J); sys.path[:0]=[J]
import numpy as np
from tocand import solve
def affine(H,h):
    h=np.array(h)/np.linalg.norm(h); k=int(np.argmax(abs(h))); f=[i for i in range(4) if i!=k]
    # better numbers: an orthonormal basis of the complement of h
    Q=np.linalg.svd(h[None,:])[2]; B=np.vstack([Q[1:],h])      # rows: new coordinates
    return np.array(H)@np.linalg.inv(B)
def read(l):
    a,h,c=l.split('|'); w=a.split(); n=int(w[0]); H=[[float(x) for x in p.split(',')] for p in w[1:n+1]]; h=[float(x) for x in h.split(',')]; return H,h,set(map(int,c.split()))
if __name__=='__main__':
    N=collections.Counter()
    for i,l in enumerate(open(src)):
        if i>=mx: break
        H,h,C=read(l); P=affine(H,h); P=P/np.linalg.norm(P,axis=1)[:,None]; Qi=[tuple(int(round(x*10**13)) for x in p) for p in P]; r=solve(Qi,C)
        if not r: N['not valid']+=1; continue
        L,v=r; mult=sorted(collections.Counter(tuple(sorted((x,y))) for x in L for y in L[x] if x<y).values(),reverse=True); N[(v['V_E_F_chi'],v['all_pairs_adjacent'],tuple(sorted(len(L[x]) for x in L)))]+=1
        if pre: json.dump({'planes':[list(q) for q in Qi],'links':{str(k):list(x) for k,x in L.items()},'frame':H,'infinity':h,'cells':sorted(C)},open('%s_%d.json'%(pre,i),'w'))
    for k,v in N.most_common(): print(v,k)
