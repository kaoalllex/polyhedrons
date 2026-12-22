"""Test of Lemma 5 on hits and near-misses: genus against the number of axis crossings.  usage: gpar.py C2|D2 LIMIT FILE..."""
import sys, collections
from classify import solid_of
def half_turns(H):
    """for the four planes of an orbit: which half-turn (x, y, z) maps plane 0 to plane k"""
    out = {}
    for ax, s in (('x', (1, -1, -1)), ('y', (-1, 1, -1)), ('z', (-1, -1, 1))):
        q = tuple(a*b for a, b in zip(H[0][:3], s))
        for k in range(1, 4):
            if max(abs(a - b) for a, b in zip(q, H[k][:3])) < 1e6: out[ax] = k
    return out
def main():
    grp, lim = sys.argv[1], int(sys.argv[2]); c = collections.Counter()
    for f in sys.argv[3:]:
        for t, l in enumerate(open(f)):
            if t >= lim: break
            r = solid_of(l)
            if r is None: continue
            H, L = r; n = len(L); E = sum(len(L[x]) for x in range(n))//2; g = (E//3 - n + 2)//2
            if grp == 'C2': q = sum(L[2*j].count(2*j+1) % 2 for j in range(n//2)) + n % 2; ok = (g - (q//2 - 1)) % 2 == 0 and q % 2 == 0
            else:
                Q = [0, 0, 0]
                for j in range(n//4):
                    h = half_turns(H[4*j:4*j+4])
                    for a, x in enumerate('xyz'): Q[a] += L[4*j].count(4*j + h[x]) % 2
                q = tuple(Q); ok = (g - (sum(Q) + 1)) % 4 == 0 and len({x % 2 for x in Q}) == 1
            c[(n, 'genus', g, 'crossings', q, 'ok' if ok else 'VIOLATED')] += 1
    for k, x in sorted(c.items(), key=str): print(x, *k)
main()
