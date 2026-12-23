import sys
from pathlib import Path
src=Path(sys.argv[1])/'evaluate.py'
for group in ('C2','C3'):
    sys.argv=[str(src),group,group,'0','7']
    env={}
    exec(compile(src.read_text().split('\ntotal = ')[0],str(src),'exec'),env)
    def experiment(P,X):
        H,_=env['named'](P,X)
        A=env['Arrangement'](H)
        assert sum(d==0 for d in A.chi.values())==(4 if group=='C2' else 0)
        return A
    def results(label,A,S):
        valid=env['valid'](A,S)
        bad=env['violated'](env['assignment'](A,S))
        count=sum(env['kinds'][i]!=b'p' for i in bad)
        print(group,label,'valid',valid,'non-p violations',int(count))
        assert not count
        return valid
    if group=='C2':
        P=[(7,1,3,0),(2,9,-4,8),(-5,6,13,-130),(8,-3,-5,65)]
        X=[(0,0,1,-11)]
        A=experiment(P,X)
        # Two pairs bound each tetrahedron axially. Truncate the second at z=11.
        S=set()
        for q in A.cells:
            # named() can turn the configuration over and negate equations.
            flip=A.H[8][2]*A.H[8][3]>0
            positive=[]
            for j,h in enumerate(A.H):
                a,b,c,d=h
                if flip:
                    h=a,-b,-c,d
                for i,k in enumerate(P+X):
                    for sign in (-1,1):
                        if tuple(sign*x for x in h) in (k,env['R'](k)):
                            if bool(q>>j&1)==(sign>0):
                                positive.append(i)
            if positive.count(0)+positive.count(1)==4 or sum(i>=2 for i in positive)==5:
                S.add(q)
        assert results('disjoint',A,S)
    else:
        A=experiment([(7,1,3,5),(2,9,-4,11),(-5,6,13,3)],[])
    assert not results('empty',A,set())
