// all face-neighbourly solids on the planes of a stored near-miss, all bounded cells free (complete for these planes, UNSAT = solver answer)
#include "bsat.hpp"
int main(int argc,char**argv){initVCL();mt19937_64 rng(1);normal_distribution<double>G(0,1);double jt=argc>2?atof(argv[2]):0;FILE*f=fopen(argv[1],"r");static char buf[1<<20];for(int id=0;fgets(buf,sizeof buf,f);id++){char*p=buf;int n,k;sscanf(p,"%d%n",&n,&k);p+=k;Inst I;for(int i=0;i<n;i++){V4 h;sscanf(p," %lf,%lf,%lf,%lf%n",&h[0],&h[1],&h[2],&h[3],&k);p+=k;for(auto&x:h)x+=jt*G(rng);I.H.push_back(h);}
 if(!I.build([](U32){return -1;},[](int,int){return true;},1e-15)){printf("%d degenerate\n",id);continue;}vector<U32>out;int r=I.solve(100000,out,-1);printf("%d: %s\n",id,r==10?"SAT":r==20?"UNSAT":"limit");fflush(stdout);}}
