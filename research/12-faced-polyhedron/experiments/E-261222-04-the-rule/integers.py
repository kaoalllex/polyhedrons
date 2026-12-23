# integer planes with the exact D2 symmetry and the same signs of all 4x4 and 3x3 determinants as the raw candidate; then links and cells.  usage: integers.py RAW OUT
import sys, os, json, itertools, time, numpy as np
R_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'); sys.path[:0]=[R_+'/reviews/2026-12-22-joint-annealing',R_+'/code']; from tocand import solve; from links2cells import cells as l2c
l=open(sys.argv[1]).readline().split(); n=int(l[0]); P=np.array([[float(x) for x in p.split(',')] for p in l[1:n+1]]); C=set(map(int,l[n+2:]))
Q4=np.array(list(itertools.combinations(range(n),4))); Q3=np.array(list(itertools.combinations(range(n),3)))
def det_exact_sign(M):
    # float determinant with an error bound; exact integers only where the bound fails
    F=M.astype(float); d=np.linalg.det(F); lim=1e-11*np.prod(np.linalg.norm(F,axis=2),axis=1); s=np.sign(d).astype(int); bad=np.where(abs(d)<=lim)[0]
    for i in bad:
        A=[[int(x) for x in r] for r in M[i]]
        def D(A): return A[0][0] if len(A)==1 else sum((-1)**j*A[0][j]*D([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)) if A[0][j])
        v=D(A); s[i]=(v>0)-(v<0)
    return s
R=np.array([[int(round(x*2**60)) for x in h] for h in P],dtype=object); r4=det_exact_sign(R[Q4]); r3=det_exact_sign(R[Q3][:,:,:3]); print('zeros in the raw candidate',(r4==0).sum(),(r3==0).sum())
def ints(D):
    H=[]
    for j in range(0,n,4):
        g=P[j]/abs(P[j][3]); a=[int(round(x*D)) for x in g]
        for k in range(4): s=[1 if (P[j+k][q]>=0)==(P[j][q]>=0) else -1 for q in range(3)]; H.append([s[0]*a[0],s[1]*a[1],s[2]*a[2],a[3]])
    return H
ok=[]
for D in [int(x) for x in np.unique(np.round(np.geomspace(200,3e7,260)))][::-1]:
    H=np.array(ints(D),dtype=object); 
    if (det_exact_sign(H[Q4])==r4).all() and (det_exact_sign(H[Q3][:,:,:3])==r3).all(): ok.append(D)
print('scales with the same signs: smallest',min(ok) if ok else None,'number',len(ok)); D=min(ok); H=ints(D); t=time.time(); r=solve([tuple(h) for h in H],C); print('exact',r[1]['EMBEDDED'],r[1]['all_pairs_adjacent'],r[1]['V_E_F_chi'],'%.0f s'%(time.time()-t))
L={int(k):list(v) for k,v in r[0].items()}; json.dump({'planes':H,'links':{str(k):v for k,v in L.items()},'cells':sorted(l2c(H,L))},open(sys.argv[2],'w')); print('planes',H[::4])
