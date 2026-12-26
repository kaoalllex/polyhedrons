"""every known type with 11 faces in the frame of its hub: planes E (0), C (d), A (a), B (1), D (2'), each with its image, F (x) last.  usage: python3 frame.py OUT"""
import sys
import numpy as np
first=[0,4,6,10,14,18,20,22,23,25,26,28]
L=open('../2026-12-24-words-for-fifteen/solids-11.txt').read().split('\n'); im={0:2,1:3,2:0,3:1,10:10}; im.update({i:i^1 for i in range(4,10)})
o=open(sys.argv[1],'w')
for t,k in enumerate(first):
    P=np.array([[float(z) for z in p.split(',')] for p in L[k].split('|')[0].split()[1:]]); P/=np.linalg.norm(P,axis=1)[:,None]
    od=np.stack([P[:,0]-P[:,2],P[:,1]-P[:,3]],1); ev=np.stack([P[:,0]+P[:,2],P[:,1]+P[:,3]],1); hub=[4,3,0,6,9]
    Q=np.hstack([od,ev]); p=np.linalg.svd(Q[hub+[10]])[2][3]; x=ev[10]; pe=p[2:]-x*(x@p[2:])/(x@x)       # x exactly through the hub
    h=lambda i:np.array([od[i]@p[:2],od[i]@np.array([-p[1],p[0]]),ev[i]@pe,ev[i]@x/(x@x)])
    rows=[]
    for i in hub:
        a=h(i); a/=a[0]; a/= (1-a[2])/2; b=h(im[i]); rows+=[a,np.array([-a[0],-a[1],a[2],a[3]])]
    rows.append(np.array([0,0,0,1.])); o.write('%d '%(t+1)+' '.join(','.join('%.15g'%z for z in r) for r in rows)+'\n')
    print(t+1,' '.join('(%.2f %.2f; %+.3f)'%(r[1],r[3],(r[0]+r[2])/2) for r in rows[:10:2]))
