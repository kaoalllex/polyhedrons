"""Best energies of all recorded annealing runs, one line per symmetry class: 0 is a solid, 1.0 one missing pair or bad vertex (per symmetry orbit), 1.6 one extra piece or hole.
usage: energies.py      reads the logs of the review of 2026-12-22 and the records of E-261222-02 and of this experiment"""
import collections
import glob
import json
import os
import re

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
table = collections.defaultdict(collections.Counter)
for f in glob.glob(R + '/reviews/2026-12-22-joint-annealing/logs/*.log'):
    for line in open(f):
        m = re.match(r'(\S+) (\S+) N=(\d+) s\d+ .*?runs (\d+) steps ([\d.e+]+)M.*?hits (\d+).*?best:(.*?)\|', line)
        if m:
            t = table[int(m[3]), m[1], 'random starts']
            t['runs'] += int(m[4])
            t['steps'] += float(m[5]) * 1e6
            t['hits'] += int(m[6])
            t.update({float(e): int(c) for e, c in re.findall(r'([\d.]+):(\d+)', m[7])})
for exp in ('E-261222-02-fifteen-faces-by-merging', 'E-261223-03-thirteen-faces-threefold'):
    lanes = {(u['faces'], v['name']): u['group'] for f in glob.glob(R + '/experiments/%s/night*.json' % exp) for u in json.load(open(f))['lanes'] for v in u['variants']}
    for f in glob.glob(R + '/experiments/%s/results/[0-9]*/results.jsonl' % exp):
        for r in map(json.loads, open(f)):
            t = table[r['faces'], lanes[r['faces'], r['setting']], exp[:11] + ' ' + r['setting']]
            t.update({k: r[k] for k in ('runs', 'steps', 'hits')})
            t.update({float(e): c for e, c in r['best'].items()})
print('%5s %-5s %-22s %8s %9s %6s %8s %8s %8s' % ('faces', 'group', 'runs from', 'runs', 'steps', 'solids', 'at 1.0', 'at 1.6', 'at 2.0'))
for k in sorted(table):
    t = table[k]
    print('%5d %-5s %-22s %8d %9.1e %6d %8d %8d %8d' % (*k, t['runs'], t['steps'], t['hits'], t[1.0], t[1.6], t[2.0]))
