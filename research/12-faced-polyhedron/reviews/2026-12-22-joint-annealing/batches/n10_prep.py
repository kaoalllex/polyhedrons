"""Starting states for the repair test: 16-face states with D2 or S4 symmetry rewritten for one half-turn; the same for 12-face D2 states (control)."""
import glob, random, subprocess, sys
W='/private/tmp/claude-502/s/027115188783/scratchpad/wedge/'; D=sys.argv[1]
def lines(p): return [l for f in sorted(glob.glob(W+p)) for l in open(f)]
def conv(g, L):
    out=[]
    for l in L:
        open(W+'rep16/one.txt','w').write(l)
        r=subprocess.run([sys.executable, D+'/regroup.py', g, W+'rep16/one.txt'],capture_output=True,text=True)
        if r.returncode==0: out.append(r.stdout)
        else: bad[g]=bad.get(g,0)+1
    return out
bad={}; random.seed(5)
near=lines('run*/nm_a9_D2_g.g.g.g_*'); st=lines('run*/st_a9_D2_g.g.g.g_*'); s4=lines('run*/st_a9_S4_g.g.g.g_*')+lines('run*/nm_a9_S4_g.g.g.g_*')
print('16 faces: near-misses',len(near),'states',len(st),'S4',len(s4))
A=[]
for g in ('C2','C2x','C2y'): A+=conv(g,random.sample(near,60)+random.sample(st,60))
A+=conv('C2',s4); random.shuffle(A)
k=10
for i in range(k): open(W+f'rep16/start16_{i}.txt','w').writelines(A[i::k])
c=lines('g12/st_a9_D2_*'); C=[]
for g in ('C2','C2x','C2y'): C+=conv(g,random.sample(c,30))
random.shuffle(C); open(W+'rep16/start12.txt','w').writelines(C)
print('starts 16:',len(A),'per process',[len(A[i::k]) for i in range(k)],'starts 12:',len(C),'failed',bad)
