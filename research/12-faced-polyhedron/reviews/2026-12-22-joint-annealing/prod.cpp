// Exact SAT decision for "product" arrangements: K pairs of planes parallel to the y axis, M pairs parallel to the x axis, F horizontal planes (0 or 1), half-turn about z.
// No three planes of one family meet, so every section z=const is a grid whose lines move with z.
// SYM 1: half-turn only; SYM 2: also (x,y,z)->(y,x,-z), then M=K and F=0.   EPS: tilt that perturbs the families (0 = exact product).
// usage: prod K F M SYM SECONDS SEED [CONFLICTS] [EPS]
#include "bsat.hpp"
int main(int argc,char**argv){initVCL();int K=atoi(argv[1]),F=atoi(argv[2]),M=atoi(argv[3]),sym=atoi(argv[4]);double T=atof(argv[5]);int seed=atoi(argv[6]),cl=argc>7?atoi(argv[7]):-1;double EPS=argc>8?atof(argv[8]):0;mt19937_64 rng(seed*7919ull+5);uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int N=2*K+F+2*M;unordered_set<unsigned long long>seen;long sm=0,dup=0,deg=0,tot[3]={};double ts=0,mx=0,first=-1;char fn[100];snprintf(fn,100,"prod_%d%d%d_%d_%d.txt",K,F,M,sym,seed);FILE*fo=nullptr;vector<int>p(N);for(int i=0;i<N;i++)p[i]=(F&&i==N-1)?i:i^1;vector<pair<vector<int>,vector<int>>>tie={{p,vector<int>(N,0)}};if(sym==2){vector<int>s(N);for(int i=0;i<2*K;i++){s[i]=2*K+i;s[2*K+i]=i;}tie.push_back({s,vector<int>(N,0)});}
 while(el()<T){sm++;vector<V4>A;Inst I;auto add=[&](V4 h){double z=1/sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);for(auto&x:h)x*=z;A.push_back(h);A.push_back({-h[0],-h[1],h[2],h[3]});};
  for(int i=0;i<K;i++){double a=M_PI*U(rng);add({1,EPS*G(rng),cos(a)*1.5*exp(.7*G(rng)),sin(a)*1.5*exp(.7*G(rng))});}
  if(sym==2)for(int i=0;i<2*K;i++){V4 h=A[i];A.push_back({h[1],h[0],-h[2],h[3]});}else for(int j=0;j<M;j++){double a=M_PI*U(rng);add({EPS*G(rng),1,cos(a)*1.5*exp(.7*G(rng)),sin(a)*1.5*exp(.7*G(rng))});}
  if(F)A.push_back({0,0,1,1.5*(2*U(rng)-1)});
  I.H=A;auto fam=[&](int i){return (F&&i==N-1)?3:i<2*K?1:2;};for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++){int f=fam(i)&fam(j)&fam(k);bool ax=F&&k==N-1&&(i^1)==j;if(EPS==0?f!=0:ax)I.par.insert(1u<<i|1u<<j|1u<<k);}
  if(!I.build([](U32){return -1;},[](int,int){return true;},1e-9,&tie)){deg++;continue;}
  unsigned long long hh=1469598103934665603ull;for(auto&v:I.V){hh=(hh^v.b)*1099511628211ull;hh^=hh>>29;}if(!seen.insert(hh).second){dup++;continue;}
  double t2=el();vector<U32>o;int z=I.solve(20000,o,cl);double d=el()-t2;ts+=d;mx=max(mx,d);z=z==10?0:z==20?1:2;tot[z]++;
  if(z==0){if(first<0){first=el();printf("SAT n=%d at %.1f s, %d cells\n",N,first,(int)o.size());fflush(stdout);}if(!fo)fo=fopen(fn,"w");fprintf(fo,"%d",N);for(auto&h:A)fprintf(fo," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(fo," cells");for(U32 x:o)fprintf(fo," %u",x);fprintf(fo,"\n");fflush(fo);}}
 printf("product n=%d = %d+%d+%d sym %d eps %g s%d: samples %ld dup %ld degenerate %ld | SAT %ld UNSAT %ld limit %ld in %.0f s, solve %.1f ms max %.1f s\n",N,2*K,F,2*M,sym,EPS,seed,sm,dup,deg,tot[0],tot[1],tot[2],el(),1e3*ts/max(1l,tot[0]+tot[1]+tot[2]),mx);}
