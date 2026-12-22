// Do the planes of stored states carry a face-neighbourly solid?  All bounded cells free, no symmetry (complete for these planes, UNSAT = solver answer).
// usage: sat9 FILE [JITTER [SHARD NSHARDS SECONDS OUT]]
#include <random>
#include <chrono>
#include "bsat.hpp"
int main(int argc,char**argv){initVCL();mt19937_64 rng(1);normal_distribution<double>G(0,1);double jt=argc>2?atof(argv[2]):0;int sh=argc>3?atoi(argv[3]):0,ns=argc>4?atoi(argv[4]):1;double T=argc>5?atof(argv[5]):1e9;long cn[3]={};auto t0=std::chrono::steady_clock::now();FILE*f=fopen(argv[1],"r");static char buf[1<<20];for(int id=0;fgets(buf,sizeof buf,f);id++){if(id%ns!=sh)continue;if(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>T)break;char*p=buf;int n,k;sscanf(p,"%d%n",&n,&k);p+=k;Inst I;for(int i=0;i<n;i++){V4 h;sscanf(p," %lf,%lf,%lf,%lf%n",&h[0],&h[1],&h[2],&h[3],&k);p+=k;for(auto&x:h)x+=jt*G(rng);I.H.push_back(h);}
 if(!I.build([](U32){return -1;},[](int,int){return true;},1e-15)){printf("%d degenerate\n",id);continue;}vector<U32>out;int r=I.solve(100000,out,-1);cn[r==10?0:r==20?1:2]++;if(r==10&&argc>6){FILE*o=fopen(argv[6],"a");fprintf(o,"%d",n);for(auto&h:I.H)fprintf(o," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(o," %d",(int)out.size());for(U32 q:out)fprintf(o," %u",q);fprintf(o,"\n");fclose(o);}printf("%d: %s\n",id,r==10?"SAT":r==20?"UNSAT":"limit");fflush(stdout);}
 printf("total: %ld SAT, %ld UNSAT, %ld limit\n",cn[0],cn[1],cn[2]);}
