"""One integer example for each symmetry in SOUNDNESS.md, section 2: which determinants of four of the vectors h_0..h_8, h_9 = (0, 0, 0, 1) vanish?  Standard library, exact.
C3 is the cyclic change of the coordinates (rotation of order 3 about (1, 1, 1)), C2 is (x, y, z) -> (-x, -y, z)."""
import itertools
def det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(m): return sum((-1) ** j * m[0][j] * det3(*[[r[k] for k in range(4) if k != j] for r in m[1:]]) for j in range(4))
def zeros(H): E = H + [(0, 0, 0, 1)]; return [t for t in itertools.combinations(range(10), 4) if det4([E[i] for i in t]) == 0]
C3 = [(7, 1, 3, 5), (2, 9, -4, 11), (-5, 6, 13, 3)]
H = [h for a, b, c, d in C3 for h in ((a, b, c, d), (c, a, b, d), (b, c, a, d))]; z = zeros(H); print('C3: zeros', z); assert z == []
C2 = [(7, 1, 3, 5), (2, 9, -4, 11), (-5, 6, 13, 3), (8, -3, 5, -7)]
H = [h for a, b, c, d in C2 for h in ((a, b, c, d), (-a, -b, c, d))] + [(0, 0, 1, 2)]; z = zeros(H); print('C2: zeros', z); assert z == [(2 * k, 2 * k + 1, 8, 9) for k in range(4)]
print('OK')
