"""Move the fixed plane x of a grown state (position M-1 of the M old planes) to the end.  usage: lastx.py IN OUT M"""
import sys
m=int(sys.argv[3])-1
with open(sys.argv[2],'w') as o:
    for l in open(sys.argv[1]):
        a,h,c=l.split('|')[:3]; w=a.split(); n=int(w[0]); P=w[1:]; order=[i for i in range(n) if i!=m]+[m]; pos={p:i for i,p in enumerate(order)}
        o.write(' '.join([w[0]]+[P[i] for i in order])+' |'+h+'| '+' '.join(map(str,sorted(sum(1<<pos[i] for i in range(n) if int(s)>>i&1) for s in c.split())))+'\n')
