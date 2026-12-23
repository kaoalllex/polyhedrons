#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <ctime>
using namespace std;
using V=vector<int>;
using Q=array<int,4>;
CaDiCaL::Solver sat;
int n,r,m,N=1,nclauses=0,lazy=0,skip=-1;
const int W=9;
int fresh(){return ++N;}
vector<V> audit;
bool replay(){return skip==-2||skip==-4;}
void add(V a){
 V b;
 for(int x:a){
  assert(x);
  if(x==1||find(b.begin(),b.end(),-x)!=b.end())return;
  if(x!=-1&&find(b.begin(),b.end(),x)==b.end()) b.push_back(x);
 }
 if(replay())audit.push_back(b);
 for(int x:b)sat.add(x);
 sat.add(0); nclauses++;
}
void eq(int x,int y,int c=1){add({-c,x,-y});add({-c,-x,y});}
int product(int x,int y){
 if(abs(x)==1)return x*y;
 if(abs(y)==1)return x*y;
 if(abs(x)==abs(y))return x==y?1:-1;
 int a=fresh();eq(x,y,a);eq(x,-y,-a);return a;
}
int rot(int i,int p=1){return i>=m*r?i:i/r*r+(i+p)%r;}
int bit(int i){return 1<<i;}
int shiftmask(int t,int p){
 int a=0;
 for(int i=0;i<n;i++)if(t&bit(i))a|=bit(rot(i,p));
 return a;
}
int rep(int t){
 int a=t;
 for(int p=1;p<r;p++)a=min(a,shiftmask(t,p));
 return a;
}
map<int,int> detvar,vertex,up;
map<pair<int,int>,int> occ;
int D(int a,int b,int c,int d=W){
 Q q={a,b,c,d};
 int best=1024,sg=0;
 for(int p=0;p<r;p++){
  int mask=0,s=1;
  for(int i=0;i<4;i++){
   mask|=bit(q[i]);
   for(int j=0;j<i;j++)if(q[j]>q[i])s=-s;
  }
  if(mask<best)best=mask,sg=s;
  else if(mask==best&&s!=sg)return 0;
  for(int &x:q)x=rot(x);
 }
 assert(__builtin_popcount(best)==4);
 if(!detvar.count(best))detvar[best]=fresh();
 return sg*detvar[best];
}
int O(int t,int pos){
 pair<int,int> k={t,pos};
 for(int p=1;p<r;p++)k=min(k,{shiftmask(t,p),shiftmask(pos,p)});
 if(!occ.count(k))occ[k]=fresh();
 return occ[k];
}
int U(int i){return up.at(i/r);}
int vertexof(int t){return vertex.at(rep(t));}
void gp(){
 int end=n+1;
 auto idx=[](int i){return i==n?W:i;};
 for(int i=0;i<end;i++)for(int j=i+1;j<end;j++){
  if(i<n&&j<n&&rep(bit(i)|bit(j))!=(bit(i)|bit(j)))continue;
  if(j==n&&i%r&&i<m*r)continue;
  V a;
  for(int k=0;k<end;k++)if(k!=i&&k!=j)a.push_back(idx(k));
  auto d=[&](int k,int l){return D(idx(i),idx(j),a[k],a[l]);};
  int z=a.size();
  for(int b=0;b<z;b++)for(int c=b+1;c<z;c++)for(int e=c+1;e<z;e++)for(int f=e+1;f<z;f++){
   int u[]={d(b,c),d(b,e),d(b,f)},v[]={d(e,f),-d(c,f),d(c,e)};
   for(int s:{1,-1})for(int mask=0;mask<8;mask++){
    V clause; bool dup=false;
    for(int k=0;k<3;k++){
     if(!u[k]||!v[k]){if(mask&bit(k))dup=true;continue;}
     int g=mask&bit(k)?1:-1;
     clause.push_back(g*u[k]);clause.push_back(g*s*v[k]);
    }
    if(!dup&&!clause.empty())add(clause);
   }
  }
 }
}
void lexmin(V a,V b){
 int prefix=1;
 for(int k=0;k<(int)a.size();k++){
  int x=a[k],y=b[k];
  if(x==y)continue;
  add({-prefix,-x,y});
  if(x==-y)break;
  int p=fresh();
  add({-prefix,x,y,p});add({-prefix,-x,-y,p});
  prefix=p;
 }
}
void symmetry(){
 for(int i=0;i*r<n;i++)up[i]=fresh();
 if(r==2){
  if(n%2)add({U(n-1)});
  else add({U(0),U(n-1)});
  int h[5]={};
  for(int i=0;i<m;i++)if(n%2){
   h[i]=fresh();
   if(i)add({-h[i],h[i-1]});
  }
  for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){
   int a=i*2,b=j*2,x=D(a,a+1,b,b+1);
   if(!i||(i==1&&j==2))add({x});
   eq(D(a,a+1,b),-x);eq(D(a,a+1,b+1),x);
   eq(D(b,b+1,a),x);eq(D(b,b+1,a+1),-x);
   if(n%2){
    eq(D(a,b,n-1),x);eq(D(a,b+1,n-1),-x);
    eq(D(a,a+1,b,n-1),product(h[i],x));
    eq(D(b,b+1,a,n-1),-product(h[j],x));
   }
  }
 }else{
  add({U(0),U(n-1)});
  for(int i=0;i<n;i+=3){
   add({D(i,i+1,i+2)});
   for(int j=0;j<n;j++)if(j/3!=i/3)add({(i<j?-1:1)*D(i,i+1,i+2,j)});
  }
  V a;
  for(int f=0;f<2;f++)for(int j=0;j<3;j++)for(int k=0;k<3;k++){
   auto rename=[&](int i){return rot(i,(i<3?0:i<6?j:k)+(f?i%3:0));};
   V b;
   for(int i:{3,6})for(int l:{0,1})for(int p=0;p<3;p++){
    int u=l?i:0,v=l?0:i;
    b.push_back((f?-1:1)*D(rename(u),rename(u+1),rename(v+p)));
   }
   if(a.empty())a=b;else lexmin(a,b);
  }
 }
}
void local(){
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
  int t=bit(i)|bit(j)|bit(k);
  if(rep(t)!=t||!D(i,j,k))continue;
  vertex[t]=fresh();
  for(int a=t;;a=(a-1)&t){
   V c;
   for(int b=t;;b=(b-1)&t){
    c.push_back((__builtin_popcount(a^b)<2?-1:1)*O(t,b));
    if(!b)break;
   }
   add(c);
   if(!a)break;
  }
  for(int l:{i,j,k})for(int a=t;;a=(a-1)&t){
   if(!(a&bit(l))){
    int x=O(t,a),y=O(t,a|bit(l));
    add({-U(l),x,-y});add({U(l),-x,y});
   }
   if(!a)break;
  }
 }
}
struct Line{
 int i,j;
 V ks;
 int next[10][10]={},edge[10][2]={},lt[10][10]={};
};
vector<Line> lines;
map<int,int> drop;
void line(int i,int j){
 int ij=bit(i)|bit(j);
 if(rep(ij)!=ij)return;
 Line L{};L.i=i;L.j=j;
 V &ks=L.ks;
 for(int k=0;k<n;k++)if(k!=i&&k!=j&&D(i,j,k))ks.push_back(k);
 V starts,ends,vs;
 auto cell=[&](int k,int side,int p){
  bool positive=(side==1);
  int t=ij|bit(k);
  int a=O(t,p|(positive?bit(k):0)),b=O(t,p|(positive?0:bit(k)));
  int d=D(i,j,k);
  if(abs(d)==1)return d>0?a:b;
  int x=fresh();eq(x,a,d);eq(x,b,-d);return x;
 };
 int cells[10][2][4]={};
 for(int k:ks){
  int t=ij|bit(k),v=vertexof(t);
  vs.push_back(v);
  for(int s=0;s<2;s++){
   int e=L.edge[k][s]=fresh();
   int *z=cells[k][s];
   for(int u=0;u<4;u++)z[u]=cell(k,s,(u&1?bit(i):0)|(u&2?bit(j):0));
   for(int mask=0;mask<16;mask++){
    V c={(__builtin_parity(mask)?e:-e)};
    for(int u=0;u<4;u++)c.push_back((mask&bit(u))?-z[u]:z[u]);
    add(c);
   }
  }
  int x=L.edge[k][0],y=L.edge[k][1];
  eq(x,-y,v);eq(x,y,-v);
  int a=fresh(),b=fresh();
  add({-a,-x});add({-a,y});add({-b,x});add({-b,-y});
  add({-v,a,b});
  starts.push_back(a);ends.push_back(b);
 }
 if(skip==-4)fresh();
 if(!replay()&&ij!=skip){
  if(skip==-3){
   int d=fresh();
   for(auto [key,x]:drop)add({-x,-d});
   drop[ij]=d;
   starts.push_back(d);ends.push_back(d);
  }
  add(starts);add(ends);
  for(int x:vs){V a;for(int y:vs)if(x!=y)a.push_back(y);
   if(skip==-3)a.push_back(drop.at(ij));
   if(count(vs.begin(),vs.end(),x)==1)add(a);}
 }
 // On i cross j, the sign of h_l at k is D(i,j,k,l)/D(i,j,k,W).
 for(int k:ks)for(int l:ks)if(k<l){
  int x=product(-D(i,j,k,l),product(D(i,j,k),D(i,j,l)));
  L.lt[k][l]=x;L.lt[l][k]=-x;
 }
 for(int k:ks)for(int l:ks)if(k!=l)L.next[k][l]=fresh();
 for(int k:ks){
  V before,after;
  for(int l:ks)if(l!=k){
   int a=L.next[k][l],x=L.lt[k][l];
   add({-a,x});before.push_back(L.next[l][k]);after.push_back(a);
   for(int u=0;u<4;u++)eq(cells[k][1][u],cells[l][0][u],a);
   eq(L.edge[k][1],L.edge[l][0],a);
   for(int p:ks)if(p!=k&&p!=l){
    eq(L.lt[k][p],L.lt[l][p],a);
    if(k<p&&k<l)add({-x,-L.lt[l][p],L.lt[k][p]});
   }
  }
  for(int l:ks)if(l!=k){
   V a=before,b=after;
   a.push_back(L.lt[k][l]);b.push_back(-L.lt[k][l]);add(a);add(b);
  }
  for(int s=0;s<2;s++)for(int u=0;u<4;u++){
   V c=s?after:before;c.push_back(-cells[k][s][u]);add(c);
  }
 }
 lines.push_back(L);
}
V values;
bool val(int x){return values[abs(x)]*x>0;}
ofstream logcuts;
void cut(const V &a){
 add(a);lazy++;
 if(logcuts.is_open()){
  for(int x:a)logcuts<<x<<" ";
  logcuts<<"0\n";
 }
}
void connected(){
 if(replay())return;
 for(int i=0;i<n;i+=r){
  int rest=bit(n)-1-bit(i),need=0;
  for(int j=0;j<n;j++)if(i!=j&&rep(bit(i)|bit(j))!=skip)need|=bit(j);
  for(int x=rest;x;x=(x-1)&rest){
   int y=rest^x;
   if(x>y||!(need&x)||!(need&y))continue;
   V a;
   if(skip==-3)for(int side:{x,y}){
    set<int> ds;
    for(int j=0;j<n;j++)if(side&bit(j))ds.insert(drop.at(rep(bit(i)|bit(j))));
    if(ds.size()==1)a.push_back(*ds.begin());
   }
   for(int j=0;j<n;j++)if(x&bit(j))for(int k=0;k<n;k++)if(y&bit(k)){
    int t=bit(i)|bit(j)|bit(k);
    if(vertex.count(rep(t)))a.push_back(vertexof(t));
   }
   add(a);
  }
 }
}
int cuts(){
 int old=lazy;
 for(int face=0;face<n;face+=r){
  int parent[512];for(int i=0;i<512;i++)parent[i]=i;
  auto root=[&](int i){while(i!=parent[i])i=parent[i];return i;};
  map<int,V> evidence;
  for(auto &L:lines)for(int p=0;p<r;p++){
   int i=rot(L.i,p),j=rot(L.j,p);
   if(i!=face&&j!=face)continue;
   if(p&&rot(L.i,p)==L.j)continue;
   V a=L.ks;
   sort(a.begin(),a.end(),[&](int x,int y){return x!=y&&val(L.lt[x][y]);});
   int start=0;
   for(int k:a){
    int t=bit(i)|bit(j)|bit(rot(k,p));
    if(val(vertexof(t))){
     if(start){parent[root(t)]=root(start);start=0;}
     else start=t;
    }
    if(start){
     for(int l:a)if(k!=l&&val(L.next[k][l]))evidence[start].push_back(L.next[k][l]);
     evidence[start].push_back(L.edge[k][1]);
    }
   }
   assert(!start);
  }
  map<int,V> groups;
  for(int t=0;t<bit(n);t++)if((t&bit(face))&&vertex.count(rep(t))&&val(vertexof(t)))groups[root(t)].push_back(t);
  if(groups.empty()){
   V a;for(int t=0;t<bit(n);t++)if((t&bit(face))&&vertex.count(rep(t)))a.push_back(vertexof(t));
   cut(a);continue;
  }
  if(groups.size()==1)continue;
  for(auto &[g,ts]:groups){
   V a;
   for(int t:ts){
    a.push_back(-vertexof(t));
    for(int x:evidence[t])a.push_back(-x);
   }
   for(int t=0;t<bit(n);t++)if((t&bit(face))&&vertex.count(rep(t))&&val(vertexof(t))&&root(t)!=g){
    V b=a;b.push_back(-vertexof(t));cut(b);break;
   }
  }
 }
 return lazy-old;
}
void dump(){
 for(auto [key,x]:drop)if(val(x))cerr<<"omitted "<<key<<"\n";
 cout<<"up ";for(int i=0;i<n;i++)cout<<val(U(i));cout<<"\n";
 int count=0;
 for(auto [t,x]:detvar)cout<<"d "<<t<<" "<<val(x)<<"\n";
 for(auto [p,x]:occ)cout<<"o "<<p.first<<" "<<p.second<<" "<<val(x)<<"\n";
 for(int t=0;t<bit(n);t++)if(vertex.count(rep(t))&&val(vertexof(t)))count++;
 cout<<"vertices "<<count<<"\n";
}
int main(int argc,char**argv){
 n=atoi(argv[1]);r=atoi(argv[2]);m=n/r;
 if(argc>3)skip=atoi(argv[3]);
 if(skip==0)skip=-1;
 sat.set("quiet",1);sat.add(1);sat.add(0);
 symmetry();gp();local();
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)line(i,j);
 connected();
 cerr<<N<<" vars "<<nclauses<<" clauses\n";
 for(int i=1;i<=N;i++)sat.freeze(i);
 if(argc>5){
  if(replay()){
   ifstream f(argv[5]);assert(f.good());
   V a;int x;while(f>>x){if(x)a.push_back(x);else{add(a);lazy++;a.clear();}}
   assert(a.empty());
  }else logcuts.open(argv[5]);
 }
 if(argc>4&&string(argv[4])!="-"){
  ifstream f(argv[4]);string s;int a,b,c;
  assert(f.good());
  while(f>>s){
   if(s=="up"){f>>s;for(int i=0;i<n;i++)add({(s[i]=='1'?1:-1)*U(i)});}
   else if(s=="d"){f>>a>>b;add({(b?1:-1)*detvar.at(a)});}
   else if(s=="o"){f>>a>>b>>c;add({(c?1:-1)*occ.at({a,b})});}
   else assert(false);
  }
 }
 for(int it=0;;it++){
  int res=sat.solve();
  cerr<<"result "<<res<<" cpu "<<clock()/1e6<<" conflicts "<<sat.get_statistic_value("conflicts")<<" lazy "<<lazy<<" iter "<<it<<"\n";
  if(res!=10)break;
  values.resize(N+1);for(int i=1;i<=N;i++)values[i]=sat.val(i);
  if(replay()){
   for(auto &c:audit)assert(any_of(c.begin(),c.end(),val));
   cerr<<"verified "<<audit.size()<<" clauses\n";
  }
  if(!cuts()){dump();break;}
  assert(!replay());
 }
}
