// The reviewer's search (../E-261223-10-all-arrangements-of-nine-planes/reviewer/check.cpp) for the whole list of arrangements of nine planes.
// Changes: pairs of planes may be left open and all solutions counted (only for the controls), a solution is kept, the list is read; the search itself is the reviewer's.
// usage: second LIST9 CONTROLS FROM TO SKIP USE      arrangements FROM..TO-1 of the list of planes9.cpp, after USE controls from line SKIP on (in a circle); one line of JSON
#include "arrangements.hpp"
#include <cassert>
#include <chrono>
#include <string>
using Clock=chrono::steady_clock;
struct B {
  u64 w[3]{};
  void set(int i){w[i/64]|=1ull<<(i%64);}
  bool has(int i)const{return w[i/64]>>(i%64)&1;}
  B operator|(B b)const{return {{w[0]|b.w[0],w[1]|b.w[1],w[2]|b.w[2]}};}
  B operator&(B b)const{return {{w[0]&b.w[0],w[1]&b.w[1],w[2]&b.w[2]}};}
  B operator~()const{return {{~w[0],~w[1],~w[2]}};}
  explicit operator bool()const{return w[0]|w[1]|w[2];}
  int first()const{return w[0]?__builtin_ctzll(w[0]):w[1]?64+__builtin_ctzll(w[1]):128+__builtin_ctzll(w[2]);}
};
struct Flag {int q,z;};
long total=0;long calls,leaves;
struct Test {
  int n,m,all,id[512],q[186],wt[186],neg[186],nn,goal;
  vector<Flag> sub[4];
  B pos[9],nonneg[9],nonpos[9],up[186],verts[186],full,points;
  void make(const OM&M){
    mat=&M;n=M.n; all=(1<<n)-1; goal=n==9?-2:n==8?-1:0;fill(need,need+9,all);
    Cells c; c.make(M); m=0;fill(id,id+512,-1);
    for(int t=0;t<=all;t++)if(c.at(t)>=0){
      q[m]=t;id[t]=m;full.set(m);
      for(int k=0;k<n;k++)if(t>>k&1)pos[k].set(m);
      m++;
    }
    // The full sign cubes are precisely the incident chambers of each stratum.
    int nv=0;
    for(int z=1;z<=all;z++){
      int d=__builtin_popcount(z); if(d>3)continue;
      for(int t=0;t<=all;t++)if(!(t&z)&&id[t]>=0){
        int u=z;while(u&&id[t|u]>=0)u=(u-1)&z;
        if(u)continue;
        sub[d].push_back({t,z});
        if(d==3){
          points.set(nv);
          for(int k=0;k<n;k++){
            if((t|z)>>k&1)nonneg[k].set(nv);
            if(!(t>>k&1))nonpos[k].set(nv);
          }
          nv++;
        }
      }
    }
    assert(nv==n*(n-1)*(n-2)/3);
  }
  B down[186],block[186],bad[168],positive;
  int flip;
  struct Segment{int a,b,c,d;};
  Segment line[36][14];
  int linePlanes[36],need[9];bool count=false;vector<int> kept;       // need: planes that a face has to reach; count: go on after a solution
  int nl;
  long viable=0,viableFinite=0;
  struct Corner{B hi,lo;};
  Corner corners[168];
  long nodes=0;
  struct Face{
    int size=0,a[60],b[60],label[60];u64 adj[60];
    B side[2];int other[186];u64 bit[186];
  } face[9];
  void faces(){
    for(int k=0;k<n;k++){
      auto&f=face[k];
      for(auto [t,z]:sub[1])if(z==1<<k){
        int j=f.size++;
        f.a[j]=id[t|z];f.b[j]=id[t];
        f.side[0].set(f.a[j]);f.side[1].set(f.b[j]);
        f.other[f.a[j]]=f.b[j];f.other[f.b[j]]=f.a[j];
        f.bit[f.a[j]]=f.bit[f.b[j]]=1ull<<j;
        for(int h=0;h<j;h++){
          int r=q[f.a[j]]^q[f.a[h]];
          if(__builtin_popcount(r)!=1)continue;
          f.adj[j]|=1ull<<h;f.adj[h]|=1ull<<j;
          f.label[j]|=r;f.label[h]|=r;
        }
      }
    }
  }
  bool connected(B in,B out,bool final){
    for(int k=0;k<n;k++){
      auto&f=face[k];
      B active=f.side[flip>>k&1]&~out;
      u64 possible=0,mandatory=0;
      for(int l=0;l<3;l++)for(u64 bits=active.w[l];bits;bits&=bits-1){
        int i=64*l+__builtin_ctzll(bits),j=f.other[i];
        if(!in.has(j))possible|=f.bit[i];
        if(in.has(i)&&out.has(j))mandatory|=f.bit[i];
      }
      bool found=false;
      while(possible){
        u64 todo=mandatory?mandatory&-mandatory:possible&-possible;
        int cover=1<<k;
        do{
          int j=__builtin_ctzll(todo);
          possible&=~(1ull<<j);
          cover|=f.label[j];
          todo=(todo|f.adj[j])&possible;
        }while(todo);
        if(mandatory&possible)return false;
        if((cover&need[k])==need[k]){found=true;break;}
        if(mandatory)return false;
      }
      if(!found)return false;
      if(final){
        u64 left=((1ull<<f.size)-1)^mandatory;
        if(!left)return false;
        u64 todo=left&-left;
        do{int j=__builtin_ctzll(todo);left^=1ull<<j;todo=(todo|f.adj[j])&left;}while(todo);
        if(left)return false;
      }
    }
    return true;
  }
  const OM* mat;
  bool horizon(B in) {
    Extender e(*mat);
    vector<pair<int,int>> fixed;
    B h{};
    for(int i=0;i<m;i++)if(in.has(i))h=h|verts[i];
    for(int j=0;j<sub[3].size();j++)if(h.has(j)){
      auto [t,z]=sub[3][j];
      int a=__builtin_ctz(z);z&=z-1;
      int b=__builtin_ctz(z);z&=z-1;
      int c=__builtin_ctz(z);
      int d=__builtin_ctz(all^sub[3][j].z);
      fixed.push_back({e.id.at({a,b,c}),mat->chi[a][b][c][d]*(t>>d&1?1:-1)});
    }
    return e.possible(fixed);
  }
  bool solve(B in,B out,int e){
    nodes++;
    B free=full&~(in|out);
    int choice=-1;
    for(int i=0;i<sub[3].size();i++){
      auto&c=corners[i];
      if(!(c.hi&out)&&!(c.lo&in)){
        if(!((c.hi|c.lo)&free))return false;
      }
    }
    if(!connected(in,out,!free))return false;
    for(int l=0;l<nl;l++){
      if(linePlanes[l]&~need[__builtin_ctz(linePlanes[l])])continue;
      int j=0;
      for(;j<2*(n-2);j++){
        auto [a,b,c,d]=line[l][j];
        if(!out.has(a)&&!in.has(d)&&
           !(in.has(b)&&out.has(c))&&!(in.has(c)&&out.has(b))){
          if(choice<0){
            if(free.has(a))choice=a;
            else if(free.has(d))choice=d;
            else if(free.has(b))choice=b;
            else if(free.has(c))choice=c;
          }
          break;
        }
      }
      if(j==2*(n-2))return false;
    }

    if(!free){
      viable++;
      if(horizon(in)){viableFinite++;if(kept.empty()){kept.push_back(flip);for(int i=0;i<m;i++)if(in.has(i))kept.push_back(q[i]);}}
      return n==9 && viableFinite && !count;
    }
    if(choice<0)choice=free.first();
    B extra=up[choice]&~in&positive;
    int f=e;
    for(int k=0;k<3;k++)for(u64 b=extra.w[k];b;b&=b-1)f+=wt[64*k+__builtin_ctzll(b)];
    return (f<=goal&&solve(in|up[choice],out|block[choice],f))||solve(in,out|down[choice],e);
  }
  bool finish(B in,B out,int e){
    leaves++;
    if(e==goal){
      B p=positive&~in;
      for(int k=0;k<3;k++)for(u64 b=p.w[k];b;b&=b-1)out=out|down[64*k+__builtin_ctzll(b)];
    }
    return solve(in,out,e);
  }
  // Branch on negative weights first. left may include blocked cells, a safe lower bound.
  bool search(int j,B in,B out,int e,int left){
    calls++;
    if(e+left>goal)return false;
    for(;j<nn;j++){
      int a=neg[j];
      if(in.has(a)||out.has(a))continue;
      int f=e,g=left;
      B extra=up[a]&~in;
      for(int k=0;k<3;k++)for(u64 b=extra.w[k];b;b&=b-1){
        int w=wt[64*k+__builtin_ctzll(b)];
        f+=w;if(w<0)g-=w;
      }
      if(search(j+1,in|up[a],out|block[a],f,g))return true;
      out=out|down[a];left-=wt[a];
      if(e+left>goal)return false;
    }
    return e<=goal&&finish(in,out,e);
  }
  bool run(){
    faces();
    for(flip=0;flip<(1<<(n-1));flip++){
      if(id[all^flip]>=0)continue;
      // Charge each interior stratum to its least incident chamber.
      fill(wt,wt+m,1);
      for(int d=1;d<=3;d++)for(auto [t,z]:sub[d])wt[id[t|(flip&z)]]+=d==2?1:-1;
      int k=0;nl=n*(n-1)/2;
      for(auto [t,z]:sub[2]){
        int d=t|(flip&z),a=d^z;
        line[k/(2*(n-2))][k%(2*(n-2))]={id[a],id[d^(z&-z)],id[a^(z&-z)],id[d]};
        linePlanes[k/(2*(n-2))]=z;k++;
      }
      k=0;
      for(auto [t,z]:sub[3]){
        B b=full;
        for(int p=(t^flip)&~z;p;p&=p-1){
          int r=__builtin_ctz(p);b=b&(flip>>r&1?pos[r]:~pos[r]);
        }
        int r=t|(flip&z);
        corners[k]={};
        for(int p=z;p;p&=p-1){
          corners[k].lo.set(id[r^(p&-p)]);
          corners[k].hi.set(id[r^z^(p&-p)]);
        }
        bad[k++]=b;
      }
      nn=0;B out{};int left=0;positive={};
      for(int i=0;i<m;i++){
        int r=q[i]^flip;
        if(__builtin_popcount(r)<4){out.set(i);continue;}
        B a=full,v=points,d=full;
        for(int p=r;p;p&=p-1){
          int k=__builtin_ctz(p);
          if(flip>>k&1){a=a&~pos[k];v=v&nonpos[k];}
          else {a=a&pos[k];v=v&nonneg[k];}
        }
        for(int p=all^r;p;p&=p-1){
          int k=__builtin_ctz(p);d=d&(flip>>k&1?pos[k]:~pos[k]);
        }
        up[i]=a;verts[i]=v;down[i]=d;
        // A selected cone rules out every cone containing an opposite vertex.
        B b{};
        for(int l=0;l<3;l++)for(u64 x=v.w[l];x;x&=x-1)b=b|bad[64*l+__builtin_ctzll(x)];
        block[i]=b;
        if(wt[i]<0){neg[nn++]=i;left+=wt[i];}
        if(wt[i]>0)positive.set(i);
      }
      sort(neg,neg+nn,[&](int a,int b){return __builtin_popcount(q[a]^flip)<__builtin_popcount(q[b]^flip);});
      if(search(0,{},out,0,left))return true;
    }
    return viableFinite>0;
  }
};
typedef unsigned __int128 u128;
static OM readSigns(const char*s){OM A;A.n=9;memset(A.chi,0,sizeof A.chi);for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int c=b+1;c<9;c++)for(int d=c+1;d<9;d++)A.set(a,b,c,d,*s++=='+'?1:-1);return A;}
static void stop(const char*what){fprintf(stderr,"%s\n",what);exit(1);}
int main(int argc,char**argv){
  if(argc!=7)stop("usage: second LIST9 CONTROLS FROM TO SKIP USE");
  auto start=Clock::now();long from=atol(argv[3]),to=atol(argv[4]);int skip=atoi(argv[5]),use=atoi(argv[6]);
  int controls=0,wrong=0;long hits=0;char text[1000];
  FILE*f=fopen(argv[2],"r");if(!f)stop("no controls");
  vector<string> lines;while(fgets(text,sizeof text,f))lines.push_back(text);
  for(int k=0;k<use&&!lines.empty();k++){
    char s[200];unsigned long long open;int goal;long want;
    if(sscanf(lines[(skip+k)%lines.size()].c_str(),"%199s %llu %d %ld",s,&open,&goal,&want)!=4)stop("bad control");
    OM A=readSigns(s);Test t{};t.make(A);t.goal=goal;t.count=true;
    int l=0;for(int p=0;p<9;p++)for(int q=p+1;q<9;q++,l++)if(open>>l&1){t.need[p]&=~(1<<q);t.need[q]&=~(1<<p);}
    auto ts=Clock::now();Test u=t;u.count=false;bool first=u.run()&&!u.kept.empty();      // also the way that stops at the first solution
    t.run();controls++;wrong+=t.viableFinite!=want||first!=(want>0);hits+=t.viableFinite;
    if(getenv("SHOW"))fprintf(stderr,"control %d: %ld, wanted %ld, first %d, %.2f s\n",controls,t.viableFinite,want,first,chrono::duration<double>(Clock::now()-ts).count());
  }
  fclose(f);if(wrong||!controls)stop("a control is wrong");
  f=fopen(argv[1],"rb");if(!f||fseek(f,from*16,SEEK_SET))stop("no list");
  long n=0,nodes=0,viable=0;u64 sum=0;string out;calls=leaves=0;
  for(long i=from;i<to;i++){
    u128 key;if(fread(&key,16,1,f)!=1)stop("the list ends too early");
    n++;sum+=mix(u64(key)^mix(u64(key>>64)));
    char s[127];for(int j=0;j<126;j++)s[j]=key>>(125-j)&1?'+':'-';s[126]=0;
    OM A=readSigns(s);Test t{};t.make(A);if(t.m!=186)stop("wrong number of cells");
    bool ok=t.run();nodes+=t.nodes;viable+=t.viable;
    if(ok){out+=(out.empty()?"":", ");out+="{\"arrangement\": "+to_string(i)+", \"signs\": \""+s+"\", \"sides\": "+to_string(t.kept[0])+", \"cells\": [";for(size_t j=1;j<t.kept.size();j++)out+=(j>1?", ":"")+to_string(t.kept[j]);out+="]}";}
  }
  printf("{\"first\": %ld, \"last\": %ld, \"arrangements\": %ld, \"sum\": \"%016llx\", \"calls\": %ld, \"leaves\": %ld, \"nodes\": %ld, \"before_infinity\": %ld, \"controls\": %d, \"controls_wrong\": %d, \"control_solutions\": %ld, \"seconds\": %.1f, \"solutions\": [%s]}\n",from,to,n,(unsigned long long)sum,calls,leaves,nodes,viable,controls,wrong,hits,chrono::duration<double>(Clock::now()-start).count(),out.c_str());
}
