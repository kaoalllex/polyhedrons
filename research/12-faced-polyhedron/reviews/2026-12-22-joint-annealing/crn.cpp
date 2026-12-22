// Feasibility of one corner of the two-pencil limit.  A planes x + d*y + r*z + e = 0 near the axis {x=0,z=0} and slices y = t.  Far away in the upper half-plane z>0 the cells
// between two consecutive planes and two consecutive slices are free (the middle pattern), all other unbounded cells are void.  Every two of the A planes must share an edge here, and the horizontal plane must share an edge with every slice;
// a piece of a face that does not reach the middle is allowed only if it is the whole face.   Necessary for a solid with A planes in this pencil and the slices in the other one.
// usage: crn PAIRS HORIZONTAL SLICEPAIRS SECONDS SEED      (half-turn about z; HORIZONTAL 0 or 1 plane z + e = 0)
#include "crn.hpp"
#include <set>
int main(int argc,char**argv){initVCL();int k=atoi(argv[1]),F=atoi(argv[2]),m=atoi(argv[3]);double T=atof(argv[4]);int seed=atoi(argv[5]);int n=2*k+F+2*m,NA=2*k+F;mt19937_64 rng(seed*7919ull+11);uniform_real_distribution<double>U(0,1);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<int>p(n);for(int i=0;i<2*k;i++)p[i]=i^1;if(F)p[2*k]=2*k;for(int i=0;i<2*m;i++)p[NA+i]=NA+(i^1);vector<pair<vector<int>,vector<int>>>tie={{p,vector<int>(n,0)}};auto lu=[&](double lo,double hi){return pow(10.,lo+(hi-lo)*U(rng));};auto sg=[&]{return U(rng)<.5?-1.:1.;};
 long samples=0,dup=0,deg=0,tot[3]={};unordered_set<unsigned long long>seen;map<string,long>pat;double ts=0,first=-1;char fn[200];snprintf(fn,200,"crn_%d%d%d_%d.txt",k,F,m,seed);FILE*fo=nullptr;
 while(el()<T){samples++;vector<V4>A;vector<double>r(k),t(m);for(int i=0;i<k;i++){r[i]=sg()*lu(-1,1);double d=sg()*lu(-1.5,.5),e=sg()*lu(-1.5,.5);A.push_back({1,d,r[i],e});A.push_back({-1,-d,r[i],e});}if(F)A.push_back({0,0,1,sg()*lu(-1.5,.5)});for(int j=0;j<m;j++){t[j]=lu(-1,1);A.push_back({0,1,0,-t[j]});A.push_back({0,-1,0,-t[j]});}
  Crn I;I.H=A;I.NA=NA;if(F)for(int i=0;i<k;i++)I.par.insert(1u<<(2*k)|1u<<(2*i)|1u<<(2*i+1));
  vector<double>R,Y;for(double x:r){R.push_back(x);R.push_back(-x);}for(double x:t){Y.push_back(x);Y.push_back(-x);}sort(R.begin(),R.end());sort(Y.begin(),Y.end());vector<vector<U32>>P;
  for(size_t i=0;i+1<R.size();i++){vector<U32>row;double q=(R[i]+R[i+1])/2;for(size_t j=0;j+1<Y.size();j++){double y=(Y[j]+Y[j+1])/2;U32 z=0;for(int a=0;a<n;a++){double v=a<2*k?(a%2?q*1e9+A[a][2]*1e9:-q*1e9+A[a][2]*1e9):a<NA?1:A[a][1]*y+A[a][3];if(v>0)z|=1u<<a;}row.push_back(z);I.open.insert(z);}P.push_back(row);}
  if(!I.build([](U32){return -1;},[&](int a,int b){return b<NA||(F&&a==NA-1);},1e-10,&tie)){deg++;continue;}
  unsigned long long hh=1469598103934665603ull;for(auto&v:I.V){hh=(hh^v.b)*1099511628211ull;hh^=hh>>29;}if(!seen.insert(hh).second){dup++;continue;}
  double t2=el();vector<U32>out;int z=I.solve(20000,out);ts+=el()-t2;z=z==10?0:z==20?1:2;tot[z]++;
  if(z==0){if(first<0)first=el();set<U32>o(out.begin(),out.end());string s;for(auto&row:P){for(U32 q:row)s+=o.count(q)?'#':'.';s+='/';}pat[s]++;if(!fo)fo=fopen(fn,"w");fprintf(fo,"%d",n);for(auto&h:A)fprintf(fo," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(fo," %s cells",s.c_str());for(U32 q:out)fprintf(fo," %u",q);fprintf(fo,"\n");fflush(fo);}}
 long dn=tot[0]+tot[1]+tot[2];printf("corner: %d planes, %d slices: samples %ld types %ld dup %ld degenerate %ld | SAT %ld UNSAT %ld limit %ld in %.0f s, first at %.1f s, solve %.2f ms\n",NA,2*m,samples,dn,dup,deg,tot[0],tot[1],tot[2],el(),first,1e3*ts/max(1l,dn));
 vector<pair<long,string>>q;for(auto&x:pat)q.push_back({x.second,x.first});sort(q.rbegin(),q.rend());for(size_t i=0;i<q.size()&&i<6;i++)printf("   %ld  %s\n",q[i].first,q[i].second.c_str());}
