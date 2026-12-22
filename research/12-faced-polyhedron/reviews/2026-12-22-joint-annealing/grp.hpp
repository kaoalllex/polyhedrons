// Symmetry groups, plane orbits and small helpers for the joint annealing engine (up to MX planes).
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <cstring>
#include <vector>
#include <array>
#include <string>
#include <random>
#include <algorithm>
#include <chrono>
#include <map>
#include <unordered_set>
using namespace std;typedef array<double,4> V4;typedef uint32_t U32;typedef uint64_t u64;typedef unsigned __int128 u128;typedef uint16_t u16;typedef uint8_t u8;typedef array<double,9> M3;
static const int MX=32;/* most planes */
static inline int ctzb(u64 x){return __builtin_ctzll(x);}static inline int ctzb(u128 x){u64 l=(u64)x;return l?__builtin_ctzll(l):64+__builtin_ctzll((u64)(x>>64));}
#ifdef WIDE
typedef unsigned _BitInt(WIDE) wide;static inline int ctzb(wide x){int k=0;for(;;){u64 l=(u64)x;if(l)return k+__builtin_ctzll(l);x>>=64;k+=64;}}static inline int popb(wide x){int k=0;for(int i=0;i<WIDE;i+=64){k+=__builtin_popcountll((u64)x);x>>=64;}return k;}
#endif
static inline int popb(u64 x){return __builtin_popcountll(x);}static inline int popb(u128 x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));}
struct Rng{u64 s[2];Rng(u64 a){s[0]=a*0x9E3779B97F4A7C15ull+1;s[1]=a^0xD1B54A32D192ED03ull;for(int i=0;i<20;i++)next();}inline u64 next(){u64 a=s[0],b=s[1];u64 r=a+b;b^=a;s[0]=(a<<55|a>>9)^b^(b<<14);s[1]=b<<36|b>>28;return r;}inline double u(){return (next()>>11)*0x1p-53;}inline U32 below(U32 n){return (U32)(((next()>>32)*(u64)n)>>32);}double g(){static thread_local double sp;static thread_local bool has=false;if(has){has=false;return sp;}double x,y,r;do{x=2*u()-1;y=2*u()-1;r=x*x+y*y;}while(r>=1||r==0);double f=sqrt(-2*log(r)/r);sp=y*f;has=true;return x*f;}};
static bool badv[256];
static void initT(){auto conn=[](int s){if(!s)return true;int seen=s&-s;for(;;){int nx=seen;for(int i=0;i<8;i++)if(seen>>i&1)for(int k=0;k<3;k++)if(s>>(i^(1<<k))&1)nx|=1<<(i^(1<<k));if(nx==seen)break;seen=nx;}return seen==s;};for(int m=0;m<256;m++){bool ok=conn(m)&&conn(255^m);for(int ax=0;ax<3;ax++){int o[2],c=0;for(int k=0;k<3;k++)if(k!=ax)o[c++]=k;int a[4];for(int q=0;q<4;q++){int v=(q&1?1<<o[0]:0)|(q&2?1<<o[1]:0);a[q]=(m>>v&1)^(m>>(v|1<<ax)&1);}if(a[0]==a[3]&&a[1]==a[2]&&a[0]!=a[1])ok=false;}badv[m]=!ok;}badv[0]=badv[255]=false;}
// ---------- groups
static M3 mulm(const M3&A,const M3&B){M3 C;for(int i=0;i<3;i++)for(int j=0;j<3;j++){C[i*3+j]=0;for(int k=0;k<3;k++)C[i*3+j]+=A[i*3+k]*B[k*3+j];}return C;}
static bool samem(const M3&A,const M3&B){double d=0;for(int i=0;i<9;i++)d+=fabs(A[i]-B[i]);return d<1e-6;}
static vector<M3> genm(vector<M3>g){vector<M3>q={M3{1,0,0,0,1,0,0,0,1}};for(size_t i=0;i<q.size();i++)for(auto&x:g){M3 y=mulm(x,q[i]);bool f=false;for(auto&z:q)if(samem(y,z))f=true;if(!f)q.push_back(y);if(q.size()>200)exit(3);}return q;}
static M3 rotz(double a,double s){double c=cos(a),d=sin(a);return M3{c,-d,0,d,c,0,0,0,s};}
struct Orb{vector<int>stab;};
struct Group{string name;vector<M3>g;};
static Group mkgroup(const string&n){const double P=M_PI;M3 cx={1,0,0,0,-1,0,0,0,-1},mx={-1,0,0,0,1,0,0,0,1},mz={1,0,0,0,1,0,0,0,-1},cyc={0,0,1,1,0,0,0,1,0},c2z=rotz(P,1),md={0,1,0,1,0,0,0,0,1};Group G;G.name=n;auto num=[&](size_t p){return atoi(n.c_str()+p);};
 if(n=="Cs")G.g=genm({mz});else if(n=="T")G.g=genm({c2z,cyc});else if(n=="Td")G.g=genm({c2z,cyc,md});else if(n=="O")G.g=genm({rotz(P/2,1),cyc});
 else if(n[0]=='S')G.g=genm({rotz(2*P/num(1),-1)});
 else if(n[0]=='C'||n[0]=='D'){int k=num(1);char last=n.back();vector<M3>g={rotz(2*P/k,1)};if(n[0]=='D')g.push_back(cx);if(last=='v')g.push_back(mx);if(last=='h')g.push_back(mz);if(last=='d'){double a=P/(2*k);/* mirror containing z and bisecting the C2 axes */double t=a;g.push_back(M3{cos(2*t),sin(2*t),0,sin(2*t),-cos(2*t),0,0,0,1});}G.g=genm(g);}
 else{fprintf(stderr,"group %s?\n",n.c_str());exit(1);}return G;}
