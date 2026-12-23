"""The word of a solid: the order in which the other planes cross the four middle edges ac, ad, bc, bd of the core tetrahedron (letters U, D, x).
Two words count as equal if a renaming of the sheets, the half-turn (a<->c, b<->d, U<->D) or the swap (a<->b, c<->d) maps one to the other.
usage: words.py FILE...      lines as in fb.cpp; prints how many different words every file has"""
import sys, collections


def words(line):
    a, h, _ = line.split('|')[:3]; w = a.split(); n = int(w[0]); H = [[float(x) for x in p.split(',')] for p in w[1:n + 1]]; h = [float(x) for x in h.split(',')]
    out = []
    for u, v in ((1, 3), (1, 2), (0, 3), (0, 2)):            # on the edge ac only b and d are not 0, and so on
        out.append([q for _, q in sorted((-(H[q][v] * h[u]) / (H[q][u] * h[v]), q) for q in range(4, n) if H[q][u] * H[q][v] < 0)])
    return out, {q: 'U' if H[q][0] > 0 and H[q][1] > 0 else 'D' if H[q][0] < 0 and H[q][1] < 0 else 'x' for q in range(4, n)}, n


def canon(line, without=()):
    o, t, n = words(line); ac, ad, bc, bd = [[q for q in e if q not in without] for e in o]; best = None
    for turn in (0, 1):
        for swap in (0, 1):
            E = [ac, ad, bc, bd]; ty = dict(t)
            if turn: E = [ac[::-1], bc[::-1], ad[::-1], bd[::-1]]; ty = {q: {'U': 'D', 'D': 'U', 'x': 'x'}[v] for q, v in ty.items()}
            if swap: E = E[::-1]
            name = {}; k = collections.Counter(); s = []
            for e in E:
                for q in e:
                    if q not in name: k[ty[q]] += 1; name[q] = ty[q] + (str(k[ty[q]]) if ty[q] != 'x' else '')
                s.append(' '.join(name[q] for q in e))
            s = ' | '.join(s); best = s if best is None or s < best else best
    return best


if __name__ == '__main__':
    for f in sys.argv[1:]:
        C = collections.Counter(canon(l) for l in open(f) if l.strip()); print(f, sum(C.values()), 'solids', len(C), 'words')
        for k, v in C.most_common(5): print('  ', v, k)
