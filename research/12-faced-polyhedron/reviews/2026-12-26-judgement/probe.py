"""Does the node limit of E-261226-03 hide better neighbours?  A copy of descend.cpp stops after 38 s and looks at the neighbours of the state it has reached: first with the limit of that run (300 nodes),
then, if the search was cut, with 30,000 nodes.  usage: python3 probe.py FOLDER START [START]      START: number of a file target-N.starts of that run; one process for each, about a minute"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261226-03')      # patched headers and starts, made by descend.py
PROBE = '''{ long n = 0, cut = 0, better = 0, hidden = 0, still = 0; vector<char> keep = cur; double t1 = now(); while (now() - t1 < 14 && s > 0) { auto Q = P; step(Q); OM F; if (!make(Q, N, F) || typekey(F, N, 0) == typekey(E, N, 0)) continue; n++; X.hint = keep; int e = score(F, lim, s); if (e >= 0) { better += e < s; continue; } cut++; X.hint = keep; e = score(F, 30000, s); still += e < 0; hidden += e >= 0 && e < s; }
      printf("%d missing orbits: %ld neighbours, %ld cut at the limit; better ones seen %ld, hidden by the limit %ld; still undecided after 30000 nodes %ld\\n", s, n, cut, better, hidden, still); fflush(stdout); sec = 0; }
    low[best]++; if (s == 0) {'''


def patched(text):
    for old, new in (('low[best]++; if (s == 0) {', PROBE), ('while (idle < IDLE && now() < sec && s > 0)', 'while (idle < IDLE && now() < 38 && s > 0)')):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


folder = os.path.abspath(sys.argv[1])
source = os.path.join(folder, 'probe.cpp')
with open(source, 'w') as f:
    f.write(patched(open(os.path.join(ROOT, 'experiments', 'E-261226-03-descent-from-glued-solids', 'descend.cpp')).read()))
subprocess.run(['bash', os.path.join(HERE, '..', '2026-12-24-balanced-planes', 'cc.sh'), os.path.join(folder, 'probe15'), source, '15', '-I', WORK, '-I', os.path.join(HERE, '..', '2026-12-24-balanced-planes')], check=True)
runs = [subprocess.Popen([os.path.join(folder, 'probe15'), k, '60', '300', '60', '0.3', '20000', os.devnull], env=dict(os.environ, PLANES=os.path.join(WORK, 'target-%s.starts' % k), LAM='0.1', HOT='2')) for k in sys.argv[2:4]]
sys.exit(max(r.wait() for r in runs))
