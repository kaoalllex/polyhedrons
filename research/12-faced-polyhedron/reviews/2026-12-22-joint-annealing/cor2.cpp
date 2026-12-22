// Exact SAT decision for random plane sets with one half-turn (about z) near the two-pencil limit.
// Pencil x: planes through {x=0,z=-1}; pencil y: planes through {y=0,z=1}.  A letter x or y is a pair of planes, X or Y the single horizontal plane.
// usage: cor2 TYPES DL SECONDS SEED [CONFLICTS]      e.g. cor2 yyxxxX .02 60 1
#include "bsat.hpp"
int main(int argc,char**argv){initVCL();string ty=argv[1];double L=atof(argv[2]),T=atof(argv[3]);int seed=atoi(argv[4]);int cl=argc>5?atoi(argv[5]):-1;mt19937_64 rng(seed*7919ull+11);uniform_real_distribution<double>U(0,1);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int n=0;vector<int>p;for(char c:ty){if(c=='x'||c=='y'){p.push_back(n+1);p.push_back(n);n+=2;}else{p.push_back(n);n++;}}vector<pair<vector<int>,vector<int>>>tie={{p,vector<int>(n,0)}};
 auto lu=[&](double lo,double hi){return pow(10.,lo+(hi-lo)*U(rng));};auto sg=[&]{return U(rng)<.5?-1.:1.;};long samples=0,dup=0,deg=0,tot[3]={};unordered_set<unsigned long long>seen;double tb=0,ts=0,first=-1;char fn[200];snprintf(fn,200,"cor2_%s_%s_%d.txt",argv[1],argv[2],seed);FILE*fo=nullptr;
 while(el()<T){samples++;vector<V4>A;for(char c:ty){bool x=c=='x'||c=='X';double s=lu(-1,1),d=L*sg()*lu(-1.5,0),e=L*sg()*lu(-1.5,0);V4 h;if(c=='x'||c=='y'){h=x?V4{1,d,s*(1+e),s*(1-e)}:V4{d,1,s*(1+e),-s*(1-e)};}else h=x?V4{0,0,1+e,1-e}:V4{0,0,1+e,-(1-e)};double z=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);for(auto&q:h)q/=z;A.push_back(h);if(c=='x'||c=='y')A.push_back({-h[0],-h[1],h[2],h[3]});}
  Inst I;I.H=A;for(int s=0;s<n;s++)if(p[s]==s)for(int i=0;i<n;i++)if(p[i]>i)I.par.insert(1u<<s|1u<<i|1u<<p[i]);double t1=el();if(!I.build([](U32){return -1;},[](int,int){return true;},1e-12,&tie)){deg++;continue;}
  unsigned long long hh=1469598103934665603ull;for(auto&v:I.V){hh=(hh^v.b)*1099511628211ull;hh^=hh>>29;}if(!seen.insert(hh).second){dup++;continue;}
  double t2=el();vector<U32>out;int r=I.solve(20000,out,cl);tb+=t2-t1;ts+=el()-t2;int z=r==10?0:r==20?1:2;tot[z]++;
  if(r==10){if(first<0)first=el();if(!fo)fo=fopen(fn,"w");fprintf(fo,"%d",n);for(auto&h:A)fprintf(fo," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(fo," cells");for(U32 q:out)fprintf(fo," %u",q);fprintf(fo,"\n");fflush(fo);}}
 long dn=tot[0]+tot[1]+tot[2];printf("%s n=%d DL %s s%d: samples %ld types %ld dup %ld degenerate %ld | SAT %ld UNSAT %ld limit %ld in %.0f s, first at %.1f s, build %.2f ms solve %.2f ms\n",argv[1],n,argv[2],seed,samples,dn,dup,deg,tot[0],tot[1],tot[2],el(),first,1e3*tb/max(1l,dn),1e3*ts/max(1l,dn));}
