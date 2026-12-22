// Cells of a fixed simple arrangement with the group D2 (planes 4j..4j+3 are images: plane p goes to p ^ a): simulated annealing for one solid whose every
// plane carries one disk, every two planes share an edge and every vertex has three faces.  Up to 64 planes; all geometry comes in as signs (cells.py).
// usage: cells SIGNS SEED SECONDS STEPS THOT TCOLD [START]     START: file with cell masks.   prints "SOLID mask mask ..." and a summary
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cstdint>
#include <vector>
#include <unordered_map>
#include <map>
#include <array>
#include <algorithm>
#include <chrono>
#include <string>
using namespace std; typedef uint64_t u64; typedef uint8_t u8;
const int W=9; typedef array<u64,W> Bs;
struct Rng{u64 s;u64 n(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}double u(){return (n()>>11)*0x1p-53;}int b(int k){return n()%k;}};
int N,R; u64 img(u64 m,int a){u64 r=0;static const u64 L=0x1111111111111111ull;for(int b=0;b<4;b++)r|=((m>>b)&L)<<(b^a);return r;}
struct Facet{vector<int> e,c;bool out=false;};              // edge neighbours in cyclic order, corner neighbours c[i] between e[i] and e[i+1]
struct Orb{vector<pair<int,int>> fa;vector<pair<int,u8>> ve;vector<int> nbr;u64 rep;};
vector<vector<Facet>> F; vector<vector<Bs>> nbs; vector<Orb> O; vector<array<int,3>> vp; int nPair;
u8 badp[256],crp[256][3];
void patterns(){for(int p=0;p<256;p++){int bad=0,tot=0;for(int z=0;z<3;z++){int o1=1<<((z+1)%3),o2=1<<((z+2)%3),c=0;for(int s=0;s<2;s++){int b=s?1<<z:0;int q=(p>>b&1)|(p>>(b|o1)&1)<<1|(p>>(b|o1|o2)&1)<<2|(p>>(b|o2)&1)<<3;int k=__builtin_popcount(q);if(k==1||k==3)c++;if(q==5||q==10)bad=1;}crp[p][z]=c;tot+=c;}
  int sol=0,comp[2]={0,0};for(int s=0;s<2;s++){int left=s?p:(~p&255);while(left){comp[s]++;int fr=left&-left;left^=fr;while(fr){int i=__builtin_ctz(fr);fr&=fr-1;for(int z=0;z<3;z++){int j=1<<(i^(1<<z));if(left&j){left^=j;fr|=j;}}}}}(void)sol;
  if(p!=0&&p!=255&&(comp[0]!=1||comp[1]!=1))bad=1;if(tot!=0&&tot!=2&&tot!=3)bad=1;badp[p]=bad;}}
struct St{vector<u8> f;vector<Bs> A;vector<int> cnt,comps,holes;vector<u8> pat;int bad=0,miss=0;double e=0;};
inline bool in(const Bs&A,int i){return A[i>>6]>>(i&63)&1;}
// components (edges) of A that meet the listed facets, without facet x
int distinct(int r,const Bs&A,int x,const int*q,int n){Bs X=A;X[x>>6]&=~(1ull<<(x&63));int c=0;Bs seen{};for(int t=0;t<n;t++){if(in(seen,q[t]))continue;c++;Bs vis{},fr{};vis[q[t]>>6]|=1ull<<(q[t]&63);fr=vis;for(;;){int w=0;while(w<W&&!fr[w])w++;if(w==W)break;int i=w*64+__builtin_ctzll(fr[w]);fr[w]&=fr[w]-1;const Bs&nb=nbs[r][i];for(int z=0;z<W;z++){u64 m=nb[z]&X[z]&~vis[z];vis[z]|=m;fr[z]|=m;}
   if(t==n-1)continue;bool all=true;for(int y=t+1;y<n;y++)all&=in(vis,q[y])||in(seen,q[y]);if(all)return c;}for(int z=0;z<W;z++)seen[z]|=vis[z];}return c;}
const double WC=1.6; inline double fe(int c,int h){return c?WC*(c-1+h):3*WC;}
inline void toggle(St&S,int r,int f){Bs&A=S.A[r];const Facet&F_=F[r][f];int m=F_.e.size(),run=0,any=0,q[64],n=0;for(int i=0;i<m;i++)if(in(A,F_.e[i])){any++;int j=i+1<m?i+1:0;if(!(in(A,F_.c[i])&&in(A,F_.e[j]))){run++;}q[n++]=F_.e[i];}
 bool on=in(A,f);int dc,dh;if(any==0){dc=1;dh=0;}else if(run==0){dc=0;dh=-1;}else if(run==1){dc=0;dh=0;}else{int c=distinct(r,A,f,q,n);dc=1-c;dh=run-c;}
 if(on){dc=-dc;dh=-dh;}S.comps[r]+=dc;S.holes[r]+=dh;A[f>>6]^=1ull<<(f&63);}
