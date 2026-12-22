"""Exact signs of an integer arrangement for the annealer `cells`, and fans of the rule for any k.
usage: cells.py signs PLANES.json OUT          PLANES.json: a witness file or a list of integer planes with the D2 order (4j..4j+3 images)
       cells.py fan K SEED DELTA OUT.json      integer planes of the class "-++...+" with all triples "-" """
import sys, json, itertools
import numpy as np
from nested import V, D2  # same folder
def det(A): return A[0][0] if len(A) == 1 else sum((-1)**j * A[0][j] * det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)) if A[0][j])
def sgn(H, Q, m):
    F = np.array(H, float); F = F/np.abs(F).max(axis=1)[:, None]; d = np.linalg.det(F[Q][:, :, :m]); s = np.sign(d).astype(int)
    for i in np.where(abs(d) < 1e-11)[0]: x = det([[int(t) for t in H[q][:m]] for q in Q[i]]); s[i] = (x > 0)-(x < 0)
    assert (s != 0).all(), 'degenerate'
    return s
def signs(H):
    n = len(H); Q4 = np.array(list(itertools.combinations(range(n), 4))); Q3 = np.array(list(itertools.combinations(range(n), 3))); s4 = sgn(H, Q4, 4); s3 = sgn(H, Q3, 3)
    ix = np.zeros((n, n, n), int); ix[Q3[:, 0], Q3[:, 1], Q3[:, 2]] = np.arange(len(Q3)); m = np.zeros(len(Q3), np.uint64)
    for p in range(4):
        o = [q for q in range(4) if q != p]; t = ix[Q4[:, o[0]], Q4[:, o[1]], Q4[:, o[2]]]; pos = s4*(-1)**(3-p)*s3[t] > 0; np.bitwise_or.at(m, t[pos], np.uint64(1) << Q4[pos, p].astype(np.uint64))
    r = np.zeros((n, n), np.uint64)
    for p in range(3):
        o = [q for q in range(3) if q != p]; pos = s3*(-1)**(2-p) > 0; np.bitwise_or.at(r, (Q3[pos, o[0]], Q3[pos, o[1]]), np.uint64(1) << Q3[pos, p].astype(np.uint64))
    full = (1 << n)-1; out = [str(n)] + ['T %d %d %d %d' % (*q, int(x)) for q, x in zip(Q3, m)]
    for i, j in itertools.combinations(range(n), 2): a = int(r[i, j]); out.append('R %d %d %d %d' % (i, j, a, full & ~a & ~(1 << i) & ~(1 << j)))
    return '\n'.join(out)+'\n'
def cls(A, B):
    q = len(A); c = (A+B)/(A-B); return ''.join('+' if c[i] > 0 else '-' for i in np.argsort(-abs(c))), {(B[j]-B[i])*(A[l]-A[i])-(A[j]-A[i])*(B[l]-B[i]) < 0 for i, j, l in itertools.combinations(range(q), 3)}
def fan(k, rng):
    """lines on a convex arc in the plane of (B, A): all triples turn one way"""
    q = k-1
    while True:
        b1 = rng.uniform(8, 16); lo = rng.uniform(1.15, 1.5); B = np.exp(np.linspace(np.log(b1), np.log(lo), q)+np.concatenate([[0], rng.normal(0, .06, q-1)])); s = rng.uniform(.3, .5); e = rng.uniform(.0, .06); a0 = B[0]*np.exp(-rng.uniform(.004, .03)); c = (1.0+rng.uniform(-.1, .15)-s)/(2*B[0]); A = a0+s*(B-B[0])+c*(B**2-B[0]**2); r = np.log(A/B)
        if np.all(np.diff(B) < 0) and np.all(np.diff(A) < 0) and np.all(np.diff(r) > 0) and np.all(np.diff((A+1)/(B+1)) > 0) and A.min() > 1.05 and cls(A, B) == ('-'+'+'*(q-1), {True}) and abs(r[1]) > 1.5*abs(r[0]): return A, B
def ints(A, B, d, D=2**42, eps=.2):
    u = [eps*d**i*x/np.linalg.norm(x) for i, x in enumerate(np.linalg.solve(V, [a, -1, b]) for a, b in zip(A, B))]+[np.zeros(3)]; H = []
    for x in u: g = [int(round((1+t)*D)) for t in x]; H += [[int(s[0])*g[0], int(s[1])*g[1], int(s[2])*g[2], D] for s in D2]
    return H
if __name__ == '__main__':
    if sys.argv[1] == 'signs': P = json.load(open(sys.argv[2])); open(sys.argv[3], 'w').write(signs(P['planes'] if isinstance(P, dict) else P))
    else:
        k = int(sys.argv[2]); A, B = fan(k, np.random.default_rng(int(sys.argv[3]))); json.dump(ints(A, B, float(sys.argv[4])), open(sys.argv[5], 'w')); print(k, cls(A, B)[0], ' '.join('%.4f,%.4f' % (2/(a+1), 2/(b+1)) for a, b in zip(A, B)))
