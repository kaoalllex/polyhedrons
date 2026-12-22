"""The corner at the axis {x=0,z=-1} of a solid near two pencils, layer by layer: sections y=const between consecutive events (cuts by the other pencil, triple points).
Every section is given by its boundary curves as sequences of lines (planes of the pencil, numbered 1.. by slope); a leading and trailing '|' means that the curve runs into the middle.
usage: layers.py FILE INDEX [y]    with y: the other axis (the frame is swapped)"""
import sys, itertools, collections
import numpy as np
def load(l,other=False):
    w=l.split(); n=int(w[0]); H=np.array([[float(x) for x in p.split(',')] for p in w[1:n+1]]); i=n+1+(w[n+1]=='cells'); c=w[i:]
    cells=set(map(int,c))
    if other: H=np.array([[h[1],h[0],-h[2],h[3]] for h in H])   # (x,y,z)->(y,x,-z) keeps the sign masks
    return n,H,cells
def layers(n,H,cells,show=True):
    X=[i for i in range(n) if not(abs(H[i][1])>3*abs(H[i][0]) and abs(H[i][1])>1e-6) and (abs(H[i][0])>1e-6 or H[i][2]*H[i][3]>0)]; Y=[i for i in range(n) if i not in X]
    # order by slope: direction (-h2,h0) of the line in the (x,z) plane pointing towards the middle (z up)
    ang={i:(np.arctan2(H[i][0]*np.sign(H[i][0] or 1),-H[i][2]*np.sign(H[i][0] or 1)))%np.pi for i in X}; X.sort(key=lambda i:-ang[i]); num={i:k+1 for k,i in enumerate(X)}
    cut=[(-(H[j][3]-H[j][2])/H[j][1],'cut',(j,)) for j in Y if abs(H[j][1])>1e-6]; ev=list(cut); lo,hi=min(c[0] for c in cut),max(c[0] for c in cut)
    for t in itertools.combinations(X,3):
        A=H[list(t)][:,:3]
        if abs(np.linalg.det(A))<1e-12: continue
        p=np.linalg.solve(A,-H[list(t)][:,3])
        if lo-3<p[1]<hi+3: ev.append((p[1],'tri',t))
    ev.sort(); cn={j:k+1 for k,(_,_,(j,)) in enumerate(sorted(cut))}; out=[]; prev=None
    def section(t):
        L={i:(H[i][0],H[i][2],H[i][1]*t+H[i][3]) for i in X}; pts={}
        yb=[(j,H[j][1]*t-H[j][2]+H[j][3]) for j in Y]   # signs of the other pencil are taken on the axis: the limit picture
        def mk(x,z,skip=()): return [(i, H[i][0]*x+H[i][1]*t+H[i][2]*z+H[i][3]) for i in X]+yb
        nx=collections.defaultdict(dict)
        for i in X:
            a,b,c=L[i]; d=np.array([-b,a])/np.hypot(a,b); o=-c*np.array([a,b])/(a*a+b*b); q=[]
            for k in X:
                if k==i: continue
                e,f,g=L[k]; den=e*d[0]+f*d[1]
                if abs(den)<1e-12: continue
                q.append((-(e*o[0]+f*o[1]+g)/den,k))
            q.sort(); s=[q[0][0]-1]+[(u[0]+v[0])/2 for u,v in zip(q,q[1:])]+[q[-1][0]+1]
            act=[]
            for v in s:
                x,z=o+v*d; m=sum(1<<r for r,val in mk(x,z) if val>0 and r!=i); act.append((m in cells)!=((m|1<<i) in cells))
            for r,(v,k) in enumerate(q):
                if act[r]!=act[r+1]: # the boundary turns from i to k
                    side=-1 if act[r] else 1; pts[(i,k)]=side
            # segments of i: maximal active runs
            run=None
            for r in range(len(act)+1):
                on=r<len(act) and act[r]
                if on and run is None: run=r
                if not on and run is not None:
                    a0=q[run-1][1] if run>0 else None; a1=q[r-1][1] if r-1<len(q) and r<=len(q) else None
                    if r==len(act): a1=None
                    nx[i][len(nx[i])]=(a0,a1); run=None
        # trace
        seg=[(i,)+e for i in nx for e in nx[i].values()]; used=set(); cur=[]
        def other(si,frm):
            i,a,b=seg[si]; return None
        idx=collections.defaultdict(list)
        for si,(i,a,b) in enumerate(seg):
            for u in (a,b):
                if u is not None: idx[(min(i,u),max(i,u))].append(si)
        def walk(si,end):
            path=[seg[si][0]]; used.add(si); u=seg[si][2] if end==1 else seg[si][1]
            while u is not None:
                key=(min(path[-1],u),max(path[-1],u)); nxt=[s for s in idx[key] if s not in used and seg[s][0]==u]
                if not nxt: return path,True
                s=nxt[0]; used.add(s); i,a,b=seg[s]; prev_=path[-1]; path.append(i); u=b if a==prev_ else a
            return path,False
        for si,(i,a,b) in enumerate(seg):
            if si in used or (a is not None and b is not None): continue
            p,_=walk(si,1 if a is None else 0); cur.append('|'+' '.join(str(num[x]) for x in p)+'|')
        for si in range(len(seg)):
            if si in used: continue
            p,_=walk(si,1); cur.append('('+' '.join(str(num[x]) for x in p)+')')
        return cur
    if show: print('  lines 1..%d = planes %s; cuts 1..%d = planes %s'%(len(X),X,len(cn),[j for j,_ in sorted(cn.items(),key=lambda a:a[1])]))
    adj=set()
    for (a,ka,ta),(b,kb,tb) in zip([(ev[0][0]-1,'',())]+ev,ev+[(ev[-1][0]+1,'',())]):
        if b-a<1e-9: continue
        s=section((a+b)/2)
        if ka=='cut' and show: print('  --- cut',cn[ta[0]],'at %.2f'%a)
        if s!=prev and s and show: print('     ',('  after triple '+' '.join(str(num[i]) for i in ta) if ka=='tri' else '').ljust(22),'   '.join(s))
        prev=s
if __name__=='__main__':
    l=open(sys.argv[1]).read().split('\n')[int(sys.argv[2])]; layers(*load(l,len(sys.argv)>3))