// orbit letters: g generic; i normal along z; h normal along x (C2 axis x or mirror y..); m normal in the mirror plane given by the first reflection; t normal along (1,1,1)
static M3 projector(const Group&G,char c){vector<M3>S;double d[3];if(c=='g')return M3{1,0,0,0,1,0,0,0,1};if(c=='i'){d[0]=d[1]=0;d[2]=1;}else if(c=='h'){d[0]=1;d[1]=d[2]=0;}else if(c=='t'){d[0]=d[1]=d[2]=1;}
 if(c=='m'||c=='n'){int w=c=='m'?0:1;for(auto&M:G.g){double det=M[0]*(M[4]*M[8]-M[5]*M[7])-M[1]*(M[3]*M[8]-M[5]*M[6])+M[2]*(M[3]*M[7]-M[4]*M[6]);double tr=M[0]+M[4]+M[8];if(det<0&&fabs(tr-1)<1e-6){if(w--==0){M3 P;for(int i=0;i<9;i++)P[i]=(M[i]+(i%4==0?1:0))/2;return P;}}}fprintf(stderr,"no mirror\n");exit(1);}
 double l=d[0]*d[0]+d[1]*d[1]+d[2]*d[2];M3 P;for(int i=0;i<3;i++)for(int j=0;j<3;j++)P[i*3+j]=d[i]*d[j]/l;return P;}
