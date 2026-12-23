"""A line of fb.cpp as JSON for verify_s1_cells.py: affine integer planes and cells.  usage: cellsjson.py FILE INDEX OUT.json"""
import sys, json
from fractions import Fraction as F
from parts import read
H,h,S=read([l for l in open(sys.argv[1]) if l.strip()][int(sys.argv[2])]); n=len(H)
# new affine coordinates x, y, z = v0/s, v1/s, v2/s with s = h.v (h has h3 != 0): v3 = (s - h0 v0 - h1 v1 - h2 v2)/h3
Q=[[p[0]-p[3]*h[0]/h[3],p[1]-p[3]*h[1]/h[3],p[2]-p[3]*h[2]/h[3],p[3]/h[3]] for p in H]; Z=[]
for q in Q:
    m=max(map(abs,q)); Z.append([int(round(x/m*10**18)) for x in q])
json.dump({'planes':Z,'cells':sorted(S)},open(sys.argv[3],'w'))
