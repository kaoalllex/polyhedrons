"""usage (from this folder): axes.py DIR   -> DIR/NAME_{x,y,z}.fin : the solid with one half-turn axis turned to z, half-turn symmetry only"""
import sys, json, glob, subprocess, numpy as np
cyc = {'z': [0, 1, 2], 'x': [1, 2, 0], 'y': [2, 0, 1]}
for f in sorted(glob.glob(sys.argv[1] + '/[0-9][0-9][0-9].json')):
    d = json.load(open(f)); H = np.array(d['planes'], float)
    for a in 'xyz':
        g = f.replace('.json', '_%s.tmp.json' % a); json.dump({'planes': np.c_[H[:, cyc[a]], H[:, 3]].tolist(), 'links': d['links']}, open(g, 'w')); subprocess.run([sys.executable, 'shape_io.py', 'to', g, f.replace('.json', '_%s.fin' % a), 'C2'], check=True)
