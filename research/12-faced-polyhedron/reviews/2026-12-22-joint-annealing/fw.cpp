// Flip walk: a random walk through embedded polyhedra with n planar disk faces and fixed genus.
// Moves: small plane motions (an edge that shrinks through zero is flipped) and flips at fixed planes (edge between faces a,b -> edge between c,d).
// Energy = number of face pairs without a common edge.  Every visited state is an embedded polyhedron (float test; records are re-checked exactly).
// usage: fw FILE.lk T_seconds seed temp [scramble steps] [scramble temp]
#include "validity.hpp"
#include <unordered_map>
#include <unordered_set>
typedef unsigned long long u64;
struct W{Solid S;int n;int cnt[32][32];vector<char>tri;int miss;
 inline int tid(int a,int b,int c)const{if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return (a*32+b)*32+c;}
 void count_(){memset(cnt,0,sizeof cnt);tri.assign(32768,0);for(int X=0;X<n;X++){auto&l=S.L[X];int m=l.size();for(int i=0;i<m;i++){cnt[X][l[i]]++;tri[tid(X,l[i],l[(i+1)%m])]=1;}}miss=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)miss+=!cnt[a][b];}
 // flip the edge i of face a; returns false when the new map is not admissible
 bool flipMap(Solid&G,int a,int i,int&b,int&c,int&d)const{auto&la=G.L[a];int m=la.size();if(m<4)return false;b=la[i];c=la[(i+m-1)%m];d=la[(i+1)%m];if(c==d)return false;auto&lb=G.L[b];int k=lb.size();if(k<4)return false;if(tri[tid(a,c,d)]||tri[tid(b,c,d)])return false;int j=-1;for(int z=0;z<k;z++)if(lb[z]==a){int p=lb[(z+k-1)%k],q=lb[(z+1)%k];if((p==c&&q==d)||(p==d&&q==c)){j=z;break;}}if(j<0)return false;
  auto ins=[&](int x,int y){/* put y between the consecutive entries a,b of x */auto&l=G.L[x];int q=l.size();for(int z=0;z<q;z++){int u=l[z],v=l[(z+1)%q];if((u==a&&v==b)||(u==b&&v==a)){l.insert(l.begin()+z+1,y);return true;}}return false;};
  la.erase(la.begin()+i);lb.erase(lb.begin()+j);if(!ins(c,d)||!ins(d,c))return false;return true;}
};
static u64 mix(u64 h){h^=h>>31;h*=0x9E3779B97F4A7C15ull;h^=h>>29;h*=0xBF58476D1CE4E5B9ull;return h^(h>>32);}
static u64 code(const W&w){int n=w.n;vector<u64>c(n),d(n);for(int i=0;i<n;i++)c[i]=w.S.L[i].size();for(int r=0;r<4;r++){for(int i=0;i<n;i++){auto&l=w.S.L[i];int m=l.size();u64 z=0;for(int k=0;k<m;k++){u64 A=c[l[k]],B=c[l[(k+1)%m]];z+=mix(A*B+(A^B)*31+w.cnt[i][l[k]]*7+w.cnt[i][l[(k+1)%m]]*7);}d[i]=mix(z+c[i]*1000003);}c=d;}u64 z=0;for(u64 x:c)z+=mix(x);return z;}
int main(int argc,char**argv){W w;if(!readLk(argv[1],w.S))return 1;double TT=atof(argv[2]);int seed=atoi(argv[3]);double T=atof(argv[4]);long scr=argc>5?atol(argv[5]):0;double Ts=argc>6?atof(argv[6]):3;int n=w.n=w.S.n;mt19937_64 rng(seed*7919ull+1);normal_distribution<double>N(0,1);uniform_real_distribution<double>U(0,1);auto ev=[&](const char*k,double d){return getenv(k)?atof(getenv(k)):d;};const double PF=ev("PF",.5);const long CY=(long)ev("CY",0);
 corners(w.S);if(!prepare(w.S,rng)){printf("no valid start\n");return 1;}w.count_();
 // edge direction signs
 auto signs=[&](const Solid&g,vector<vector<char>>&s){s.resize(n);for(int X=0;X<n;X++){auto&l=g.L[X];int m=l.size();s[X].resize(m);for(int i=0;i<m;i++){const V3&A=g.P[X][(i+m-1)%m],&B=g.P[X][i];const V4&u=g.H[X],&v=g.H[l[i]];V3 d=cr({u[0],u[1],u[2]},{v[0],v[1],v[2]});s[X][i]=(B[0]-A[0])*d[0]+(B[1]-A[1])*d[1]+(B[2]-A[2])*d[2]>0;}}};
 auto whiten=[&](Solid&g){V3 c={0,0,0};int k=0;for(auto&P:g.P)for(auto&p:P){for(int z=0;z<3;z++)c[z]+=p[z];k++;}for(auto&x:c)x/=k;double M[3][3]={};for(auto&P:g.P)for(auto&p:P)for(int a=0;a<3;a++)for(int b=0;b<3;b++)M[a][b]+=(p[a]-c[a])*(p[b]-c[b])/k;/* Cholesky M=KK^t, new x = K^-1 (x-c) /2, so plane h.(2K y + c)+d */double K[3][3]={};for(int i=0;i<3;i++)for(int j=0;j<=i;j++){double s=M[i][j];for(int z=0;z<j;z++)s-=K[i][z]*K[j][z];if(i==j)K[i][i]=sqrt(max(s,1e-30));else K[i][j]=s/K[j][j];}Solid q=g;for(auto&h:q.H){V4 z;z[3]=h[3]+h[0]*c[0]+h[1]*c[1]+h[2]*c[2];for(int j=0;j<3;j++){z[j]=0;for(int i=0;i<3;i++)z[j]+=2*h[i]*K[i][j];}h=z;nrm(h);}if(valid(q))g=q;};
 whiten(w.S);valid(w.S);vector<vector<char>>sg,s2;signs(w.S,sg);long st=0,mv=0,mva=0,fl=0,fla=0,nat=0,nata=0,hits=0;map<int,long>hist;unordered_map<u64,long>types;map<int,int>bestrun;int best=w.miss;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};string fn=string("fw_")+to_string(n)+"_"+argv[3]+".txt";FILE*fo=nullptr;Solid G;W S0=w;long cyc=0,cycles=0,chits=0;bool hot=scr>0;long since=0;int cb=99;
 auto dump=[&]{if(!fo)fo=fopen(fn.c_str(),"w");fprintf(fo,"%d %d",n,w.miss);for(auto&h:w.S.H)fprintf(fo," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(fo," links");for(auto&l:w.S.L){fprintf(fo," ");for(size_t i=0;i<l.size();i++)fprintf(fo,i?",%d":"%d",l[i]);}fprintf(fo,"\n");fflush(fo);};
 double t=T;while(true){if((st&255)==0&&el()>TT)break;st++;since++;if(scr>0){if(hot&&since>scr){hot=false;since=0;}t=hot?Ts:T;}
  if(CY>0&&!hot&&since>CY){/* new cycle */bestrun[cb]++;cycles++;cb=99;hot=true;since=0;}
  if(U(rng)<PF){fl++;int a=rng()%n;int i=rng()%w.S.L[a].size();int b,c,d;b=w.S.L[a][i];int m=w.S.L[a].size();c=w.S.L[a][(i+m-1)%m];d=w.S.L[a][(i+1)%m];int dM=(w.cnt[a][b]==1)-(w.cnt[c][d]==0);if(dM>0&&U(rng)>exp(-dM/t))goto rec;G=w.S;if(!w.flipMap(G,a,i,b,c,d))goto rec;if(!valid(G))goto rec;swap(w.S,G);w.count_();signs(w.S,sg);fla++;}
  else{mv++;G.n=n;G.H=w.S.H;G.L=w.S.L;double s=pow(10.,-.8-3.2*U(rng));int k=rng()%10;if(k<6){int i=rng()%n;for(auto&x:G.H[i])x+=s*N(rng);nrm(G.H[i]);}else if(k<8){for(int r=0;r<2;r++){int i=rng()%n;for(auto&x:G.H[i])x+=s*N(rng);nrm(G.H[i]);}}else for(auto&h:G.H){for(auto&x:h)x+=.3*s*N(rng);nrm(h);}
   if(!corners(G))goto rec;signs(G,s2);int a=-1,i=0,ch=0;for(int X=0;X<n&&ch<3;X++)for(size_t z=0;z<sg[X].size();z++)if(s2[X][z]!=sg[X][z]&&X<G.L[X][z]){ch++;a=X;i=z;}
   if(ch>1)goto rec;bool f=false;if(ch==1){nat++;int b=G.L[a][i],m=G.L[a].size(),c=G.L[a][(i+m-1)%m],d=G.L[a][(i+1)%m];int dM=(w.cnt[a][b]==1)-(w.cnt[c][d]==0);if(dM>0&&U(rng)>exp(-dM/t))goto rec;if(!w.flipMap(G,a,i,b,c,d))goto rec;f=true;}
   {if(!valid(G))goto rec;double mx=0;for(auto&P:G.P)for(auto&v:P)for(int z=0;z<3;z++)mx=max(mx,fabs(v[z]));if(mx>4)goto rec;swap(w.S,G);mva++;if(f){nata++;w.count_();}signs(w.S,sg);if(mva%2000==0){whiten(w.S);valid(w.S);signs(w.S,sg);}}}
  rec:if(!hot){hist[w.miss]++;cb=min(cb,w.miss);if(w.miss<best||w.miss==0){if(w.miss<best)best=w.miss;u64 q=code(w);if(types[q]++==0&&w.miss<=(int)ev("MD",0))dump();if(w.miss==0&&scr>0){hits++;bestrun[0]++;cycles++;cb=99;hot=true;since=0;}}}
 }
 printf("%s n=%d s%d temp %g: steps %ld (%.0f/s) moves acc %.3f flips acc %.4f natural %ld acc %.3f | best %d | time at missing:",argv[1],n,seed,T,st,st/el(),mva/(double)max(1l,mv),fla/(double)max(1l,fl),nat,nata/(double)max(1l,nat),best);long tot=0;for(auto&x:hist)tot+=x.second;int kk=0;for(auto&x:hist)if(kk++<7)printf(" %d:%.3f",x.first,x.second/(double)tot);printf(" | types at 0: %d",(int)types.size());if(scr>0){printf(" | cycles %ld hits %ld best per cycle:",cycles,hits);for(auto&x:bestrun)printf(" %d:%d",x.first,x.second);}printf("\n");}
