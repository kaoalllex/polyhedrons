"""Words on the core edges, half-turn only: the orders of the sheets on ac, ad, bd (bc follows).  A sheet is j or j' (its image), x is the fixed plane.
Two pairs of sheets show only seven different words in all known solids with 11, 12 and 16 faces.  This program lists all longer words that contain nothing else.

    python3 words.py seven              # the seven words
    python3 words.py 11 OUT             # 5 pairs and x, containing the word of the solids with 11 faces (50 words with 4 pairs, 2008 with 5)
    python3 words.py all 13 OUT         # every word with x: 122 with 3 pairs (11 planes), 1763 with 4 (13 planes), 33168 with 5 (15 planes, two minutes)

OUT: lines "number ; ac ; ad ; bd" for wordb and wordm."""
import itertools, sys


def inv(x): return x[:-1] if x.endswith("'") else x + "'"
def base(x): return x.rstrip("'")
def full(half): return half + [inv(x) for x in half[::-1]]
def names(w): return sorted({base(x) for x in w[0]})
def sub(w, keep): return tuple([x for x in v if base(x) in keep] for v in w)


def canon(w, swap=True):
    """the same word under new names of the pairs; swap: also under the exchange of the sides ac and bd (not allowed when x is there)"""
    best = None
    for s in (0, 1) if swap else (0,):
        v = w if not s else (w[2], [inv(x) for x in w[1][::-1]], w[0])
        nm, out = {}, []
        for part in v:
            t = []
            for x in part:
                if base(x) not in nm: nm[base(x)] = (str(len(nm)), x.endswith("'"))
                k, f = nm[base(x)]
                t.append(k + ("'" if x.endswith("'") != f else ''))
            out.append(' '.join(t))
        best = min(best, ' | '.join(out)) if best else ' | '.join(out)
    return best


# known solids: 11 faces; 12 faces (the kind of P1); 16 faces of the even rule (names o.k, k = 0..3: the sheet, its images under the first, the second and both half-turns)
W11 = ("0 1' 2 2' 1 0'".split(), "0 0' 2' 1 2 1'".split(), "2' 0' 1 1' 0 2".split())
W12 = [(full(a.split()), "P1 P1' Q1' Q1 P2 P2' Q2' Q2".split(), full(b.split())) for a, b in
       (("P1 P2 Q2 Q1", "Q1' Q2' P1' P2'"), ("P1 P2 Q2 Q1", "Q2' Q1' P1' P2'"), ("P2 P1 Q2 Q1", "Q1' Q2' P1' P2'"), ("P1 P2 Q2 Q1", "Q1' P1' Q2' P2'"))]
R16 = ("0.0 1.0 2.0 0.3 1.3 2.3 2.2 1.2 0.2 2.1 1.1 0.1", "0.0 1.0 2.0 0.1 1.1 2.1 2.2 1.2 0.2 2.3 1.3 0.3")


def two_turns(ac, ad, turn):
    """a word with two half-turns as a word for one of them (turn 1: a-c, b-d; turn 3: a-d, b-c)"""
    ac, ad = ([4 * int(x[0]) + int(x[2]) for x in v.split()] for v in (ac, ad))
    parts = (ac, ad, [x ^ 2 for x in ac]) if turn == 1 else (ad, ac, [x ^ 2 for x in ad])
    nm = {}
    for x in range(len(ac)):
        if x not in nm: nm[x] = 'n%d' % x; nm[x ^ turn] = "n%d'" % x
    return tuple([nm[x] for x in v] for v in parts)


KNOWN = [W11] + W12 + [two_turns(*R16, t) for t in (1, 3)]
TWO = {canon(sub(w, r)) for w in KNOWN for r in itertools.combinations(names(w), 2)}


def add(w, p):
    """all ways to add the pair p so that every two pairs show one of the seven words"""
    ac, ad, bd = w
    k, old, out = len(ac) // 2, names(w), []
    def halves(h): return [full(h[:i] + [q] + h[i:]) for i in range(k + 1) for q in (p, inv(p))]
    def places():
        for i in range(len(ad) + 1):
            v = ad[:i] + [p] + ad[i:]
            for j in range(len(v) + 1): yield v[:j] + [inv(p)] + v[j:]
    middle = list(places())
    for a in halves(ac[:k]):
        if a.index(p) > a.index(inv(p)): continue      # p is the one that comes first on ac
        for b in halves(bd[:k]):
            out += [(a, d, b) for d in middle if all(canon(sub((a, d, b), (o, p))) in TWO for o in old)]
    return out


def grow(words, p):
    out = {}
    for w in words:
        for v in add(w, p): out.setdefault(canon(v, False), v)
    return list(out.values())


def main(a):
    if a[0] == 'seven': print(*sorted(TWO), sep='\n'); return
    if a[0] == '11': words = grow(grow([W11], '3'), '4'); out = a[1]
    else:
        first = {}
        for s in TWO:
            w = tuple(p.split() for p in s.split(' | '))
            for v in (w, (w[2], [inv(x) for x in w[1][::-1]], w[0])): first.setdefault(canon(v, False), v)
        words = list(first.values()); out = a[2]
        for j in range(2, (int(a[1]) - 5) // 2): words = grow(words, str(j))
    print(len(words), 'words')
    open(out, 'w').write(''.join('%d ; %s ; %s x ; %s\n' % (i, ' '.join(w[0]), ' '.join(w[1]), ' '.join(w[2])) for i, w in enumerate(words)))


if __name__ == '__main__': main(sys.argv[1:])
