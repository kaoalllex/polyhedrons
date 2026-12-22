# usage: plate_map.py FILE LINE bx,by,bz x [t1,t2,...]      base = common plane of the bundle
# plates over the plane P0: rows t = distance from V2 (1 = the line L2 = V1V3), columns s = direction (0 = along L3 to V1, 1 = along L1 to V3; s < 0 beyond L3, s > 1 beyond L1)
import sys; from sections import *
S=[-2.5,-1.2,-.6,-.3,-.08,.08,.5,.92,1.08,1.3,1.6,2.2,3.5]; T=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [-.3,.04,.12,.2,.29,.5,.9,1.05,1.5]
print('      s '+' '.join(('%.2f'%s).ljust(2*k+1) for s in S))
for t in T: print('t %.2f  '%t+' '.join(stack(V[1]+t*((1-s)*(V[0]-V[1])+s*(V[2]-V[1]))) for s in S))
