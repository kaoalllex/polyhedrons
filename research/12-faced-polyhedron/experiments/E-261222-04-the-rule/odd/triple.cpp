// n -> n+2: replace one plane h of a solid by three almost equal planes h + eta v, h + eta del w, h with the layers  below | empty | below | above  (the step k -> k+2 of the rule).
// usage: triple FILE SEED SECONDS [NV NW BASE PLANE]   FILE: one solid per line "n a,b,c,d ... cells m m ..."  ; prints solids in the same format
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <chrono>
#include <string>
#include <iostream>
#include <sstream>
#include <map>
#include <set>
using namespace std;typedef array<double,3>V3;typedef array<double,4>V4;typedef unsigned U;
static double dt(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}static V3 cr(const V4&a,const V4&b){return{a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
struct Base{int n;vector<V4>H;vector<char>in;};
struct Tr{int n;vector<V4>H;const Base*B;int h; // new planes: old ones with h replaced by h1 at its place, then h2, h3 at n, n+1
 bool on(U m)const{int N=B->n;U o=m&((1u<<N)-1);bool s1=m>>h&1,s2=m>>N&1,s3=m>>(N+1)&1;if(!s1)return B->in[o];if(!s2)return false;if(!s3)return B->in[o&~(1u<<h)];return B->in[o];}};
// returns 0 and the number of vertices if every plane carries one polygon and all pairs share an edge; else a failure code
static int check(const Tr&T,int&nv){int n=T.n;static int id[20][20];vector<array<int,3>>E;vector<vector<array<int,2>>>P(n);nv=0;struct Ev{double t;int c;};Ev ev[20];map<array<int,3>,int>vid;auto vx=[&](int a,int b,int c){array<int,3>k={a,b,c};sort(k.begin(),k.end());auto it=vid.find(k);if(it!=vid.end())return it->second;int z=vid.size();vid[k]=z;return z;};
 vector<pair<int,int>>ord;int N=T.B->n;vector<int>nw={T.h,N,N+1};for(int a:nw)for(int b=0;b<n;b++)if(b!=a&&!(find(nw.begin(),nw.end(),b)!=nw.end()&&b<a))ord.push_back({a,b});for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(find(nw.begin(),nw.end(),a)==nw.end()&&find(nw.begin(),nw.end(),b)==nw.end())ord.push_back({a,b});
 for(auto&pr:ord){int a=pr.first,b=pr.second;const V4&A=T.H[a],&B=T.H[b];V3 d=cr(A,B);double l=sqrt(dt(&d[0],&d[0]));if(l<1e-12)return 9;for(auto&x:d)x/=l;V4 D={d[0],d[1],d[2],0};V3 u=cr(B,D),w=cr(D,A);double p[3];for(int z=0;z<3;z++)p[z]=-(A[3]*u[z]+B[3]*w[z])/l;int m=0;U q=0;for(int c=0;c<n;c++)if(c!=a&&c!=b){double s=dt(&T.H[c][0],&d[0]),v=dt(&T.H[c][0],p)+T.H[c][3];if(fabs(s)<1e-13){if(v>0)q|=1u<<c;continue;}ev[m++]={-v/s,c};if(s<0)q|=1u<<c;}
  sort(ev,ev+m,[](const Ev&x,const Ev&y){return x.t<y.t;});bool pr1=false;int got=0,last=-1;U wa=1u<<a,wb=1u<<b;for(int s=0;s<=m;s++){int k=T.on(q)+2*T.on(q|wa)+4*T.on(q|wb)+8*T.on(q|wa|wb);if(k==6||k==9)return 1;bool e=__builtin_popcount(k)&1;if(e&&(s==0||s==m))return 2;if(e&&!pr1)last=vx(a,b,ev[s-1].c);if(!e&&pr1){int z=vx(a,b,ev[s-1].c);P[a].push_back({last,z});P[b].push_back({last,z});got++;}pr1=e;if(s<m)q^=1u<<ev[s].c;}
  if(!got)return 3;}
 int V=vid.size();vector<int>f(V);for(int p=0;p<n;p++){for(int i=0;i<V;i++)f[i]=i;auto r=[&](int x){while(f[x]!=x)x=f[x]=f[f[x]];return x;};vector<int>dg(V,0);int c=0,k=0;for(auto&e:P[p]){dg[e[0]]++;dg[e[1]]++;int x=r(e[0]),y=r(e[1]);if(x==y)k++;else f[x]=y;}for(int i=0;i<V;i++)if(dg[i]){if(dg[i]!=2)return 5;if(r(i)==i)c++;}if(c!=1)return p==T.h||p>=N?6:7;}
 nv=V;return 0;}
int main(int c,char**v){vector<Base>S;{FILE*f=fopen(v[1],"r");string t;int ch;auto flush=[&]{if(t.empty())return;istringstream is(t);Base b;string w;is>>b.n;for(int i=0;i<b.n;i++){is>>w;V4 h;sscanf(w.c_str(),"%lf,%lf,%lf,%lf",&h[0],&h[1],&h[2],&h[3]);double m=sqrt(dt(&h[0],&h[0]));for(auto&x:h)x/=m;b.H.push_back(h);}is>>w;b.in.assign(1u<<b.n,0);U q;while(is>>q)b.in[q]=1;S.push_back(b);t.clear();};while((ch=fgetc(f))!=EOF){if(ch=='\n')flush();else t+=ch;}flush();}
 mt19937_64 g(atoll(v[2]));double TL=atof(v[3]);int NV=c>4?atoi(v[4]):20000,NW=c>5?atoi(v[5]):3000,ob=c>6?atoi(v[6]):-1,oh=c>7?atoi(v[7]):-1;uniform_real_distribution<double>ud(0,1);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};long ck=0,hit=0,rounds=0;map<int,long>fail;map<string,long>H;long nl=0,types=0;
 while(el()<TL){int bi=ob>=0?ob:g()%S.size();Base&B=S[bi];int n=B.n,h=oh>=0?oh:g()%n;const V4&hh=B.H[h];rounds++;
  // points of the arrangement on h
  vector<V3>P;vector<array<int,2>>K;vector<vector<int>>on(n);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(i!=h&&j!=h){const V4&a=hh,&b=B.H[i],&d=B.H[j];V3 bc=cr(b,d),ca=cr(d,a),ab=cr(a,b);double D=dt(&a[0],&bc[0]);if(fabs(D)<1e-10)continue;V3 p;for(int z=0;z<3;z++)p[z]=-(a[3]*bc[z]+b[3]*ca[z]+d[3]*ab[z])/D;on[i].push_back(P.size());on[j].push_back(P.size());P.push_back(p);K.push_back({i,j});}
  // chains on every line: [c] = in|ex, [ab] = edge of the face
  vector<array<int,2>>Cc;vector<vector<array<int,2>>>Ed(n);U wh=1u<<h;for(int k=0;k<n;k++)if(k!=h){V3 d=cr(hh,B.H[k]);auto&o=on[k];sort(o.begin(),o.end(),[&](int x,int y){return dt(&P[x][0],&d[0])<dt(&P[y][0],&d[0]);});auto sg=[&](const V3&p){U q=0;for(int z=0;z<n;z++)if(z!=h&&z!=k&&dt(&B.H[z][0],&p[0])+B.H[z][3]>0)q|=1u<<z;return q;};int s=-1,pt=0;for(size_t e=0;e+1<=o.size();e++){int ty=0;if(e+1<o.size()){V3 m;for(int z=0;z<3;z++)m[z]=(P[o[e]][z]+P[o[e+1]][z])/2;U q=sg(m);int A=B.in[q]+2*B.in[q|wh],C=B.in[q|1u<<k]+2*B.in[q|1u<<k|wh];if(A!=C)ty=(A==0&&C==3)||(A==3&&C==0)?1:2;}if(ty!=pt){if(pt==1)Cc.push_back({s,o[e]});if(pt==2)Ed[k].push_back({s,o[e]});s=o[e];pt=ty;}}}
  // which side is solid at the face: below = the side where the cell under the face is solid
  int np=P.size();struct L{V4 u;vector<char>s;};vector<L>V;set<vector<char>>seen;
  auto rnd=[&](V4&u){V3 a[2];for(auto&x:a){V3 p=P[g()%np],q=P[g()%np];double t=ud(g)*1.4-.2;for(int z=0;z<3;z++)x[z]=p[z]+t*(q[z]-p[z]);}V4 d={a[1][0]-a[0][0],a[1][1]-a[0][1],a[1][2]-a[0][2],0};V3 w=cr(hh,d);double l=sqrt(dt(&w[0],&w[0]));if(l<1e-9)return false;for(int z=0;z<3;z++)u[z]=w[z]/l;u[3]=-dt(&w[0],&a[0][0])/l;if(g()&1)for(auto&x:u)x=-x;return true;};
  for(int i=0;i<NV;i++){V4 u;if(!rnd(u))continue;nl++;vector<char>s(np);double mg=1e9;for(int z=0;z<np;z++){double x=dt(&u[0],&P[z][0])+u[3];s[z]=x>0;mg=min(mg,fabs(x));}if(mg<1e-4)continue;bool ok=true;for(auto&x:Cc)if(s[x[0]]&&s[x[1]]){ok=false;break;}if(!ok)continue;for(int k=0;k<n&&ok;k++)if(k!=h){bool z=false;for(auto&x:Ed[k])z|=s[x[0]]||s[x[1]];ok=z;}if(!ok||!seen.insert(s).second)continue;V.push_back({u,s});types++;}
  // orientation of the layers: the solid must be on the negative side of h at its face
  double sg=1;{bool neg=false,pos=false;for(int k=0;k<n;k++)if(k!=h)for(auto&x:Ed[k]){V3 m;for(int z=0;z<3;z++)m[z]=P[x[0]][z]*.501+P[x[1]][z]*.499;U q=0;for(int z=0;z<n;z++)if(z!=h&&z!=k&&dt(&B.H[z][0],&m[0])+B.H[z][3]>0)q|=1u<<z;for(U y:{0u,1u<<k}){int a=B.in[q|y]+2*B.in[q|y|wh];if(a==1)neg=true;if(a==2)pos=true;}}if(neg&&pos)continue;sg=neg?1:-1;}
  Base F=B;if(sg<0){for(auto&x:F.H[h])x=-x;for(U q=0;q<F.in.size();q++)F.in[q]=B.in[q^wh];}
  for(auto&a:V){if(el()>TL)break;for(int i=0;i<NW;i++){V4 w;if(!rnd(w))continue;bool ok=true;vector<char>s(np);for(int z=0;z<np;z++)s[z]=dt(&w[0],&P[z][0])+w[3]>0;for(int k=0;k<n&&ok;k++)if(k!=h){bool z=false;for(auto&x:Ed[k])z|=(a.s[x[0]]&&s[x[0]])||(a.s[x[1]]&&s[x[1]])||(a.s[x[0]]&&s[x[1]])||(a.s[x[1]]&&s[x[0]]);ok=z;}if(!ok)continue;Tr T;T.B=&F;T.h=h;T.n=n+2;T.H=F.H;double eta=1e-4,del=1e-3;V4 h1=F.H[h],h2=h1;for(int z=0;z<4;z++){h1[z]+=eta*a.u[z];h2[z]+=eta*del*w[z];}T.H.push_back(h2);T.H.push_back(F.H[h]);T.H[h]=h1;int nv=0,r=check(T,nv);ck++;if(r){fail[r]++;continue;}hit++;char b[60];sprintf(b,"base%d h%d V%d",bi,h,nv);if(H[b]++<3){printf("%d",T.n);for(auto&x:T.H)printf(" %.17g,%.17g,%.17g,%.17g",x[0],x[1],x[2],x[3]);printf(" cells");for(U q=0;q<(1u<<T.n);q++)if(T.on(q))printf(" %u",q);printf(" # %s\n",b);fflush(stdout);}}}
 }
 fprintf(stderr,"%s: bases %zu, rounds %ld, lines v tried %ld, passing types %ld, pairs checked %ld, solids %ld, %.0f s; fail codes",v[1],S.size(),rounds,nl,types,ck,hit,el());for(auto&x:fail)fprintf(stderr," %d:%ld",x.first,x.second);for(auto&x:H)fprintf(stderr," [%s]:%ld",x.first.c_str(),x.second);fprintf(stderr,"\n");}
