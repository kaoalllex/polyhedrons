"""Rewrite D2 solids near the lines {x+y=0,z=-1}, {x=y,z=1} into the frame of the pencils {x=0,z=-1}, {y=0,z=1}: u=(x+y)/sqrt2, v=(x-y)/sqrt2."""
import sys, math
q=math.sqrt(.5)
for f in sys.argv[1:]:
    for l in open(f):
        w=l.split(); n=int(w[0]); out=[]
        for p in w[1:n+1]:
            a,b,c,d=map(float,p.split(',')); out.append('%.17g,%.17g,%.17g,%.17g'%((a+b)*q,(a-b)*q,c,d))
        r=w[n+1:]; r=r[1:] ; print(n,*out,'cells',*r)
