// Solids on given planes with the group D2 (planes in orbits of four): CaDiCaL, lazy disk cuts, blocking clauses.
// usage: nest FILE INDEX SECONDS [MAX] [SEED]     prints raw solution lines; comments start with #
#include "../../reviews/2026-12-22-joint-annealing/bsat.hpp"
#include <unistd.h>
int main(int c,char**v){initVCL();FILE*f=fopen(v[1],"r");static char buf[1<<20];for(int i=0;i<=atoi(v[2]);i++)if(!fgets(buf,sizeof buf,f))return 1;double T=atof(v[3]);int mx=c>4?atoi(v[4]):1;char*p=buf;int n,k;sscanf(p,"%d%n",&n,&k);p+=k;Inst I;for(int i=0;i<n;i++){V4 h;sscanf(p," %lf,%lf,%lf,%lf%n",&h[0],&h[1],&h[2],&h[3],&k);p+=k;I.H.push_back(h);}
 vector<int>a(n),b(n);for(int i=0;i<n;i++){a[i]=i^1;b[i]=i^2;}vector<pair<vector<int>,vector<int>>>tie={{a,vector<int>(n,0)},{b,vector<int>(n,0)}};if(!I.build([](U32){return -1;},[](int,int){return true;},1e-16,&tie)){printf("# degenerate %g\n",I.minval);return 1;}
 if(c>5)I.S->set("seed",atoi(v[5]));auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};alarm((unsigned)T+5);int cnt=0;fprintf(stderr,"# n=%d cells %d min value %.2g\n",n,(int)I.cells.size(),I.minval);
 while(cnt<mx){vector<U32>out;int r=0;while(el()<T&&!r)r=I.solve(1000000,out,20000);if(r!=10){fprintf(stderr,"# n=%d %s after %d solids, %.1f s, %ld cuts\n",n,r==20?"UNSAT: complete":"time",cnt,el(),I.cuts);break;}
  cnt++;printf("%d",n);for(auto&h:I.H)printf(" %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);printf(" cells");for(U32 q:out)printf(" %u",q);printf("\n");fflush(stdout);fprintf(stderr,"# n=%d solid %d at %.1f s, %d cells\n",n,cnt,el(),(int)out.size());unordered_set<U32>s(out.begin(),out.end());for(U32 q:I.cells)I.S->add(s.count(q)?-I.cellv[q]:I.cellv[q]);I.S->add(0);}}
