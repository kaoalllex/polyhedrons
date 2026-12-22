"""How the faces of a solid near the two pencils are cut by the middle plane z=0: number of pieces of every face towards the axis of its own pencil and towards the other axis, and where the pairs meet."""
import sys, os, math, itertools, collections
import numpy as np
D='/Users/a.konyaev/src/my/polyhedrons/research/12-faced-polyhedron/reviews/2026-12-22-joint-annealing'
def verts(H,L):
    V={}
    for X,l in L.items():
        for i in range(len(l)):
            t=tuple(sorted((X,l[i],l[(i+1)%len(l)])))
            if t not in V: V[t]=np.linalg.solve(np.array([H[k][:3] for k in t]),-np.array([H[k][3] for k in t]))
    return V
def kind(h): return 'x' if abs(h[0])>3*abs(h[1]) and abs(h[0])>1e-6 else 'y' if abs(h[1])>3*abs(h[0]) and abs(h[1])>1e-6 else ('F' if h[2]*h[3]>0 else 'G')
def report(H,L,show=True):
    V=verts(H,L); K=[kind(h) for h in H]; res={}; where=collections.defaultdict(set)
    for X,l in L.items():
        n=len(l); t=[tuple(sorted((X,l[i],l[(i+1)%n]))) for i in range(n)]; z=[V[a][2] for a in t]; pts=[]; up=[]  # polygon vertex i lies between the edges to l[i] and l[i+1]; the edge between vertices i and i+1 belongs to l[i+1]
        for i in range(n):
            j=(i+1)%n; Y=l[j]; side='x' if max(z[i],z[j])<0 else 'y' if min(z[i],z[j])>0 else 'm'; where[tuple(sorted((X,Y)))].add(side)
            if (z[i]>0)!=(z[j]>0): s=z[i]/(z[i]-z[j]); p=V[t[i]]+s*(V[t[j]]-V[t[i]]); pts.append((p[1] if K[X]=='x' else p[0],len(pts),z[j]>0))
        if not pts: res[X]=(1 if z[0]<0 else 0,1 if z[0]>0 else 0,0); continue
        m=len(pts); o=sorted(range(m),key=lambda i:pts[i][0]); seg={}
        for a,b in zip(o[::2],o[1::2]): seg[a]=b; seg[b]=a
        cnt=[0,0]
        for sd in (0,1):    # arcs on one side join crossing i and i+1 when the boundary is on that side after crossing i
            arc={}
            for i in range(m):
                if pts[i][2]==(sd==1): arc[i]=(i+1)%m; arc[(i+1)%m]=i
            seen=set()
            for i in range(m):
                if i in seen: continue
                cnt[sd]+=1; c=i
                while c not in seen: seen.add(c); d=arc[c]; seen.add(d); c=seg[d]
        res[X]=(cnt[0],cnt[1],m//2)
    if show:
        for X in sorted(L): print('   plane %2d (%s): pieces near axis x %d, near axis y %d, strips %d, sides %d'%(X,K[X],*res[X],len(L[X])))
        c=collections.Counter()
        for (a,b),w in where.items():
            k=''.join(sorted((K[a]+K[b]).replace('F','x').replace('G','y'))); c[(k,''.join(sorted(w)))]+=1
        print('   where the pairs meet:',dict(sorted(c.items())))
    return res,where,K
if __name__=='__main__':
    os.chdir(D); sys.path.insert(0,D); a=sys.argv[1:]; sys.argv=sys.argv[:1]
    from classify import solid_of
    for i,l in enumerate(open(a[0])):
        if len(a)>1 and i>=int(a[1]): break
        H,L=solid_of(l)[:2]; w=l.split(); H=[list(map(float,x.split(','))) for x in w[1:int(w[0])+1]]; print('solid',i); report(H,{int(k):list(v) for k,v in (L.items() if hasattr(L,'items') else enumerate(L))})
