"""solids with the quarter turn -> bundle coordinates, once: prep.py SOLIDS OUT.pkl"""
import sys, pickle
from multiprocessing import Pool
import importlib.util
src = open('sheets.py').read(); src = src[:src.index('k = 0; SLOTS')]; INP, OUT = sys.argv[1:3]; sys.argv = ['x', INP, '/dev/null', '1', '1']
exec(src)
if __name__ == '__main__':
    R = [prepare(i) for i in range(len(L))]; pickle.dump(R, open(OUT, 'wb')); print(INP, 'usable', sum(r is not None for r in R), 'of', len(R))
