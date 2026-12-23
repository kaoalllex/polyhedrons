// Which limit seeds give different types of m planes (with the plane at infinity) up to relabelling of planes with equal bundle size?  usage: limits K0,K1,... NSEEDS
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <map>
#include <string>
using namespace std;typedef array<double,4> V4;
static double det3(const V4&a,const V4&b,const V4&c,int x,int y,int z){return a[x]*(b[y]*c[z]-b[z]*c[y])-a[y]*(b[x]*c[z]-b[z]*c[x])+a[z]*(b[x]*c[y]-b[y]*c[x]);}
static double det4(const V4&a,const V4&b,const V4&c,const V4&d){return -a[3]*0+ (d[0]*-det3(a,b,c,1,2,3)+d[1]*det3(a,b,c,0,2,3)-d[2]*det3(a,b,c,0,1,3)+d[3]*det3(a,b,c,0,1,2));}
int main(int c,char**v){vector<int>K;{string s=v[1];size_t i=0;while(i<=s.size()){size_t j=s.find(',',i);if(j==string::npos)j=s.size();K.push_back(atoi(s.substr(i,j-i).c_str()));i=j+1;}}int m=K.size(),n=atoi(v[2]);
 vector<vector<int>>P;{vector<int>p(m);for(int i=0;i<m;i++)p[i]=i;do{bool ok=true;for(int i=0;i<m;i++)if(K[i]!=K[p[i]])ok=false;if(ok)P.push_back(p);}while(next_permutation(p.begin(),p.end()));}
 map<vector<char>,pair<int,long>>cls;
 for(int seed=1;seed<=n;seed++){mt19937_64 g(seed);normal_distribution<double>nd;vector<V4>H(m+1);for(int b=0;b<m;b++)for(auto&z:H[b])z=nd(g);H[m]={0,0,0,1};int E=m+1;
  vector<char>sg(E*E*E*E,0);for(int a=0;a<E;a++)for(int b=0;b<E;b++)for(int d=0;d<E;d++)for(int e=0;e<E;e++)if(a!=b&&a!=d&&a!=e&&b!=d&&b!=e&&d!=e)sg[((a*E+b)*E+d)*E+e]=det4(H[a],H[b],H[d],H[e])>0?1:-1;
  vector<char>best;for(auto&p0:P){vector<int>p=p0;p.push_back(m);auto S=[&](int a,int b,int d,int e){return sg[((p[a]*E+p[b])*E+p[d])*E+p[e]];};
   // normalise the signs of the planes: make S(0,1,2,e), S(0,1,3,2).. positive one by one through a spanning tree
   vector<int>r(E,1);for(int e=3;e<E;e++)r[e]=S(0,1,2,e);  // S'(0,1,2,e)=+ with r0 r1 r2 absorbed
   // remaining freedom: r0,r1,r2 and the total sign; try all 16
   for(int f=0;f<16;f++){vector<int>q=r;for(int i=0;i<3;i++)if(f>>i&1)q[i]=-q[i];int t=f>>3&1?-1:1;vector<char>k;for(int a=0;a<E;a++)for(int b=a+1;b<E;b++)for(int d=b+1;d<E;d++)for(int e=d+1;e<E;e++)k.push_back(t*q[a]*q[b]*q[d]*q[e]*S(a,b,d,e));
    // also the free common sign of planes 3.. relative to 0,1,2
    vector<char>k2;int i=0;for(int a=0;a<E;a++)for(int b=a+1;b<E;b++)for(int d=b+1;d<E;d++)for(int e=d+1;e<E;e++,i++){int cnt=(a>2)+(b>2)+(d>2)+(e>2);k2.push_back(cnt&1?-k[i]:k[i]);}
    if(best.empty()||k<best)best=k;if(k2<best)best=k2;}}
  auto&x=cls[best];if(!x.second)x.first=seed;x.second++;}
 fprintf(stderr,"%s: %zu classes in %d seeds\n",v[1],cls.size(),n);vector<pair<long,int>>o;for(auto&x:cls)o.push_back({x.second.second,x.second.first});sort(o.rbegin(),o.rend());for(auto&x:o)printf("%d:%ld ",x.second,x.first);printf("\n");}
