// Exploratory program of the night 2026-12-22/23 (the pilot of PLAN.md); ../onesat.cpp is its clean version for the free mode.
// One SAT formula for all solids with pairwise adjacent faces whose planes are bundles of almost equal planes near m fixed planes in general position.
// The unknowns are the signs of all determinants of the thin bundles (an oriented matroid, 3-term Grassmann-Pluecker relations) and the solid cells.
// usage: bundles K0,K1,... LIMITSEED [solutions wanted] [PART PARTBITS] [SECONDS]    LIMITSEED 0 with four bundles is the tetrahedron; one number N instead of K0,K1,...: every arrangement of N planes
// environment: PERM, FLIP (generators of a symmetry; see grp.py), C3=1, C2=1 (symmetry breaking), VOID=1 (all thick cells empty), INSIDE=0|1, FIXFILE (known signs: lines a b c d s), CUBE, NOORD, ANYPAIRS, NOGAUGE, CFG, OPTS
// build: clang++ -O3 -march=native -std=c++17 -w -I$CADICAL/src -o bundles bundles.cpp $CADICAL/build/libcadical.a
#include "cadical.hpp"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <map>
#include <set>
#include <unordered_map>
#include <string>
#include <chrono>
using namespace std; typedef unsigned U32; typedef array<double,4> V4;
static vector<array<int,2>> VCLc;
static void initVCL(){ auto nb=[](int v,int k){return v^(1<<k);}; auto conn=[&](int s){if(!s)return true;int seen=s&-s;for(;;){int nx=seen;for(int i=0;i<8;i++)if(seen>>i&1)for(int k=0;k<3;k++)if(s>>nb(i,k)&1)nx|=1<<nb(i,k);if(nx==seen)break;seen=nx;}return seen==s;};
 vector<char>bad(256,0);for(int m=0;m<256;m++){bool ok=conn(m)&&conn(255^m);for(int ax=0;ax<3;ax++){int o[2],c=0;for(int k=0;k<3;k++)if(k!=ax)o[c++]=k;int act[4];for(int q=0;q<4;q++){int v=(q&1?1<<o[0]:0)|(q&2?1<<o[1]:0);act[q]=(m>>v&1)^(m>>(v|1<<ax)&1);}if(act[0]==act[3]&&act[1]==act[2]&&act[0]!=act[1])ok=false;
   for(int s=0;s<2;s++){int z[4];for(int q=0;q<4;q++){int v=(q&1?1<<o[0]:0)|(q&2?1<<o[1]:0)|(s?1<<ax:0);z[q]=m>>v&1;}if(z[0]==z[3]&&z[1]==z[2]&&z[0]!=z[1])ok=false;}}bad[m]=!ok;}
 vector<array<int,2>>imp;for(int mask=1;mask<256;mask++)for(int v=mask;;v=(v-1)&mask){bool all=true;for(int m=0;m<256&&all;m++)if((m&mask)==v&&!bad[m])all=false;if(all)imp.push_back({mask,v});if(!v)break;}
 vector<char>left=bad;for(;;){int best=0;array<int,2>b{};for(auto&p:imp){int c=0;for(int m=0;m<256;m++)if(left[m]&&(m&p[0])==p[1])c++;if(c>best||(c==best&&c&&__builtin_popcount(p[0])<__builtin_popcount(b[0]))){best=c;b=p;}}if(!best)break;VCLc.push_back(b);for(int m=0;m<256;m++)if((m&b[0])==b[1])left[m]=0;}}
