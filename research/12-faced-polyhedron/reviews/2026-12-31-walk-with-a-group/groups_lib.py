import numpy as np
def groups(H, k=4):
    H = np.array([[float(x) for x in h.split(',')] for h in H]); n = len(H); H /= np.linalg.norm(H, axis=1)[:, None]
    S = np.linalg.inv(np.linalg.cholesky(H.T @ H / n)).T; X = H @ S; X /= np.linalg.norm(X, axis=1)[:, None]
    D = np.sqrt(np.maximum(0, 2 - 2*abs(X @ X.T))); g = list(range(n))
    for d, i, j in sorted((D[i, j], i, j) for i in range(n) for j in range(i)):
        if len(set(g)) <= k: break
        a, b = g[i], g[j]
        if a != b: g = [a if x == b else x for x in g]
    return [{i for i in range(n) if g[i] == c} for c in sorted(set(g), key=g.index)]