bool flip(St&S,int o,double thr){const Orb&q=O[o];int b0=S.bad,m0=S.miss;auto ver=[&]{for(auto&x:q.ve){u8 p=S.pat[x.first],n=p^x.second;S.bad+=badp[n]-badp[p];for(int z=0;z<3;z++){int d=crp[n][z]-crp[p][z];if(d){int&c=S.cnt[vp[x.first][z]];S.miss-=!c;c+=d;S.miss+=!c;}}S.pat[x.first]=n;}};ver();double d=S.bad-b0+S.miss-m0,g=0;int last=-1;for(auto&x:q.fa)if(x.first!=last){last=x.first;g+=fe(S.comps[last],S.holes[last]);}
 if(d-g>thr){ver();return false;}double e1=0;for(auto&x:q.fa)toggle(S,x.first,x.second);last=-1;for(auto&x:q.fa)if(x.first!=last){last=x.first;e1+=fe(S.comps[last],S.holes[last]);}d+=e1-g;if(d>thr){for(int i=q.fa.size()-1;i>=0;i--)toggle(S,q.fa[i].first,q.fa[i].second);ver();return false;}S.f[o]^=1;S.e+=d;return true;}
void init(St&S,const vector<u8>&f){int n=O.size();S.f.assign(n,0);S.A.assign(R,Bs{});S.cnt.assign(nPair,0);S.comps.assign(R,0);S.holes.assign(R,0);S.pat.assign(vp.size(),0);S.bad=0;S.miss=nPair;S.e=nPair+3*WC*R;for(int i=0;i<n;i++)if(f[i])flip(S,i,1e18);}
int main(int c,char**v){patterns();FILE*fi=fopen(v[1],"r");if(!fi||fscanf(fi,"%d",&N)!=1)return 1;R=N/4;u64 full=N==64?~0ull:(1ull<<N)-1;struct T{int i,j,k;u64 m;};vector<T> tr;int i,j,k;unsigned long long a,b;char t;unordered_map<u64,int> cell;vector<u64> L;unordered_map<u64,char> inf;vector<unordered_map<u64,char>> outf(64);auto add=[&](u64 m){if(cell.emplace(m,(int)L.size()).second)L.push_back(m);};
 while(fscanf(fi," %c",&t)==1){if(t=='T'){if(fscanf(fi,"%d%d%d%llu",&i,&j,&k,&a)!=4)return 1;tr.push_back({i,j,k,a});}else{if(fscanf(fi,"%d%d%llu%llu",&i,&j,&a,&b)!=4)return 1;for(int o=0;o<4;o++)for(u64 z:{(u64)a,(u64)b}){u64 m=z|(o&1?1ull<<i:0)|(o&2?1ull<<j:0);inf[m]=1;outf[i][m&~(1ull<<i)]=1;outf[j][m&~(1ull<<j)]=1;}}}fclose(fi);
 for(auto&x:tr)for(int o=0;o<8;o++)add(x.m|(o&1?1ull<<x.i:0)|(o&2?1ull<<x.j:0)|(o&4?1ull<<x.k:0));long want=1+N+N*(N-1)/2+(long)N*(N-1)*(N-2)/6;for(auto&x:inf)if(!cell.count(x.first)){printf("unbounded cell without a vertex\n");return 1;}if((long)L.size()!=want){printf("cells %zu, expected %ld\n",L.size(),want);return 1;}
 // facets of the representative planes 4j
 vector<unordered_map<u64,int>> fid(R);F.resize(R);nbs.resize(R);for(int r=0;r<R;r++){int p=4*r;auto&M=fid[r];vector<u64> K;for(u64 m:L)if(!(m>>p&1)&&cell.count(m|1ull<<p)){M[m]=K.size();K.push_back(m);}if((int)K.size()>W*64){printf("too many facets\n");return 1;}F[r].resize(K.size());nbs[r].assign(K.size(),Bs{});vector<vector<pair<int,int>>> co(K.size());
  for(auto&x:tr){int q[3]={x.i,x.j,x.k};for(int z=0;z<3;z++)if(q[z]==p){int s=q[(z+1)%3],u=q[(z+2)%3];for(int o=0;o<4;o++)co[M.at(x.m|(o&1?1ull<<s:0)|(o&2?1ull<<u:0))].push_back({s,u});}}
  for(size_t f=0;f<K.size();f++){auto&G=F[r][f];G.out=outf[p].count(K[f]);for(int q=0;q<N;q++)if(q!=p){auto it=M.find(K[f]^1ull<<q);if(it!=M.end())nbs[r][f][it->second>>6]|=1ull<<(it->second&63);}
   if(G.out)continue;auto C=co[f];int s0=C[0].first,cur=C[0].second;vector<int> ln={s0,cur};C.erase(C.begin());while(!C.empty()){bool ok=false;for(size_t y=0;y<C.size();y++)if(C[y].first==cur||C[y].second==cur){cur=C[y].first==cur?C[y].second:C[y].first;C.erase(C.begin()+y);if(!C.empty())ln.push_back(cur);ok=true;break;}if(!ok){printf("open facet\n");return 1;}}if(cur!=s0){printf("facet not closed\n");return 1;}
   int m=ln.size();for(int y=0;y<m;y++){G.e.push_back(M.at(K[f]^1ull<<ln[y]));G.c.push_back(M.at(K[f]^1ull<<ln[y]^1ull<<ln[(y+1)%m]));}}}
 // orbits of bounded cells, vertices, pairs
 unordered_map<u64,int> orb;for(u64 m:L)if(!inf.count(m)&&!orb.count(m)){int o=O.size();O.push_back({});O[o].rep=m;for(int x=0;x<4;x++)orb[img(m,x)]=o;}
 {vector<map<pair<int,int>,int>> par(O.size());for(auto&x:orb){for(int r=0;r<R;r++){u64 k0=x.first&~(1ull<<(4*r));auto it=fid[r].find(k0);if(it!=fid[r].end())par[x.second][{r,it->second}]^=1;}}for(size_t o=0;o<O.size();o++){for(auto&x:par[o])if(x.second)O[o].fa.push_back(x.first);for(int q=0;q<N;q++){auto it=orb.find(O[o].rep^1ull<<q);if(it!=orb.end()&&it->second!=(int)o)O[o].nbr.push_back(it->second);}}}
 map<u64,int> pid;auto pair_=[&](int x,int y){u64 m=~0ull;for(int z=0;z<4;z++)m=min(m,img(1ull<<x|1ull<<y,z));return pid.emplace(m,(int)pid.size()).first->second;};unordered_map<u64,char> done;
 for(auto&x:tr){u64 m=1ull<<x.i|1ull<<x.j|1ull<<x.k;if(done.count(m))continue;for(int z=0;z<4;z++)done[img(m,z)]=1;int id=vp.size();vp.push_back({pair_(x.j,x.k),pair_(x.i,x.k),pair_(x.i,x.j)});map<int,int> xs;for(int o=0;o<8;o++){u64 q=x.m|(o&1?1ull<<x.i:0)|(o&2?1ull<<x.j:0)|(o&4?1ull<<x.k:0);auto it=orb.find(q);if(it!=orb.end())xs[it->second]^=1<<o;}for(auto&y:xs)if(y.second)O[y.first].ve.push_back({id,(u8)y.second});}nPair=pid.size();
 int seed=atoi(v[2]);double T=atof(v[3]);long steps=atol(v[4]);double Th=atof(v[5]),Tc=atof(v[6]);Rng g{(u64)seed*0x9E3779B97F4A7C15ull+12345};for(int z=0;z<20;z++)g.n();vector<u8> st;if(c>7){st.assign(O.size(),0);FILE*fs=fopen(v[7],"r");unsigned long long q;while(fs&&fscanf(fs,"%llu",&q)==1){auto it=orb.find(q);if(it!=orb.end())st[it->second]=1;}}
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};fprintf(stderr,"planes %d orbits %zu vertices %zu pairs %d\n",N,O.size(),vp.size(),nPair);map<int,int> hist;int runs=0,hits=0;long tot=0;double gb=1e9;
 while(el()<T){vector<u8> f(O.size());if(!st.empty())f=st;else for(auto&x:f)x=g.u()<.35;St S;init(S,f);double best=1e9,Tm=Th;double kf=pow(Tc/Th,1./(steps/256.));bool hit=false;for(long s=0;s<steps;s++){if((s&255)==0){Tm*=kf;if((s&65535)==0&&el()>T)break;}double thr=-Tm*log(g.u()+1e-300);int o=g.b(O.size());if(g.n()&1&&!O[o].nbr.empty()){int o2=O[o].nbr[g.b(O[o].nbr.size())];if(S.f[o2]!=S.f[o]){flip(S,o,thr);}else{double e0=S.e;flip(S,o,1e18);if(!flip(S,o2,thr-(S.e-e0)))flip(S,o,1e18);}}else flip(S,o,thr);tot++;if(S.e<best-1e-9){best=S.e;if(best<gb-1e-6){gb=best;FILE*fb=fopen((string(v[1])+".best"+v[2]).c_str(),"w");for(size_t y=0;y<O.size();y++)if(S.f[y])for(int z=0;z<4;z++)fprintf(fb,"%llu ",(unsigned long long)img(O[y].rep,z));fclose(fb);if(gb<8)fprintf(stderr,"%.0f s lowest %.1f\n",el(),gb);}if(best<1e-6){hit=true;break;}}}
  runs++;hist[(int)lround(best*10)]++;St Z;init(Z,S.f);if(fabs(Z.e-S.e)>1e-6){printf("DRIFT %g %g\n",S.e,Z.e);return 1;}if(hit){hits++;printf("SOLID");map<u64,int> u;for(size_t y=0;y<O.size();y++)if(S.f[y])for(int z=0;z<4;z++)u[img(O[y].rep,z)]=1;for(auto&x:u)printf(" %llu",(unsigned long long)x.first);printf("\n");fflush(stdout);if(getenv("ONE"))break;}}
 printf("runs %d hits %d steps %.3gM (%.0fk/s) lowest:",runs,hits,tot/1e6,tot/1e3/el());int q=0;for(auto&x:hist)if(q++<8)printf(" %.1f:%d",x.first/10.,x.second);printf("\n");}
