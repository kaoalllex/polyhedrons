// The corner problem C(m, w) of PLAN.md: m lines x + d*t + r*z + e = 0, w walls t = T_j, a fixed grid pattern for z -> infinity.
// usage: corner m w PATTERN VERSION SYM SECONDS SEED [MAXTYPES]
//   PATTERN  frame, or m-1 rows (strips by slope) of w-1 characters '#' or '.', separated by '/'
//   VERSION  0: rule 5 dropped; 1: first and last line touch every inner wall; 2: first and last wall touch every inner line
//            3: D2 gluing, line i meets wall j or line j meets wall i; 4: S4 gluing, line i meets wall j or line j meets wall m-1-i (both need SYM 2)
//   SYM      0: none; 1: half-turn (needs even m and w); 2: half-turn and walls proportional to the slopes (m = w)
//   CONC     (environment) all lines pass near one point: e scaled by this factor
#include "corner.hpp"
#include <set>
static bool loose=false; // LOOSE: a line face may join several top strips in one component
int main(int argc,char**argv){initVCL();int m=atoi(argv[1]),w=atoi(argv[2]);string pat=argv[3];int ver=atoi(argv[4]),sym=atoi(argv[5]);double T=atof(argv[6]);int seed=atoi(argv[7]);long maxt=argc>8?atol(argv[8]):1L<<60;double conc=getenv("CONC")?atof(getenv("CONC")):1;
 vector<string>P;if(pat=="frame"){for(int i=0;i<m-1;i++){string s;for(int j=0;j<w-1;j++)s+=i%2==0||j%2==0?'#':'.';P.push_back(s);}}else{string s;for(char c:pat+"/")if(c=='/'){P.push_back(s);s="";}else s+=c;}
 if((int)P.size()!=m-1||(int)P[0].size()!=w-1){puts("bad pattern");return 2;}
 mt19937_64 rng(seed*7919ull+11);uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 set<int>drop;if(getenv("DROP")){string s=getenv("DROP");if(s=="all"){for(int i=0;i<m*m;i++)drop.insert(i);}else for(size_t i=0;i+1<s.size();i+=3){int a=s[i]-'1',b=s[i+1]-'1';drop.insert(a*m+b);if(sym)drop.insert((m-1-b)*m+m-1-a);}} // DROP="12,35": pairs of lines that need not meet
 if(getenv("LOOSE"))loose=true;
 int n=m+w;long samples=0,dup=0,deg=0,tot[3]={};unordered_set<unsigned long long>seen;double ts=0,first=-1;char fn[200];snprintf(fn,200,"hit_%d_%d_%s_v%d_s%d_%d.txt",m,w,pat=="frame"?"frame":"pat",ver,sym,seed);FILE*fo=nullptr;
 vector<pair<vector<int>,vector<int>>>tie;if(sym){vector<int>p(n);for(int i=0;i<m;i++)p[i]=m-1-i;for(int j=0;j<w;j++)p[m+j]=m+w-1-j;tie.push_back({p,vector<int>(n,0)});}
 while(el()<T&&samples-dup<maxt){samples++;vector<double>r(m),t(w),d(m),e(m);
  auto grid=[&](vector<double>&v){int k=v.size();for(auto&x:v)x=G(rng);if(sym)for(int i=0;i<k/2;i++)v[k-1-i]=-v[i];sort(v.begin(),v.end());};grid(r);if(sym==2)t=r;else grid(t);double tsc=getenv("TSC")?atof(getenv("TSC")):pow(10.,U(rng)*1.5-.5);for(auto&x:t)x*=tsc;
  for(int i=0;i<m;i++){d[i]=G(rng);e[i]=G(rng)*conc;}if(sym)for(int i=0;i<m/2;i++){d[m-1-i]=d[i];e[m-1-i]=-e[i];} // x -> -x, t -> -t, r -> -r
  vector<V4>A;for(int i=0;i<m;i++)A.push_back({1,d[i],r[i],e[i]});for(int j=0;j<w;j++)A.push_back({0,1,0,-t[j]});
  if(sym)for(int i=0;i<m/2;i++){for(double&x:A[m-1-i])x=-x;A[m-1-i][2]*=-1;A[m-1-i][2]*=1;}
  // the half-turn maps the point (x,t,z) to (-x,-t,z): a plane (1,d,r,e) goes to (-1,-d,r,e)
  if(sym)for(int i=0;i<m/2;i++)A[m-1-i]={-1,-d[i],r[i],e[i]};if(sym)for(int j=0;j<w/2;j++)A[m+w-1-j]={0,-1,0,-t[j]};
  Crn I;I.H=A;I.NA=m;I.strictLines=!loose;unordered_map<U32,int>top;
  auto rr=[&](int i){return sym&&i>=(m+1)/2?-r[m-1-i]:r[i];};
  for(int i=0;i+1<m;i++){double q=(rr(i)+rr(i+1))/2;for(int j=0;j+1<w;j++){double y=(t[j]+t[j+1])/2;U32 z=0;for(int a=0;a<n;a++){double v=a<m?-q*A[a][0]+A[a][2]:A[a][1]*y+A[a][3];if(v>0)z|=1u<<a;}I.open.insert(z);top[z]=P[i][j]=='#';}}
  if(!I.build([&](U32 q){auto f=top.find(q);return f==top.end()?-1:f->second;},[&](int a,int b){if(b<m)return !drop.count(a*m+b);if(a>=m)return false;b-=m;if(ver==1)return (a==0||a==m-1)&&b>0&&b<w-1;if(ver==2)return (b==0||b==w-1)&&a>0&&a<m-1;return false;},1e-9,sym?&tie:nullptr)){deg++;continue;}
  if(ver>=3)for(int i=0;i<m;i++)for(int j=0;j<m;j++){int k=j,l=ver==3?i:m-1-i;for(int x:I.pairEdges[i*n+m+j])I.S->add(x);for(int x:I.pairEdges[k*n+m+l])I.S->add(x);I.S->add(0);}
  unsigned long long hh=1469598103934665603ull;for(auto&v:I.V){hh=(hh^v.b)*1099511628211ull;hh^=hh>>29;}if(!seen.insert(hh).second){dup++;continue;}
  double t2=el();vector<U32>out;int z=I.solve(20000,out);ts+=el()-t2;z=z==10?0:z==20?1:2;tot[z]++;
  if(z==0){if(first<0)first=el();if(!fo)fo=fopen(fn,"w");fprintf(fo,"%d %d",m,w);for(auto&h:A)fprintf(fo," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(fo," cells");for(U32 q:out)fprintf(fo," %u",q);fprintf(fo,"\n");fflush(fo);}}
 long dn=tot[0]+tot[1]+tot[2];printf("C(%d,%d) %s v%d sym%d s%d: samples %ld types %ld dup %ld degenerate %ld | SAT %ld UNSAT %ld limit %ld in %.0f s, first at %.1f s, solve %.2f ms\n",m,w,pat.c_str(),ver,sym,seed,samples,dn,dup,deg,tot[0],tot[1],tot[2],el(),first,1e3*ts/max(1l,dn));}