static double det4(const V4&a,const V4&b,const V4&c,const V4&d){double r=0;static const int P[24][5]={{0,1,2,3,1},{0,1,3,2,-1},{0,2,1,3,-1},{0,2,3,1,1},{0,3,1,2,1},{0,3,2,1,-1},{1,0,2,3,-1},{1,0,3,2,1},{1,2,0,3,1},{1,2,3,0,-1},{1,3,0,2,-1},{1,3,2,0,1},{2,0,1,3,1},{2,0,3,1,-1},{2,1,0,3,-1},{2,1,3,0,1},{2,3,0,1,1},{2,3,1,0,-1},{3,0,1,2,-1},{3,0,2,1,1},{3,1,0,2,1},{3,1,2,0,-1},{3,2,0,1,-1},{3,2,1,0,1}};for(auto&p:P)r+=p[4]*a[p[0]]*b[p[1]]*c[p[2]]*d[p[3]];return r;}
int main(int c,char**v){initVCL();vector<int>K;{string s=v[1];size_t i=0;while(i<=s.size()){size_t j=s.find(',',i);if(j==string::npos)j=s.size();K.push_back(atoi(s.substr(i,j-i).c_str()));i=j+1;}}
 int seed=atoi(v[2]);long maxsol=c>3?atol(v[3]):1;int part=c>4?atoi(v[4]):0,pbits=c>5?atoi(v[5]):0;double limit=c>6?atof(v[6]):1e9;int inside=getenv("INSIDE")?atoi(getenv("INSIDE")):-1;
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int m=K.size(),N=0;vector<int>bun;for(int b=0;b<m;b++)for(int i=0;i<K[b];i++)bun.push_back(b);N=bun.size();bun.push_back(m);vector<V4>H(m+1);H[m]={0,0,0,1};
 if(seed==0&&m==4){H[0]={1,0,0,0};H[1]={0,1,0,0};H[2]={0,0,1,0};H[3]={-1,-1,-1,1};}else{mt19937_64 g(seed);normal_distribution<double>nd;for(int b=0;b<m;b++)for(auto&z:H[b])z=nd(g);}
 CaDiCaL::Solver S;S.set("quiet",1);if(getenv("CFG"))S.configure(getenv("CFG"));if(getenv("OPTS")){string q=getenv("OPTS");size_t i=0;while(i<q.size()){size_t j=q.find(' ',i);if(j==string::npos)j=q.size();string o=q.substr(i,j-i);size_t e=o.find('=');S.set(o.substr(0,e).c_str(),atoi(o.c_str()+e+1));i=j+1;}}int nv=1;const int TR=1;S.add(1);S.add(0);auto nw=[&]{return ++nv;};long ncl=0;
 auto cl=[&](const vector<int>&l){static vector<int>o;o.clear();for(int x:l){if(x==TR)return;if(x==-TR)continue;o.push_back(x);}for(int x:o)S.add(x);S.add(0);ncl++;};
 vector<vector<int>>G,GS;vector<int>GD;{auto split=[](const string&q,char c){vector<string>r;size_t i=0;for(;;){size_t j=q.find(c,i);if(j==string::npos){r.push_back(q.substr(i));return r;}r.push_back(q.substr(i,j-i));i=j+1;}};
  vector<int>id(N+1);for(int i=0;i<=N;i++)id[i]=i;G.push_back(id);GS.push_back(vector<int>(N+1,1));GD.push_back(1);
  if(getenv("PERM")){auto P=split(getenv("PERM"),';');auto F=split(getenv("FLIP")?getenv("FLIP"):"",';');auto D=split(getenv("DET")?getenv("DET"):"",';');vector<vector<int>>gp,gs;vector<int>gd;
   for(size_t k=0;k<P.size();k++){vector<int>p;for(auto&x:split(P[k],','))p.push_back(atoi(x.c_str()));p.push_back(N);if((int)p.size()!=N+1){fprintf(stderr,"PERM\n");return 1;}vector<int>f(N+1,1);if(k<F.size()&&!F[k].empty())for(auto&x:split(F[k],','))f[atoi(x.c_str())]=-1;gp.push_back(p);gs.push_back(f);gd.push_back(k<D.size()&&!D[k].empty()?atoi(D[k].c_str()):1);}
   for(size_t a=0;a<G.size();a++)for(size_t k=0;k<gp.size();k++){vector<int>z(N+1),f(N+1);for(int i=0;i<=N;i++){z[i]=gp[k][G[a][i]];f[i]=GS[a][i]*gs[k][G[a][i]];}int d=GD[a]*gd[k];bool old=false;for(size_t b=0;b<G.size();b++)if(G[b]==z){old=true;if(GS[b]!=f||GD[b]!=d){fprintf(stderr,"the signs do not form a group\n");return 1;}}if(!old){G.push_back(z);GS.push_back(f);GD.push_back(d);if(G.size()>200){fprintf(stderr,"group too large\n");return 1;}}}}}
 map<vector<int>,int>known; if(getenv("FIXFILE")){FILE*f=fopen(getenv("FIXFILE"),"r");int x,y,z,w,t;while(fscanf(f,"%d %d %d %d %d",&x,&y,&z,&w,&t)==5)known[{x,y,z,w}]=t;fclose(f);}
 map<vector<int>,int>chiv;vector<int>types;vector<array<int,4>>tname;
 auto chi=[&](int a,int b,int cc,int d)->int{int e[4]={0,0,0,0},s=0;bool nul=false;for(size_t gi=0;gi<G.size();gi++){auto&gr=G[gi];auto&gs=GS[gi];int f[4]={gr[a],gr[b],gr[cc],gr[d]},t=GD[gi]*gs[a]*gs[b]*gs[cc]*gs[d];for(int i=0;i<4;i++)for(int j=0;j+1<4-i;j++)if(f[j]>f[j+1]){swap(f[j],f[j+1]);t=-t;}bool less=!s||lexicographical_compare(f,f+4,e,e+4);if(less){copy(f,f+4,e);s=t;nul=false;}else if(equal(f,f+4,e)&&t!=s)nul=true;}if(nul)return 0;
  int B[4];for(int i=0;i<4;i++)B[i]=bun[e[i]];bool dis=B[0]!=B[1]&&B[1]!=B[2]&&B[2]!=B[3];if(dis)return s*(det4(H[B[0]],H[B[1]],H[B[2]],H[B[3]])>0?TR:-TR);
  vector<int>k;for(int i=0;i<4;i++){int mult=0;for(int j=0;j<4;j++)mult+=B[j]==B[i];k.push_back(mult>1?e[i]:1000+B[i]);}int&x=chiv[k];if(!x){for(size_t gi=0;gi<G.size()&&!x;gi++){int f[4],t=GD[gi];for(int i=0;i<4;i++){f[i]=G[gi][e[i]];t*=GS[gi][e[i]];}for(int i=0;i<4;i++)for(int j=0;j+1<4-i;j++)if(f[j]>f[j+1]){swap(f[j],f[j+1]);t=-t;}auto it=known.find({f[0],f[1],f[2],f[3]});if(it!=known.end())x=t*it->second>0?TR:-TR;}if(x)return s*x;x=nw();types.push_back(x);tname.push_back({e[0],e[1],e[2],e[3]});}return s*x;};
 map<pair<int,int>,int>xn;auto xnor=[&](int x,int y)->int{if(!x||!y)return 0;if(y==TR)return x;if(y==-TR)return -x;if(x==TR)return y;if(x==-TR)return -y;if(x==y)return TR;if(x==-y)return -TR;int s=1;if(x<0){x=-x;s=-s;}if(y<0){y=-y;s=-s;}if(x>y)swap(x,y);int&z=xn[{x,y}];if(!z){z=nw();cl({-z,-x,y});cl({-z,x,-y});cl({z,x,y});cl({z,-x,-y});}return s*z;};
 // sheet order inside a bundle at one corner (breaks the K! relabellings)
 if(m>=3)for(int b=0;b<m;b++){int a=-1,d=-1;for(int q=0;q<m;q++)if(q!=b)(a<0?a:d<0?d:a)=a<0||d<0?q:a;int pa=0,pd=0;while(bun[pa]!=a)pa++;while(bun[pd]!=d)pd++;int o=0;while(bun[o]!=b)o++;int from=0;if(getenv("NOORD")){string q=getenv("NOORD");size_t i=0;int x,y,n;while(i<q.size()&&sscanf(q.c_str()+i," %d:%d%n",&x,&y,&n)==2){if(x==b)from=y-o;i+=n;}}for(int i=from;i<K[b];i++)for(int j=i+1;j<K[b];j++)cl({chi(o+i,o+j,pa,pd)});}
 if(getenv("NOGAUGE"));else if(m==1&&G.size()==3&&getenv("C3")){ // rotation of order 3, free orbits (0,1,2), (3,4,5), ...: normals up, orbits ordered along the axis, first labels of the later orbits fixed by their signs on the ray 0,1
  auto sg=[&](int a,int b,int d,int p){return xnor(chi(a,b,d,p),chi(a,b,d,N));};int no=N/3;for(int o=0;o<no;o++)cl({chi(3*o,3*o+1,3*o+2,N)});for(int o=0;o<no;o++)for(int q=o+1;q<no;q++)cl({-sg(3*o,3*o+1,3*o+2,3*q)});
  for(int q=1;q<no;q++){int x=chi(0,1,3*q,N),y=chi(0,1,3*q+1,N),z=chi(0,1,3*q+2,N);cl({-y,x});cl({-z,y});}}
 else if(m==1&&G.size()==2&&getenv("C2")){ // half-turn, pairs (0,1), (2,3), ..., perhaps one invariant plane N-1.  Normals up; pairs ordered along the axis; the first plane of the later pairs is positive in the direction of the line 0,1
  auto sg=[&](int a,int b,int d,int p){return xnor(chi(a,b,d,p),chi(a,b,d,N));};int np=N/2;for(int i=0;i<np;i++)for(int j=i+1;j<np;j++){cl({-sg(2*i,2*i+1,2*j+1,2*j)});cl({sg(2*j,2*j+1,2*i+1,2*i)});}
  for(int j=1;j<np;j++)cl({chi(0,1,2*j,N)});
  if(N&1){int I=N-1;if(GS[1][I]<0)cl({chi(0,1,I,N)});else{auto at=[&](int i){return sg(2*i,2*i+1,i?0:2,I);};int half=getenv("HALF")?atoi(getenv("HALF")):np/2;for(int i=half;i<np;i++)cl({at(i)});for(int i=0;i+1<half;i++)cl({-at(i),at(i+1)});}}}
 else if(m==1&&G.size()>1){ // orientation of every orbit: its first plane is positive at a point of three planes from other orbits
  vector<int>orb(N,-1);int no=0;for(int p=0;p<N;p++)if(orb[p]<0){for(auto&gr:G)orb[gr[p]]=no;no++;}
  for(int o=0;o<no;o++){int p=0;while(orb[p]!=o)p++;bool done=false;for(int x=0;x<N&&!done;x++)for(int y=x+1;y<N&&!done;y++)for(int z=y+1;z<N&&!done;z++)if(x!=p&&y!=p&&z!=p&&chi(x,y,z,p)&&chi(x,y,z,N)){cl({xnor(chi(x,y,z,p),chi(x,y,z,N))});done=true;}}}
 if(m==1&&G.size()==1){ // one free bundle = every arrangement.  Reorient the planes: plane d>=3 positive at the point 0,1,2; planes 0,1,2 positive at the points (1,2,3), (0,2,3), (0,1,3)
  auto sg=[&](int a,int b,int d,int p){return xnor(chi(a,b,d,p),chi(a,b,d,N));};for(int p=3;p<N;p++)cl({sg(0,1,2,p)});cl({sg(1,2,3,0)});cl({sg(0,2,3,1)});cl({sg(0,1,3,2)});cl({chi(0,1,2,N)});}
 // Grassmann-Pluecker relations
 {set<vector<int>>done;int E=N+1;for(int x=0;x<E;x++)for(int y=x+1;y<E;y++){vector<int>r;for(int z=0;z<E;z++)if(z!=x&&z!=y)r.push_back(z);int n=r.size();for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)for(int l=k+1;l<n;l++){int a=r[i],b=r[j],d=r[k],e=r[l];int q[3]={xnor(chi(x,y,a,b),chi(x,y,d,e)),-xnor(chi(x,y,a,d),chi(x,y,b,e)),xnor(chi(x,y,a,e),chi(x,y,b,d))};vector<int>k1,k2;for(int z:q)if(z){k1.push_back(z);k2.push_back(-z);}if(k1.empty())continue;sort(k1.begin(),k1.end());if(!done.insert(k1).second)continue;cl(k1);cl(k2);}}}
 vector<int>cellv(1u<<N,0);auto cell=[&](U32 q){int&x=cellv[q];if(x)return x;U32 best=q;if(G.size()>1)for(size_t gi=0;gi<G.size();gi++){U32 z=0;for(int i=0;i<N;i++)if((q>>i&1)==(GS[gi][i]>0?1u:0u))z|=1u<<G[gi][i];best=min(best,z);}if(best!=q){int&y=cellv[best];if(!y)y=nw();cellv[q]=y;return cellv[q];}x=nw();return x;};
 struct At{int var;U32 b;};struct Vx{int t[3];vector<int>lit;vector<At>at;int loc[8];};vector<Vx>V;map<array<int,3>,int>vid;
 auto makeAt=[&](const vector<int>&lit){ // lit[d]: literal "plane d is positive here", 0 for the planes through the point
  vector<int>dl;for(int d=0;d<N;d++)if(lit[d]&&abs(lit[d])!=TR)dl.push_back(abs(lit[d]));sort(dl.begin(),dl.end());dl.erase(unique(dl.begin(),dl.end()),dl.end());vector<At>r;for(int y=0;y<1<<dl.size();y++){U32 b=0;for(int d=0;d<N;d++)if(lit[d]){bool val;if(abs(lit[d])==TR)val=lit[d]>0;else{int i=lower_bound(dl.begin(),dl.end(),abs(lit[d]))-dl.begin();val=(y>>i&1)==(lit[d]>0);}if(val)b|=1u<<d;}
   int x=TR;if(!dl.empty()){x=nw();vector<int>k={x};for(int i=0;i<(int)dl.size();i++){int l=y>>i&1?dl[i]:-dl[i];cl({-x,l});k.push_back(-l);}cl(k);}r.push_back({x,b});}if(r.size()>1){vector<int>k;for(auto&a:r)k.push_back(a.var);cl(k);}return r;};
 auto image=[&](U32 q,size_t gi){U32 z=0;for(int i=0;i<N;i++)if((q>>i&1)==(GS[gi][i]>0?1u:0u))z|=1u<<G[gi][i];return z;};vector<size_t>inv(G.size());for(size_t a=0;a<G.size();a++)for(size_t b=0;b<G.size();b++){bool e=true;for(int i=0;i<N&&e;i++)e=G[b][G[a][i]]==i;if(e)inv[a]=b;}
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int d=b+1;d<N;d++){Vx x;x.t[0]=a;x.t[1]=b;x.t[2]=d;x.lit.assign(N,0);int inf=chi(a,b,d,N);if(!inf)continue;for(int e=0;e<N;e++)if(e!=a&&e!=b&&e!=d){x.lit[e]=xnor(chi(a,b,d,e),inf);if(!x.lit[e]){fprintf(stderr,"four planes through a point: %d %d %d %d\n",a,b,d,e);return 1;}}
   {array<int,3>best={a,b,d};size_t bg=0;for(size_t gi=1;gi<G.size();gi++){array<int,3>z={G[gi][a],G[gi][b],G[gi][d]};sort(z.begin(),z.end());if(z<best){best=z;bg=gi;}}
    if(bg){Vx&y=V[vid.at(best)];U32 w3=(1u<<a)|(1u<<b)|(1u<<d);for(auto&q:y.at)x.at.push_back({q.var,image(q.b,inv[bg])&~w3});for(int o=0;o<8;o++){U32 w=image((o&1?1u<<a:0)|(o&2?1u<<b:0)|(o&4?1u<<d:0),bg);int u=0;for(int i=0;i<3;i++)if(w>>y.t[i]&1)u|=1<<i;x.loc[o]=y.loc[u];}vid[{a,b,d}]=V.size();V.push_back(x);continue;}}
   x.at=makeAt(x.lit);
   for(int o=0;o<8;o++){U32 w=(o&1?1u<<a:0)|(o&2?1u<<b:0)|(o&4?1u<<d:0);if(x.at.size()==1)x.loc[o]=cell(x.at[0].b|w);else{x.loc[o]=nw();for(auto&q:x.at){int z=cell(q.b|w);cl({-q.var,-x.loc[o],z});cl({-q.var,x.loc[o],-z});}}}
   for(auto&pt:VCLc){vector<int>k;for(int u=0;u<8;u++)if(pt[0]>>u&1)k.push_back(pt[1]>>u&1?-x.loc[u]:x.loc[u]);cl(k);}vid[{a,b,d}]=V.size();V.push_back(x);}
 // points at infinity: every cell there is empty
 struct Inf{int p,a;U32 also;vector<int>lit;vector<At>at;};vector<Inf>F;
 for(int p=0;p<N;p++)for(int a=p+1;a<N;a++){Inf x;bool first=true;for(auto&gr:G){int y=min(gr[p],gr[a]),z=max(gr[p],gr[a]);if(y<p||(y==p&&z<a))first=false;}x.p=p;x.a=a;x.lit.assign(N,0);U32 also=0;for(int d=0;d<N;d++)if(d!=p&&d!=a){x.lit[d]=chi(p,a,N,d);if(!x.lit[d])also|=1u<<d;}x.also=also;x.at=makeAt(x.lit);U32 full=((1u<<N)-1)&~(1u<<p)&~(1u<<a)&~also;for(auto&q:x.at)for(int s=0;s<2;s++){U32 b=s?full&~q.b:q.b;for(U32 z=also;first;z=(z-1)&also){for(int o=0;o<4;o++)cl({-q.var,-cell(b|z|(o&1?1u<<p:0)|(o&2?1u<<a:0))});if(!z)break;}}F.push_back(x);}
 // all pairs share an edge
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){bool first=true;for(auto&gr:G){int y=min(gr[a],gr[b]),z=max(gr[a],gr[b]);if(y<a||(y==a&&z<b))first=false;}if(!first)continue;vector<int>k;for(auto&x:V){int ia=-1,ib=-1,ic=-1;for(int i=0;i<3;i++)(x.t[i]==a?ia:x.t[i]==b?ib:ic)=i;if(ia<0||ib<0)continue;for(int s=0;s<2;s++){int r=nw();int z[4];for(int q=0;q<4;q++)z[q]=x.loc[(q&1?1<<ia:0)|(q&2?1<<ib:0)|(s?1<<ic:0)];for(int y=0;y<16;y++)if(__builtin_popcount(y)%2==0){vector<int>w={-r};for(int q=0;q<4;q++)w.push_back(y>>q&1?-z[q]:z[q]);cl(w);}k.push_back(r);}}if(!getenv("ANYPAIRS"))cl(k);}
 if(inside>=0&&m==4&&seed==0)cl({inside?cell((1u<<N)-1):-cell((1u<<N)-1)});
 // VOID=1: every cell that is thick in the limit is empty
 if(getenv("VOID"))for(U32 q=0;q<1u<<m;q++){U32 w=0;for(int p=0;p<N;p++)if(q>>bun[p]&1)w|=1u<<p;cl({-cell(w)});}
 // CUBE="i:j,a,c:+ ...": the plane i is above (+) or below (-) at the point of the planes j, a, c
 if(getenv("CUBE")){string q=getenv("CUBE");size_t i=0;while(i<q.size()){int p,x,y,z;char w;int n=0;if(sscanf(q.c_str()+i," %d:%d,%d,%d:%c%n",&p,&x,&y,&z,&w,&n)<5)break;i+=n;int l=xnor(chi(x,y,z,p),chi(x,y,z,N));cl({w=='+'?l:-l});}}
 for(int i=0;i<pbits;i++){int x=types[(size_t)(i*7919+13)%types.size()];S.add(part>>i&1?x:-x);S.add(0);}
 // facets on demand
 map<pair<int,U32>,int>exv,acv,efv,ifv,ufv;
 auto canon=[&](int&p,U32&q){int bp=p;U32 bq=q;for(size_t gi=1;gi<G.size();gi++){int y=G[gi][p];if(y>bp)continue;U32 z=image(q,gi)&~(1u<<y);if(y<bp||z<bq){bp=y;bq=z;}}p=bp;q=bq;};
 auto ex=[&](int p,U32 q){int&x=exv[{p,q}];if(x)return x;x=nw();vector<int>k={-x};for(auto&u:V){U32 w=(1u<<u.t[0])|(1u<<u.t[1])|(1u<<u.t[2]);if(!(w>>p&1))continue;for(auto&t:u.at)if(((t.b^q)&~w)==0){k.push_back(t.var);cl({-t.var,x});}}cl(k);return x;};
 auto ac=[&](int p,U32 q){int&x=acv[{p,q}];if(x)return x;x=nw();int a=cell(q),b=cell(q|1u<<p);cl({-x,a,b});cl({-x,-a,-b});cl({x,-a,b});cl({x,a,-b});return x;};
 auto EF=[&](int p,U32 q){canon(p,q);int&x=efv[{p,q}];if(x)return x;int e=ex(p,q),a=ac(p,q);x=nw();cl({-x,e});cl({-x,a});cl({x,-e,-a});return x;};
 auto IF=[&](int p,U32 q){canon(p,q);int&x=ifv[{p,q}];if(x)return x;int e=ex(p,q),a=ac(p,q);x=nw();cl({-x,e});cl({-x,-a});cl({x,-e,a});return x;};
 auto UF=[&](int p,U32 q){canon(p,q);int&x=ufv[{p,q}];if(x)return x;x=nw();vector<int>k={-x};U32 all=(1u<<N)-1;for(auto&u:F)if(u.p==p||u.a==p){U32 w=(1u<<u.p)|(1u<<u.a)|u.also;for(auto&t:u.at)for(int s=0;s<2;s++){U32 b=s?(all&~w)&~t.b:t.b;if(((b^q)&~w)==0)k.push_back(t.var);}}cl(k);return x;};
 fprintf(stderr,"%s limit %d: %zu type variables, %d variables, %ld clauses, %.2f s\n",v[1],seed,types.size(),nv,ncl,el());
 struct Term:CaDiCaL::Terminator{double end;chrono::steady_clock::time_point t0;bool terminate()override{return chrono::duration<double>(chrono::steady_clock::now()-t0).count()>end;}}term;term.end=limit;term.t0=t0;S.connect_terminator(&term);
 printf("names");for(auto&t:tname)printf(" %d,%d,%d,%d",t[0],t[1],t[2],t[3]);printf(" limits");for(auto&h:H)printf(" %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);printf("\n");fflush(stdout);
 long sols=0,cuts=0,its=0;int res=0;double lastp=el();
 for(;;){its++;res=S.solve();if(res!=10)break;auto val=[&](int l){return l>0?S.val(l)>0:S.val(-l)<0;};
  if(el()-lastp>30){lastp=el();fprintf(stderr,"  %.0f s: %ld rounds, %ld cuts, %ld solutions\n",el(),its,cuts,sols);}
  vector<U32>vb;for(auto&x:V){U32 b=0;for(int d=0;d<N;d++)if(x.lit[d]&&val(x.lit[d]))b|=1u<<d;vb.push_back(b);}
  auto solid=[&](U32 q){return cellv[q]&&S.val(cellv[q])>0;};vector<vector<int>>add;struct Req{int kind;int p;vector<U32>pos,neg;vector<U32>unb;};vector<Req>rq;
  for(int p=0;p<N;p++){bool first=true;for(auto&gr:G)if(gr[p]<p)first=false;if(!first)continue;map<U32,int>id;vector<U32>f;auto get=[&](U32 q){auto it=id.find(q);if(it!=id.end())return it->second;int i=f.size();id[q]=i;f.push_back(q);return i;};
   for(size_t i=0;i<V.size();i++){auto&x=V[i];int o[2],n=0;bool on=false;for(int z=0;z<3;z++)if(x.t[z]==p)on=true;else if(n<2)o[n++]=x.t[z];if(!on)continue;for(int y=0;y<4;y++)get(vb[i]|(y&1?1u<<o[0]:0)|(y&2?1u<<o[1]:0));}
   vector<char>unb(f.size(),0);U32 all=(1u<<N)-1;for(auto&u:F)if(u.p==p||u.a==p){int o=u.p==p?u.a:u.p;U32 b=0;for(int d=0;d<N;d++)if(u.lit[d]&&val(u.lit[d]))b|=1u<<d;U32 w=(1u<<u.p)|(1u<<u.a)|u.also;for(int s=0;s<2;s++){U32 bb=s?(all&~w)&~b:b;for(U32 z=u.also;;z=(z-1)&u.also){for(int y=0;y<2;y++){auto it=id.find(bb|z|(y?1u<<o:0));if(it!=id.end())unb[it->second]=1;}if(!z)break;}}}
   int n=f.size();vector<char>a(n);for(int i=0;i<n;i++)a[i]=solid(f[i])!=solid(f[i]|1u<<p);vector<int>comp(n,-1);vector<vector<int>>cs;vector<int>st;cs.push_back({});for(int i=0;i<n;i++)if(unb[i]){comp[i]=0;st.push_back(i);cs[0].push_back(i);}
   auto grow=[&](int cc,bool act){while(!st.empty()){int u=st.back();st.pop_back();for(int d=0;d<N;d++)if(d!=p){auto it=id.find(f[u]^1u<<d);if(it==id.end())continue;int z=it->second;if(comp[z]<0&&(bool)a[z]==act){comp[z]=cc;st.push_back(z);cs[cc].push_back(z);}}}};grow(0,false);
   for(int i=0;i<n;i++)if(comp[i]<0){comp[i]=cs.size();cs.push_back({i});st.push_back(i);grow(comp[i],a[i]);}
   int big=-1;for(int k=1;k<(int)cs.size();k++)if(a[cs[k][0]]&&(big<0||cs[k].size()>cs[big].size()))big=k;
   for(int k=1;k<(int)cs.size();k++){if(k==big)continue;Req r;r.p=p;set<U32>in;for(int u:cs[k])in.insert(f[u]);set<U32>nb;for(U32 q:in)for(int d=0;d<N;d++)if(d!=p&&!in.count(q^1u<<d))nb.insert(q^1u<<d);r.kind=a[cs[k][0]]?1:0;r.pos.assign(nb.begin(),nb.end());int lim=min<int>(cs[k].size(),3);for(int i=0;i<lim;i++)r.neg.push_back(f[cs[k][i]]);if(r.kind)r.unb.push_back(f[cs[big][0]]);else r.unb.assign(in.begin(),in.end());rq.push_back(r);}}
  if(rq.empty()){sols++;printf("%s limit %d solution %ld type ",v[1],seed,sols);vector<int>bl;for(size_t i=0;i<types.size();i++){int x=S.val(types[i])>0;putchar(x?'+':'-');bl.push_back(x?-types[i]:types[i]);}printf(" cells");for(U32 q=0;q<1u<<N;q++){if(!solid(q))continue;bool e=false;for(size_t i=0;i<V.size()&&!e;i++){U32 w=(1u<<V[i].t[0])|(1u<<V[i].t[1])|(1u<<V[i].t[2]);e=((vb[i]^q)&~w)==0;}if(e)printf(" %u",q);}printf("\n");fflush(stdout);if(sols>=maxsol)break;cl(bl);continue;}
  for(auto&r:rq)for(U32 x:r.neg){vector<int>k;if(r.kind){k={-EF(r.p,x),-EF(r.p,r.unb[0])};for(U32 z:r.pos)k.push_back(EF(r.p,z));}else{k={-IF(r.p,x)};for(U32 z:r.pos)k.push_back(IF(r.p,z));for(U32 z:r.unb)k.push_back(UF(r.p,z));}cl(k);cuts++;}}
 fprintf(stderr,"%s limit %d part %d/%d: %s, %ld solutions, %ld rounds, %ld cuts, %lld conflicts, %.1f s\n",v[1],seed,part,1<<pbits,res==20?"complete":res==10?"stopped at the wanted number":"UNKNOWN (time)",sols,its,cuts,(long long)S.get_statistic_value("conflicts"),el());}
