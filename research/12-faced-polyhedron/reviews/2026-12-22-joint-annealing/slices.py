"""Cross-sections of a D2 solid near the pencil line e = {u=0, z=-1}, u=x+y, v=x-y: planes u+A v +- s((1+B)z+(1-B))=0.
usage: slices.py SOLFILE INDEX OUT.png [scale]"""
import sys, zlib, struct, numpy as np
w = open(sys.argv[1]).read().split('\n')[int(sys.argv[2])].split(); n = int(w[0]); H = np.array([list(map(float, x.split(','))) for x in w[1:n+1]]); S = np.array(sorted(map(int, w[n+2:]))); k = n // 4
# normalise every orbit to the representative (l(1+A), l(1-A), m(1+B), m(1-B)), l, m > 0
FL = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]); inf = []
for j in range(k):
    a, b, c, d = H[4*j]; c4 = [t * np.array(h) for h in [(a, b, c, d), (a, -b, -c, d), (-a, b, -c, d), (-a, -b, c, d)] for t in (1, -1)]; r = [h for h in c4 if h[0] > 0 and h[1] > 0]; r.sort(key=lambda h: -(h[2]+h[3])); h = r[0]
    inf.append(((h[2]+h[3])/(h[0]+h[1]), (h[0]-h[1])/(h[0]+h[1]), (h[2]-h[3])/(h[2]+h[3]), 2*h[2]/(h[0]+h[1]), 2*h[3]/(h[0]+h[1]), j))
inf.sort(); print('s, A, B, m(1+B), m(1-B), orbit'); [print(['%.3g' % x for x in t[:5]], t[5]) for t in inf]
order = [t[5] for t in inf]; name = {}
for r, j in enumerate(order):
    for i in range(4):
        h = H[4*j+i]; near = abs(h[0]*1 - h[1]*1) < abs(h[0] + h[1]); name[4*j+i] = ('p' if near else 'q') + str(r+1)
P = [i for i in range(n) if name[i][0] == 'p']; Q = [i for i in range(n) if name[i][0] == 'q']
def cutv(i):      # crossing of e (x=t, y=-t, z=-1) with a q plane: v = 2t
    a, b, c, d = H[i]; return 2 * (c - d) / (a - b)
cuts = sorted((cutv(i), name[i]) for i in Q); print('cuts', [('%.3g' % c, m) for c, m in cuts])
def lines(v):     # p-plane i in (u, z') with z = -1 + z':  a x + b y + c z + d, x=(u+v)/2, y=(u-v)/2
    return {i: ((H[i][0]+H[i][1])/2, H[i][2], (H[i][0]-H[i][1])/2*v - H[i][2] + H[i][3]) for i in P}
def crossings(v):
    L = lines(v); C = []
    for x in range(len(P)):
        for y in range(x):
            a, b, c = L[P[x]]; d, e, f = L[P[y]]; D = a*e - b*d
            if abs(D) > 1e-14: C.append((P[y], P[x], (b*f - c*e)/D, (c*d - a*f)/D))
    return C
def inside(U, Z, v):
    x, y, z = (U+v)/2, (U-v)/2, Z - 1; m = np.zeros(U.shape, np.int64)
    for i in range(n): m |= ((H[i][0]*x + H[i][1]*y + H[i][2]*z + H[i][3]) > 0).astype(np.int64) << i
    return np.isin(m, S)
def active(v):    # pairs whose crossing point is an edge in the slice, with number of solid quadrants
    out = {}
    for i, j, u, z in crossings(v):
        x, y = (u+v)/2, (u-v)/2; val = H[:, 0]*x + H[:, 1]*y + H[:, 2]*(z-1) + H[:, 3]; b = sum(1 << t for t in range(n) if t not in (i, j) and val[t] > 0); c = [int(b | (o & 1) << i | (o >> 1) << j) for o in range(4)]; q = sum(int(m in Sset) for m in c); out[i, j] = (q, u, z)
    return out
Sset = set(map(int, S)); vs = [c for c, _ in cuts]; vp = []; edges = [-1.5 * max(map(abs, vs))] + vs + [1.5 * max(map(abs, vs))]
for a, b in zip(edges, edges[1:]):
    if b - a > 1e-3 * max(map(abs, vs)): vp += [a + (b-a)*t for t in (.15, .5, .85)]
COL = [(220, 40, 40), (30, 90, 220), (20, 150, 60), (200, 120, 0), (140, 40, 180)]; R = int(sys.argv[4]) if len(sys.argv) > 4 else 300; G = 8; nc = int(sys.argv[5]) if len(sys.argv) > 5 else 6; nr = -(-len(vp) // nc); IMG = np.full((nr*(R+G), nc*(R+G), 3), 255, np.uint8)
for t, v in enumerate(vp):
    act = active(v); pts = [(u, z) for q, u, z in act.values() if q in (1, 3)] or [(u, z) for q, u, z in act.values()]; p = np.array(pts); lo, hi = p.min(0), p.max(0); pad = (hi - lo) * .3 + 1e-9; lo, hi = lo - pad, hi + pad
    U, Z = np.meshgrid(np.linspace(lo[0], hi[0], R), np.linspace(hi[1], lo[1], R)); I = np.full((R, R, 3), 255, np.uint8); I[inside(U, Z, v)] = (205, 205, 205); du = (hi - lo) / R
    for i, (a, b, c) in lines(v).items():
        r = int(name[i][1]) - 1; plus = H[i][2]*np.sign(H[i][0]+H[i][1]) > 0; d = np.abs(a*U + b*Z + c) / np.hypot(a*du[0], b*du[1]); m = d < 1.0
        if not plus: m &= ((np.add.outer(np.arange(R), np.arange(R)) // 5) % 2 == 0) | ((np.subtract.outer(np.arange(R), np.arange(R)) // 5) % 2 == 0)
        I[m] = COL[r]
    for (i, j), (q, u, z) in act.items():
        if q in (1, 3): m = ((U-u)/du[0])**2 + ((Z-z)/du[1])**2; I[m < 20] = (0, 0, 0) if q == 1 else (255, 0, 255)
    y, x = divmod(t, nc); IMG[y*(R+G):y*(R+G)+R, x*(R+G):x*(R+G)+R] = I
    nmz = lambda i: name[i][1] + ('+' if H[i][2]*np.sign(H[i][0]+H[i][1]) > 0 else '-'); print('row %d col %d v=%9.3g edges:' % (y+1, x+1, v), ' '.join(sorted(nmz(i) + nmz(j) for (i, j), a in act.items() if a[0] in (1, 3))))
raw = b''.join(b'\0' + r.tobytes() for r in IMG); ch = lambda k, d: struct.pack('>I', len(d)) + k + d + struct.pack('>I', zlib.crc32(k + d)); open(sys.argv[3], 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', IMG.shape[1], IMG.shape[0], 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 9)) + ch(b'IEND', b''))
