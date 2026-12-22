#!/bin/bash
# builds the tools of this folder into DIR (default: ./bin, not committed).  usage: build.sh [DIR]
# anf = the joint annealing engine of the review with fixed planes: FIXP=r gives every plane set of the file SOL r cell annealings from random cells
# (HOT=1: from the cells of the file); KEEP=e KEEPTO=file saves the best state of every annealing with energy at most e.  cells = annealer for up to 64 planes
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); O=${1:-$H/bin}; mkdir -p "$O"; C=${CADICAL:-$HOME/.cache/sat-build/cadical}
python3 - "$H/../../reviews/2026-12-22-joint-annealing/" "$O/anf.cpp" <<'PY'
import sys
R, out = sys.argv[1:]; s = open(R + 'an19.cpp').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
sub('#include "eng4.hpp"', '#include "%seng4.hpp"' % R)
sub('template<class B>int run(', 'static size_t fixi=0;\ntemplate<class B>int run(')
sub('const bool hotstart=re||gi>=0;', 'const int FIXP=getenv("FIXP")?atoi(getenv("FIXP")):0;if(FIXP&&!getenv("HOT")){for(auto&x:S->f)x=rng.u()<.35;E.full(*S);be=S->e-E.mu*S->cor;}const bool hotstart=!FIXP&&(re||gi>=0);')
sub('  /* pool bookkeeping', '  if(const char*K=getenv("KEEP"))if(best.e<=atof(K)){vector<V4>Hb;E.I.expand(best.gen,Hb);FILE*fk=fopen(getenv("KEEPTO"),"a");fprintf(fk,"%d %.2f %d",(int)fixi,best.e,E.N);for(auto&h:Hb)fprintf(fk," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(fk," cells");unordered_set<U32>z;for(U32 m:best.c)for(int a=0;a<E.g;a++)z.insert(E.I.image(a,m));for(U32 q:z)fprintf(fk," %u",q);fprintf(fk,"\\n");fclose(fk);}\n  if(FIXP){bm[(int)lround(be*10)]++;static double eb=1e9;static int eh=0,er=0;eb=min(eb,be);eh+=be<1e-6;if(++er==FIXP||(eh&&getenv("FIRST"))){fprintf(stderr,"T %d %.1f %d %d\\n",(int)fixi,eb,eh,er);eb=1e9;eh=er=0;fixi++;if(fixi>=pool.size())break;}continue;}\n  /* pool bookkeeping')
sub('pi=rng.below(pool.size());int q=rng.below(pool.size());if(pool[q].e<pool[pi].e)pi=q;', 'pi=rng.below(pool.size());int q=rng.below(pool.size());if(pool[q].e<pool[pi].e)pi=q;if(getenv("FIXP"))pi=fixi;')
sub('if(re)pool.erase(pool.begin()+pi);continue;}', 'if(getenv("FIXP")){fprintf(stderr,"T %d deg\\n",(int)fixi);if(++fixi>=pool.size())break;continue;}if(re)pool.erase(pool.begin()+pi);continue;}')
open(out, 'w').write(s)
PY
clang++ -O3 -march=native -ffast-math -std=c++17 -Xclang -fexperimental-max-bitint-width=256 -DWIDE=256 -w -o "$O/anf" "$O/anf.cpp"
clang++ -O3 -march=native -std=c++17 -w -o "$O/cells" "$H/cells.cpp"
if [ -f "$C/build/libcadical.a" ]; then for t in corner nest; do clang++ -O3 -march=native -std=c++17 -w -I"$C/src" -o "$O/$t" "$H/$t.cpp" "$C/build/libcadical.a"; done; fi
ls "$O"
