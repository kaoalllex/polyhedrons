// Does the plane arrangement of a D2 near-miss carry an all-pairs solid of lower symmetry?
// usage: satnm SOLFILE INDEX TIE     TIE 0: no symmetry, 1: half-turn about x, 2: about y, 3: about z, 4: D2
#include "bsat.hpp"
int main(int argc,char**argv){initVCL();FILE*f=fopen(argv[1],"r");int idx=atoi(argv[2]),T=atoi(argv[3]);static char buf[1<<20];for(int i=0;i<=idx;i++)if(!fgets(buf,sizeof buf,f))return 1;char*p=buf;int n,k;sscanf(p,"%d%n",&n,&k);p+=k;Inst I;for(int i=0;i<n;i++){V4 h;sscanf(p," %lf,%lf,%lf,%lf%n",&h[0],&h[1],&h[2],&h[3],&k);p+=k;I.H.push_back(h);}
 vector<pair<vector<int>,vector<int>>>tie;for(int q=1;q<4;q++)if(T==q||(T==4&&q<3)){vector<int>P(n),F(n,0);for(int j=0;j<n/4;j++)for(int i=0;i<4;i++)P[4*j+i]=4*j+(i^q);tie.push_back({P,F});}
 auto t0=chrono::steady_clock::now();if(!I.build([](U32){return -1;},[](int,int){return true;},1e-13,tie.empty()?nullptr:&tie)){printf("degenerate or tie mismatch\n");return 1;}vector<U32>o;int r=I.solve(1000000,o);double t=chrono::duration<double>(chrono::steady_clock::now()-t0).count();printf("%s #%d tie %d: %s in %.0f s, rounds %d\n",argv[1],idx,T,r==10?"SAT":r==20?"UNSAT":"limit",t,I.iters);
 if(r==10){FILE*g=fopen("satnm_hit.txt","a");fprintf(g,"%d",n);for(auto&h:I.H)fprintf(g," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(g," %d",(int)o.size());for(U32 q:o)fprintf(g," %u",q);fprintf(g,"\n");fclose(g);}}
