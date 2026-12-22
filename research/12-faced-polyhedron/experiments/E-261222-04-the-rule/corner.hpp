// Solid-first SAT (CaDiCaL, incremental, lazy connectivity cuts) for one arrangement of N planes: every plane carries exactly
// one disk, all pairs of planes share an edge.  Cells = sign masks.
#pragma once
#include "/Users/a.konyaev/.cache/sat-build/cadical/src/cadical.hpp"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <map>
#include <unordered_map>
#include <unordered_set>
#include <functional>
#include <string>
#include <cstring>
#include <chrono>
using namespace std; typedef array<double,3> V3; typedef array<double,4> V4; typedef unsigned U32;
static inline double dot3(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static vector<array<int,2>> VCLc; // forbidden octant patterns (mask,value)
static void initVCL(){ auto nb=[](int v,int k){return v^(1<<k);}; auto conn=[&](int s){if(!s)return true;int seen=s&-s;for(;;){int nx=seen;for(int i=0;i<8;i++)if(seen>>i&1)for(int k=0;k<3;k++)if(s>>nb(i,k)&1)nx|=1<<nb(i,k);if(nx==seen)break;seen=nx;}return seen==s;};
 vector<char>bad(256,0);for(int m=0;m<256;m++){bool ok=conn(m)&&conn(255^m);for(int ax=0;ax<3;ax++){int o[2],c=0;for(int k=0;k<3;k++)if(k!=ax)o[c++]=k;int act[4];for(int q=0;q<4;q++){int v=(q&1?1<<o[0]:0)|(q&2?1<<o[1]:0);act[q]=(m>>v&1)^(m>>(v|1<<ax)&1);}if(act[0]==act[3]&&act[1]==act[2]&&act[0]!=act[1])ok=false;}bad[m]=!ok;}
 vector<array<int,2>>imp;for(int mask=1;mask<256;mask++)for(int v=mask;;v=(v-1)&mask){bool all=true;for(int m=0;m<256&&all;m++)if((m&mask)==v&&!bad[m])all=false;if(all)imp.push_back({mask,v});if(!v)break;}
 vector<char>left=bad;for(;;){int best=0;array<int,2>b{};for(auto&p:imp){int c=0;for(int m=0;m<256;m++)if(left[m]&&(m&p[0])==p[1])c++;if(c>best||(c==best&&c&&__builtin_popcount(p[0])<__builtin_popcount(b[0]))){best=c;b=p;}}if(!best)break;VCLc.push_back(b);for(int m=0;m<256;m++)if((m&b[0])==b[1])left[m]=0;}}
struct Crn{ // one corner of the two-pencil limit: planes 0..NA-1 pass near the axis, the others are parallel slices across it
 int N;vector<V4>H;int nv=0;vector<int>cellv;vector<U32>cells;                // cellv[mask]
 vector<vector<int>>facv;vector<vector<vector<int>>>nbr;vector<vector<int>>flist;vector<int>fvar;vector<vector<char>>finf; // per plane local facet ids
 vector<unordered_map<U32,int>>fid; vector<vector<int>>edgesOf; vector<char>unb;long cuts=0;int iters=0;double minval=1e300;
 CaDiCaL::Solver*S=nullptr;~Crn(){delete S;}
 int NA=0;bool strictLines=true;vector<vector<int>>pairEdges;unordered_set<U32>open; // unbounded cells that continue into the middle of the solid
 vector<vector<char>>strip; // facets that continue into the middle
 unordered_set<U32>par; // triples of planes parallel to one line by symmetry: they have no vertex
 void cl(initializer_list<int>l){for(int x:l)S->add(x);S->add(0);}
 struct Vx{int t[3];U32 b;double p[3];};vector<Vx>V;
 // fixed: -1 none, 0 void, 1 solid.  need(a,b): pair must be adjacent
 bool build(const function<int(U32)>&fixed,const function<bool(int,int)>&need,double tol,const vector<pair<vector<int>,vector<int>>>*tie=nullptr){N=H.size();V.clear();
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){const V4&A=H[i],&B=H[j];for(int k=j+1;k<N;k++){const V4&C=H[k];double bc[3]={B[1]*C[2]-B[2]*C[1],B[2]*C[0]-B[0]*C[2],B[0]*C[1]-B[1]*C[0]},ca[3]={C[1]*A[2]-C[2]*A[1],C[2]*A[0]-C[0]*A[2],C[0]*A[1]-C[1]*A[0]},ab[3]={A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]};double D=A[0]*bc[0]+A[1]*bc[1]+A[2]*bc[2];if(j>=NA||par.count(1u<<i|1u<<j|1u<<k))continue;if(fabs(D)<1e-13)return false;Vx v;v.t[0]=i;v.t[1]=j;v.t[2]=k;for(int q=0;q<3;q++)v.p[q]=-(A[3]*bc[q]+B[3]*ca[q]+C[3]*ab[q])/D;v.b=0;for(int l=0;l<N;l++)if(l!=i&&l!=j&&l!=k){double x=dot3(&H[l][0],v.p)+H[l][3];minval=min(minval,fabs(x));if(fabs(x)<tol)return false;if(x>0)v.b|=1u<<l;}V.push_back(v);}}
  S=new CaDiCaL::Solver();S->set("quiet",1);cellv.assign(1u<<N,0);auto cell=[&](U32 q){int&c=cellv[q];if(!c){c=++nv;cells.push_back(q);}return c;};
  for(auto&v:V){int c8[8];U32 w[3]={1u<<v.t[0],1u<<v.t[1],1u<<v.t[2]};for(int o=0;o<8;o++)c8[o]=cell(v.b|(o&1?w[0]:0)|(o&2?w[1]:0)|(o&4?w[2]:0));for(auto&pt:VCLc){for(int u=0;u<8;u++)if(pt[0]>>u&1)S->add(pt[1]>>u&1?-c8[u]:c8[u]);S->add(0);}}
  fid.assign(N,{});flist.assign(N,{});nbr.assign(N,{});finf.assign(N,{});unb.assign(1u<<N,0);
  auto fac=[&](int p,U32 q){auto it=fid[p].find(q);if(it!=fid[p].end())return it->second;int id=flist[p].size();fid[p][q]=id;int f=++nv;flist[p].push_back(f);nbr[p].push_back({});int a=cellv[q],c=cellv[q|1u<<p];cl({-f,a,c});cl({-f,-a,-c});cl({f,-a,c});cl({f,a,-c});return id;};
  for(auto&v:V)for(int z=0;z<3;z++){int p=v.t[z];U32 x=1u<<v.t[(z+1)%3],y=1u<<v.t[(z+2)%3];fac(p,v.b);fac(p,v.b|x);fac(p,v.b|y);fac(p,v.b|x|y);}
  vector<vector<int>>on(N*N);for(int i=0;i<(int)V.size();i++){auto&v=V[i];on[v.t[0]*N+v.t[1]].push_back(i);on[v.t[0]*N+v.t[2]].push_back(i);on[v.t[1]*N+v.t[2]].push_back(i);}
  pairEdges.assign(N*N,{});
  for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){auto&L=on[a*N+b];if(L.empty())continue;const V4&A=H[a],&B=H[b];double d[3]={A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]};vector<pair<double,int>>o;for(int i:L)o.push_back({dot3(V[i].p,d),i});sort(o.begin(),o.end());U32 wa=1u<<a,wb=1u<<b;int m=o.size();
   for(int s=0;s<=m;s++){auto&v=V[o[s?s-1:0].second];int th=v.t[0]!=a&&v.t[0]!=b?v.t[0]:v.t[1]!=a&&v.t[1]!=b?v.t[1]:v.t[2];bool g=dot3(&H[th][0],d)>0;U32 q=v.b|((g==(s>0))?1u<<th:0);int c[4]={cellv[q],cellv[q|wa],cellv[q|wb],cellv[q|wa|wb]};if(s==0||s==m)unb[q]=unb[q|wa]=unb[q|wb]=unb[q|wa|wb]=1;
    cl({c[0],c[3],-c[1],-c[2]});cl({-c[0],-c[3],c[1],c[2]});int r=++nv;for(int bits=0;bits<16;bits++)if(__builtin_popcount(bits)%2==0){S->add(-r);for(int u=0;u<4;u++)S->add(bits>>u&1?-c[u]:c[u]);S->add(0);}pairEdges[a*N+b].push_back(r);
    int f0=fid[a][q],f1=fid[a][q|wb];nbr[a][f0].push_back(f1);nbr[a][f1].push_back(f0);f0=fid[b][q];f1=fid[b][q|wa];nbr[b][f0].push_back(f1);nbr[b][f1].push_back(f0);}
   if(need(a,b)){for(int r:pairEdges[a*N+b])S->add(r);S->add(0);}}
  for(U32 q:cells){int f=unb[q]&&!open.count(q)?0:fixed(q);if(f==0)cl({-cellv[q]});else if(f==1)cl({cellv[q]});}
  strip.assign(N,{});for(int p=0;p<N;p++){finf[p].assign(flist[p].size(),0);strip[p].assign(flist[p].size(),0);for(auto&x:fid[p]){U32 q=x.first,z=q|1u<<p;if(unb[q]&&unb[z]){if(open.count(q)||open.count(z))strip[p][x.second]=1;else finf[p][x.second]=1;}}if(p<NA){for(int f:flist[p])S->add(f);S->add(0);}
   for(int i=0;i<(int)flist[p].size();i++){auto&nb=nbr[p][i];sort(nb.begin(),nb.end());nb.erase(unique(nb.begin(),nb.end()),nb.end());if(strip[p][i])continue;if(p>=NA||(int)nb.size()<N-1){S->add(-flist[p][i]);for(int j:nb)S->add(flist[p][j]);S->add(0);}if(!finf[p][i]){S->add(flist[p][i]);for(int j:nb)S->add(-flist[p][j]);S->add(0);}}}
  if(tie)for(auto&g:*tie)for(U32 q:cells){U32 z=0;for(int i=0;i<N;i++)if((q>>i&1)^g.second[i])z|=1u<<g.first[i];if(!cellv[z]){return false;}if(z!=q)cl({-cellv[q],cellv[z]});}
  return true;}
 int solve(int maxit,vector<U32>&out,int conflicts=-1){vector<int>comp;vector<int>st;
  for(iters=0;iters<maxit;iters++){if(conflicts>=0)S->limit("conflicts",conflicts);int r=S->solve();if(r==20)return 20;if(r!=10)return 0;bool bad=false;vector<vector<int>>add;
   for(int p=0;p<N;p++){int m=flist[p].size();vector<char>a(m);for(int i=0;i<m;i++)a[i]=S->val(flist[p][i])>0;comp.assign(m,-1);int nc=0;vector<vector<int>>cs;
    // component 0: infinity (inactive)
    st.clear();cs.push_back({});for(int i=0;i<m;i++)if(finf[p][i]){comp[i]=0;st.push_back(i);cs[0].push_back(i);}while(!st.empty()){int u=st.back();st.pop_back();for(int z:nbr[p][u])if(comp[z]<0&&!a[z]){comp[z]=0;st.push_back(z);cs[0].push_back(z);}}nc=1;
    for(int i=0;i<m;i++)if(comp[i]<0){comp[i]=nc;cs.push_back({i});st.push_back(i);while(!st.empty()){int u=st.back();st.pop_back();for(int z:nbr[p][u])if(comp[z]<0&&a[z]==a[i]){comp[z]=nc;st.push_back(z);cs[nc].push_back(z);}}nc++;}
    vector<char>hs(nc,0);for(int c=1;c<nc;c++)for(int u:cs[c])hs[c]|=strip[p][u];int big=-1;for(int c=1;c<nc;c++)if(a[cs[c][0]]&&(big<0||hs[c]>hs[big]||(hs[c]==hs[big]&&cs[c].size()>cs[big].size())))big=c;
    for(int c=1;c<nc;c++){bool ac=a[cs[c][0]];if(ac?(p<NA?(hs[c]||c==big):(c==big&&hs[c])):(hs[c]&&(p>=NA||!strictLines)))continue;bad=true;vector<char>in(m,0);for(int u:cs[c])in[u]=1;vector<int>nb;for(int u:cs[c])for(int z:nbr[p][u])if(!in[z]){in[z]=1;nb.push_back(z);}
      int lim=min<int>(cs[c].size(),4);for(int x=0;x<lim;x++){vector<int>k;if(ac){k.push_back(-flist[p][cs[c][x]]);if(c!=big)k.push_back(-flist[p][cs[big][0]]);for(int z:nb)k.push_back(flist[p][z]);}else{k.push_back(flist[p][cs[c][x]]);for(int z:nb)k.push_back(-flist[p][z]);}add.push_back(k);}}}
   if(!bad){out.clear();for(U32 q:cells)if(S->val(cellv[q])>0)out.push_back(q);return 10;}
   for(auto&k:add){for(int x:k)S->add(x);S->add(0);cuts++;}}
  return 0;}
};
