# fix.py SOLFILE NUMBER MAP OUT : signs of a known solution for the sheets renamed by MAP (comma list: new number of the old sheet 0,1,...; the last entry is the new number of infinity)
import sys, itertools
L=[l.split() for l in open(sys.argv[1])]; mp=list(map(int,sys.argv[3].split(',')))
nm=[tuple(map(int,x.split(','))) for x in L[0][1:L[0].index('limits')]]
s=[l for l in L[1:] if l[l.index('solution')+1]==sys.argv[2]][0]; t=s[s.index('type')+1]
def par(p):
    return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
with open(sys.argv[4],'w') as f:
    for q,c in zip(nm,t):
        z=[mp[x] for x in q]; sg=1 if c=='+' else -1
        if par(z): sg=-sg
        f.write(' '.join(map(str,sorted(z)))+f' {sg}\n')