struct Tab{
 int N,g;Group G;vector<char>ot;vector<M3>proj;vector<int>ost,osz;vector<vector<int>>coset,perm;vector<int>reps;int R;vector<array<vector<U32>,4>>im;U32 par[MX][MX];
 bool init(const string&grp,const string&orbs){G=mkgroup(grp);g=G.g.size();ot.clear();for(char c:orbs)if(c!=',')ot.push_back(c);N=0;for(char c:ot){M3 P=projector(G,c);proj.push_back(P);// stabilizer of a random plane of this type
   double r[3]={.3217,.5511,.7713},n[3];for(int a=0;a<3;a++)n[a]=P[a*3]*r[0]+P[a*3+1]*r[1]+P[a*3+2]*r[2];vector<array<double,3>>im_;vector<int>cs;for(int k=0;k<g;k++){auto&M=G.g[k];array<double,3>y={M[0]*n[0]+M[1]*n[1]+M[2]*n[2],M[3]*n[0]+M[4]*n[1]+M[5]*n[2],M[6]*n[0]+M[7]*n[1]+M[8]*n[2]};bool f=false;for(auto&z:im_){if(fabs(z[0]-y[0])+fabs(z[1]-y[1])+fabs(z[2]-y[2])<1e-7)f=true;if(fabs(z[0]+y[0])+fabs(z[1]+y[1])+fabs(z[2]+y[2])<1e-7){fprintf(stderr,"parallel planes in orbit %c\n",c);return false;}}if(!f){im_.push_back(y);cs.push_back(k);}}
   ost.push_back(N);osz.push_back(cs.size());coset.push_back(cs);reps.push_back(N);N+=cs.size();}
  R=reps.size();if(N>MX){fprintf(stderr,"N=%d\n",N);return false;}
  // permutations: use generic distinct offsets
  perm.assign(g,vector<int>(N));vector<V4>gen;Rng r(5);for(size_t o=0;o<ot.size();o++){V4 h;for(int k=0;k<4;k++)h[k]=r.g();gen.push_back(norm(h,o));}vector<V4>H;expand(gen,H);for(int a=0;a<g;a++)for(int i=0;i<N;i++){auto&M=G.g[a];auto&h=H[i];double y[4]={M[0]*h[0]+M[1]*h[1]+M[2]*h[2],M[3]*h[0]+M[4]*h[1]+M[5]*h[2],M[6]*h[0]+M[7]*h[1]+M[8]*h[2],h[3]};int f=-1;for(int j=0;j<N;j++)if(fabs(H[j][0]-y[0])+fabs(H[j][1]-y[1])+fabs(H[j][2]-y[2])+fabs(H[j][3]-y[3])<1e-7)f=j;if(f<0){fprintf(stderr,"perm?\n");return false;}perm[a][i]=f;}
  // triples whose vertex is always at infinity, and forced concurrences of four planes
  memset(par,0,sizeof par);for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++)if(i!=j&&j!=k&&i!=k){auto&a=H[i],&b=H[j],&c=H[k];double D=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);if(fabs(D)<1e-9)par[i][j]|=1u<<k;}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++)for(int l=k+1;l<N;l++){double M[4][4];int q[4]={i,j,k,l};for(int r_=0;r_<4;r_++)for(int c=0;c<4;c++)M[r_][c]=H[q[r_]][c];double det=1;for(int c=0;c<4;c++){int p=c;for(int r_=c+1;r_<4;r_++)if(fabs(M[r_][c])>fabs(M[p][c]))p=r_;if(p!=c)for(int z=0;z<4;z++)swap(M[p][z],M[c][z]);det*=M[c][c];if(fabs(M[c][c])<1e-12){det=0;break;}for(int r_=c+1;r_<4;r_++){double f=M[r_][c]/M[c][c];for(int z=c;z<4;z++)M[r_][z]-=f*M[c][z];}}if(fabs(det)<1e-9){fprintf(stderr,"%s %s: forced concurrence of planes %d %d %d %d\n",grp.c_str(),orbs.c_str(),i,j,k,l);return false;}}
  im.resize(g);for(int a=0;a<g;a++)for(int t=0;t<4;t++){im[a][t].assign(256,0);for(int m=0;m<256;m++)for(int b=0;b<8;b++)if(m>>b&1&&b+8*t<N)im[a][t][m]|=1u<<perm[a][b+8*t];}return true;}
 inline U32 image(int a,U32 m)const{auto&t=im[a];return t[0][m&255]|t[1][m>>8&255]|t[2][m>>16&255]|t[3][m>>24];}
 V4 norm(V4 h,int o)const{auto&P=proj[o];double n[3];for(int a=0;a<3;a++)n[a]=P[a*3]*h[0]+P[a*3+1]*h[1]+P[a*3+2]*h[2];double l=sqrt(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]);if(l<1e-9)l=1e-9;return V4{n[0]/l,n[1]/l,n[2]/l,h[3]};}
 void expand(const vector<V4>&gen,vector<V4>&H)const{H.resize(N);int t=0;for(size_t o=0;o<ot.size();o++)for(int k:coset[o]){auto&M=G.g[k];const V4&h=gen[o];H[t++]={M[0]*h[0]+M[1]*h[1]+M[2]*h[2],M[3]*h[0]+M[4]*h[1]+M[5]*h[2],M[6]*h[0]+M[7]*h[1]+M[8]*h[2],h[3]};}}
 V4 rnd(int o,Rng&rng){V4 h;for(int k=0;k<4;k++)h[k]=rng.g();h[3]*=.7;return norm(h,o);}
};
