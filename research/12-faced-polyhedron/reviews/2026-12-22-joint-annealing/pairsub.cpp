// For D2 solutions with 12 planes (three orbits of 4): does each pair of orbits (8 planes) carry a face-neighbourly solid?  Control: the same test for random planes.
// usage: pairsub SOLFILE [MAX]     prints the counts; also for 7..11-plane subsets when MAX<=3
#include "bsat.hpp"
static int solveSub(const vector<V4>&H){Inst I;I.H=H;if(!I.build([](U32){return -1;},[](int,int){return true;},1e-13))return -1;vector<U32>out;return I.solve(100000,out);}
int main(int argc,char**argv){initVCL();FILE*f=fopen(argv[1],"r");int mx=argc>2?atoi(argv[2]):1000000;static char buf[1<<20];int t=0;long c[4]={},rnd[2]={};mt19937_64 rng(5);normal_distribution<double>G(0,1);
 while(t<mx&&fgets(buf,sizeof buf,f)){char*p=buf;int n,k;sscanf(p,"%d%n",&n,&k);p+=k;vector<V4>H;for(int i=0;i<n;i++){V4 h;sscanf(p," %lf,%lf,%lf,%lf%n",&h[0],&h[1],&h[2],&h[3],&k);p+=k;H.push_back(h);}if(n!=12)continue;t++;int s=0;for(int o=0;o<3;o++){vector<V4>K;for(int i=0;i<12;i++)if(i/4!=o)K.push_back(H[i]);s+=solveSub(K)==10;}c[s]++;
  vector<V4>K;for(int j=0;j<2;j++){V4 h;for(auto&x:h)x=G(rng);K.push_back(h);K.push_back({h[0],-h[1],-h[2],h[3]});K.push_back({-h[0],h[1],-h[2],h[3]});K.push_back({-h[0],-h[1],h[2],h[3]});}int r=solveSub(K);if(r>=0)rnd[r==10]++;}
 printf("%s: %d solutions; number of 8-plane orbit pairs carrying a solid: 0:%ld 1:%ld 2:%ld 3:%ld | random D2 8 planes: %ld of %ld\n",argv[1],t,c[0],c[1],c[2],c[3],rnd[1],rnd[0]+rnd[1]);}
