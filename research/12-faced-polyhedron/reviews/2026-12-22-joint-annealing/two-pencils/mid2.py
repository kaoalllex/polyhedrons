"""Middle pattern (section z=0) of solids that lie near the pencils {x=0,z=-1} and {y=0,z=1}.  usage: mid2.py FILE [MAX]"""
import sys, collections
import numpy as np
def pattern(l):
    w=l.split(); n=int(w[0]); H=np.array([[float(x) for x in p.split(',')] for p in w[1:n+1]]); cells=set(map(int,w[n+2:]))
    X=[i for i in range(n) if abs(H[i][0])>3*abs(H[i][1]) and abs(H[i][0])>1e-3]; Y=[i for i in range(n) if abs(H[i][1])>3*abs(H[i][0]) and abs(H[i][1])>1e-3]; Z=[i for i in range(n) if i not in X+Y]
    xs=sorted((-H[i][3]/H[i][0],i) for i in X); ys=sorted((-H[i][3]/H[i][1],i) for i in Y); mx=[(a[0]+b[0])/2 for a,b in zip(xs,xs[1:])]; my=[(a[0]+b[0])/2 for a,b in zip(ys,ys[1:])]
    R=[]
    for y in my[::-1]:
        r=''
        for x in mx:
            v=H@np.array([x,y,0,1.]); m=sum(1<<i for i in range(n) if v[i]>0); r+='#' if m in cells else '.'
        R.append(r)
    return R,len(X),len(Y),Z,xs,ys
def norm(R):
    """the same pattern up to the symmetries of the rectangle and exchange of the pencils"""
    A=np.array([[c=='#' for c in r] for r in R]); out=[]
    for B in (A,A.T):
        for C in (B,B[::-1],B[:,::-1],B[::-1,::-1]): out.append(tuple(''.join('#' if x else '.' for x in r) for r in C))
    return min(out)
if __name__=='__main__':
    c=collections.Counter(); N=0
    for l in open(sys.argv[1]):
        R=pattern(l); c[(R[1],R[2],len(R[3]),norm(R[0]))]+=1; N+=1
        if len(sys.argv)>2 and N>=int(sys.argv[2]): break
    print(N,'solids'); 
    for (a,b,z,R),k in c.most_common(12): print('pencils',a,b,'horizontal',z,'count',k); print('\n'.join('   '+r for r in R))
