"""Words of m + 3 planes that extend the words of known solids with m faces (half-turn, core coordinates) by one pair of sheets and x, with starting planes for extend.cpp.

    python3 wordlists.py SOLIDS [with11|without11]  > STARTS      m = 8 or 12
    python3 wordlists.py dict  > pairdict.txt                     the allowed orders of two pairs of sheets, for pairx.cpp

Every two pairs of sheets must show one of the 12 pair words seen in the solids with 8, 11, 12 and 16 faces: seven of words.py and the five of NEW, found on 2026-12-24 in solids with 12 faces.
with11: only words that contain the word of the solids with 11 faces."""
import collections, itertools, math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-12-24-balanced-planes'))
import words as W
from words import W11, base, canon, full, grow, inv, names, sub
from common import read

NEW = ["0 1 1' 0' | 0 1' 0' 1 | 0' 1' 1 0", "0 1 1' 0' | 1 0' 0 1' | 0' 1' 1 0", "0 1 1' 0' | 0' 0 1 1' | 0' 1' 1 0", "0 1 1' 0' | 0 0' 1 1' | 1' 0' 0 1", "0 1 1' 0' | 1 0 0' 1' | 0' 1' 1 0"]
W.TWO |= set(NEW)


def word(P):
    """orders on ac, ad, bd; sheet j is the plane (+ + - -), j' its image under the half-turn"""
    out = []
    for e0, e1 in ((3, 1), (2, 1), (2, 0)):
        out.append([x for _, x in sorted((math.log(abs(P[q][e0])) - math.log(abs(P[q][e1])), '%d%s' % ((q - 4) // 2, "'" if P[q][0] < 0 else '')) for q in range(4, len(P) - len(P) % 2))])
    return tuple(out)


def named(w):
    """the word in canonical names, and old name -> (new name, sheet and image exchanged)"""
    nm, out = {}, []
    for part in w:
        t = []
        for x in part:
            if base(x) not in nm: nm[base(x)] = (len(nm), x.endswith("'"))
            k, f = nm[base(x)]; t.append('%d%s' % (k, "'" if x.endswith("'") != f else ''))
        out.append(' '.join(t))
    return ' | '.join(out), nm


def dictionary():
    S, ok = ["0", "0'", "1", "1'"], set()
    halves = [full(list(h)) for h in itertools.product(S, S) if base(h[0]) != base(h[1])]
    for a in halves:
        for b in halves:
            for d in itertools.permutations(S):
                if canon((a, list(d), b)) in W.TWO: ok.add(' '.join(''.join(str(S.index(x)) for x in v) for v in (a, d, b)))
    print(*sorted(ok), sep='\n')


def main(f, which=None, most=60):
    pool, first, seen = collections.defaultdict(list), {}, set(); random.seed(1)
    for n, P, _ in read(f):
        if tuple(P) in seen: continue
        seen.add(tuple(P)); K = (n - 4) // 2
        for swap in (0, 1):                                     # exchange a <-> b, c <-> d
            Q = list(P[:4]) + [(p[1], p[0], p[3], p[2]) if swap else p for p in P[4:]]
            w = word(Q); s, m = named(w); first.setdefault(s, w)
            pool[s].append(([[math.log(abs(x)) for x in Q[4 + 2 * j]] for j in range(K)], m))
    new = {}
    for w in first.values():
        for v in grow([w], str(K)): new.setdefault(canon(v, False), v)
    w11 = canon(W11, False); has = lambda v: any(canon(sub(v, r), False) == w11 for r in itertools.combinations(names(v), 3))
    L = [v for v in new.values() if which is None or has(v) == (which == 'with11')]
    print('%d plane sets, %d words with both choices of the sides, %d longer words, %d written' % (len(seen), len(first), len(new), len(L)), file=sys.stderr)
    for no, w in enumerate(L):
        s, m = named(sub(w, {str(i) for i in range(K)})); print('W %d ; %s ; %s x ; %s' % (no, *(' '.join(x) for x in w)))
        for logs, mp in random.sample(pool[s], min(most, len(pool[s]))):
            back = {k: (int(o), g) for o, (k, g) in mp.items()}; r = []
            for i in range(K):
                k, g = m[str(i)]; o, h = back[k]; r += [logs[o][c ^ 2] if g != h else logs[o][c] for c in range(4)]
            print('B ' + ' '.join('%.12g' % x for x in r))


if __name__ == '__main__': dictionary() if sys.argv[1] == 'dict' else main(*sys.argv[1:3])
