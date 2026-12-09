"""Convert the pinned fransys-code P1/P2 files into witnesses/external_s1_g11/ (our plane sign and neighbour links).
Usage: import_p1p2.py [--check]   (--check recomputes and compares with the committed copies)."""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'literature/fransys-face-neighborly-polyhedra'
DST = ROOT / 'witnesses/external_s1_g11'
PIN = {'P1': 'c84bb82f1d539be7ebefba02d378384ec01d11f61adcb530d4e74f909e220636',
       'P2': '7d1900d70a38bdfe4ddd920dd5d8c625f19b5d09ab219d6756e400f9a40e863b'}
COMMIT = '6f45447a02a507fc4e6eed9f16e15f21877fcb28'


def convert(name):
    raw = (SRC / (name + '.json')).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PIN[name], name
    d = json.loads(raw)
    planes = [[int(a), int(b), int(c), -int(e)] for a, b, c, e in d['planes']]
    tri = [set(t) for t in d['tri']]
    plane_of = []
    for cyc in d['faces']:
        common = set.intersection(*(tri[v] for v in cyc))
        assert len(common) == 1
        plane_of.append(common.pop())
    links = {}
    for f, cyc in enumerate(d['faces']):
        out = []
        for v, w in zip(cyc, cyc[1:] + cyc[:1]):
            other = (tri[v] & tri[w]) - {plane_of[f]}
            assert len(other) == 1
            out.append(other.pop())
        links[plane_of[f]] = out
    assert sorted(links) == list(range(12))
    return {'planes': planes, 'links': {str(k): v for k, v in sorted(links.items())},
            'genus': d['genus'], 'source': {'repository': 'fransys-code/face-neighborly-polyhedra', 'commit': COMMIT,
            'file': 'results/%s.json' % name, 'sha256': PIN[name], 'licence': 'CC BY 4.0'}}


if __name__ == '__main__':
    for n in PIN:
        text = json.dumps(convert(n), indent=1) + '\n'
        p = DST / (n + '.json')
        if '--check' in sys.argv:
            assert p.read_text() == text, n + ' differs'
        else:
            p.write_text(text)
    print('import reproduces' if '--check' in sys.argv else 'written')
