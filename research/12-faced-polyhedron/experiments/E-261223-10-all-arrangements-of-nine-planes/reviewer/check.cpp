// Usage: ./check for the controls, ./check N for a deterministic sample of N extensions.
#include "arrangements.hpp"
#include <cassert>
#include <chrono>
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
    mat=&M;n=M.n; all=(1<<n)-1; goal=n==9?-2:n==8?-1:0;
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
        if(cover==all){found=true;break;}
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
      if(horizon(in))viableFinite++;
      return n==9 && viableFinite;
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
        k++;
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
int main(int argc,char**argv){
  vector<OM> list(1);list[0].n=4;list[0].set(0,1,2,3,1);
  while(list.front().n<8){
    if(argc==1 && list.front().n==7){
      int kept=0;
      for(auto &M:list){Test t{};t.make(M);kept+=t.run();}
      printf("Seven planes: %d/%zu types\n",kept,list.size());
      assert(kept==1 && list.size()==11);
      calls=leaves=0;
    }
    vector<OM> next;unordered_set<u64> seen;
    for(auto&M:list){Extender E(M);E.run([&](auto&v){OM N;E.extend(M,v,N);Cells c;c.make(N);if(seen.insert(fingerprint(c)).second)next.push_back(N);});}
    list.swap(next);
  }
  assert(list.size()==2628);
  if(argc>1){
    if(atoi(argv[1])<1 || atoi(argv[1])>2628)return 1;
    // Two passes sample the raw extension stream without storing it.
    vector<long> offsets{0};
    for(auto&M:list){
      Extender e(M);
      offsets.push_back(offsets.back()+e.run([](auto&){}));
    }
    printf("%ld raw extensions\n",offsets.back());
    vector<OM> sample;
    for(int i=0;i<atoi(argv[1]);i++){
      long ticket=mix(1234567+i)%offsets.back();
      int parent=upper_bound(offsets.begin(),offsets.end(),ticket)-offsets.begin()-1;
      OM&M=list[parent];Extender e(M);long j=offsets[parent];
      e.run([&](auto&v){
        if(j++==ticket){OM N;e.extend(M,v,N);sample.push_back(N);e.stop=true;}
      });
    }
    assert(sample.size()==atoi(argv[1]));
    list.swap(sample);
  }
  vector<double> times;int kept=0;
  auto start=Clock::now();
  for(int i=0;i<(int)list.size();i++){
    auto ts=Clock::now();Test t{};t.make(list[i]);bool ok=t.run();kept+=ok;total+=t.nodes;times.push_back(1000*chrono::duration<double>(Clock::now()-ts).count());
    if(t.viable)printf("%d (%ld -> %ld) ",i,t.viable,t.viableFinite);
    if(argc==1)assert(ok==(i==2063||i==2132));
  }
  printf("nodes %ld ",total);double dt=chrono::duration<double>(Clock::now()-start).count();
  sort(times.begin(),times.end());printf("median %.3f p95 %.3f max %.3f ",times[times.size()/2],times[times.size()*95/100],times.back());
  printf("\n%d/%zu in %.3fs %.3f ms/type, %ld calls %ld leaves\n",kept,list.size(),dt,1000*dt/list.size(),calls,leaves);
}
