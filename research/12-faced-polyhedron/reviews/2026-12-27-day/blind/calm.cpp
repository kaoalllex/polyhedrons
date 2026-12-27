// A calmer shape for the eye: the planes move, the body stays the same (every edge keeps its direction, no edge passes through a polygon), the smallest features grow and long spikes shrink.
// calm IN OUT SECONDS SEED [T0]     IN, OUT: "n m", n planes (the half-turn (x,y,z) -> (-x,-y,z) exchanges 2k and 2k+1, for odd n the last plane is kept), m polygons "plane length neighbours"; several polygons may lie in one plane.
// Lengths are measured in the affine frame in which the cloud of corners is round.  -DSPIKE=8: weight of the farthest corners.
#ifndef SPIKE
#define SPIKE 8
#endif
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <map>
#include <random>
#include <chrono>
#include <algorithm>
using namespace std; typedef array<double,3> P3; typedef array<double,4> V4; typedef array<int,3> I3;
int n,m; vector<V4> H; struct Pol{int pl; vector<int> nb,c;}; vector<Pol> F; vector<I3> tri; vector<array<int,4>> ed; vector<pair<int,int>> ee,ef; vector<pair<int,int>> vf; vector<double> sd,se; vector<P3> V,W;
double dot(const P3&a,const P3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];} P3 sub(const P3&a,const P3&b){return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
P3 crs(const V4&a,const V4&b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
double ss2(const P3&p1,const P3&q1,const P3&p2,const P3&q2){ P3 d1=sub(q1,p1),d2=sub(q2,p2),r=sub(p1,p2); double a=dot(d1,d1),e=dot(d2,d2),f=dot(d2,r),c=dot(d1,r),b=dot(d1,d2),den=a*e-b*b,s,t;
  s=den>1e-14*a*e?min(1.,max(0.,(b*f-c*e)/den)):0; t=(b*s+f)/e; if(t<0){t=0;s=min(1.,max(0.,-c/a));} else if(t>1){t=1;s=min(1.,max(0.,(b-c)/a));} P3 w={r[0]+d1[0]*s-d2[0]*t,r[1]+d1[1]*s-d2[1]*t,r[2]+d1[2]*s-d2[2]*t}; return dot(w,w); }
double corner(int v,P3&p){ const V4&a=H[tri[v][0]],&b=H[tri[v][1]],&c=H[tri[v][2]]; P3 u=crs(b,c),w=crs(c,a),z=crs(a,b); double D=a[0]*u[0]+a[1]*u[1]+a[2]*u[2]; for(int i=0;i<3;i++) p[i]=-(a[3]*u[i]+b[3]*w[i]+c[3]*z[i])/D; return D; }
bool inside(const Pol&f,const V4&h,const P3&p,const vector<P3>&X){ int a=fabs(h[0])>fabs(h[1])?(fabs(h[0])>fabs(h[2])?0:2):(fabs(h[1])>fabs(h[2])?1:2),u=(a+1)%3,w=(a+2)%3; bool in=false; int k=f.c.size(); for(int i=0,j=k-1;i<k;j=i++){ const P3&A=X[f.c[j]],&C=X[f.c[i]]; if((A[w]>p[w])!=(C[w]>p[w])&&p[u]<(C[u]-A[u])*(p[w]-A[w])/(C[w]-A[w])+A[u]) in=!in; } return in; }
double small; vector<double> d;
double eval(bool&ok){ ok=false; int nv=tri.size(); for(int v=0;v<nv;v++){ double D=corner(v,V[v]); if(!(D*sd[v]>0)) return 0; }
  for(size_t e=0;e<ed.size();e++) if(!(dot(sub(V[ed[e][1]],V[ed[e][0]]),crs(H[ed[e][2]],H[ed[e][3]]))*se[e]>0)) return 0;
  for(auto&p:ef){ const V4&h=H[F[p.second].pl]; const P3&a=V[ed[p.first][0]],&b=V[ed[p.first][1]]; double s=h[0]*a[0]+h[1]*a[1]+h[2]*a[2]+h[3],t=h[0]*b[0]+h[1]*b[1]+h[2]*b[2]+h[3]; if((s>0)==(t>0)) continue; double l=s/(s-t); if(inside(F[p.second],h,{a[0]+l*(b[0]-a[0]),a[1]+l*(b[1]-a[1]),a[2]+l*(b[2]-a[2])},V)) return 0; }
  // affine frame in which the cloud of corners is round, commuting with the half-turn
  double xx=0,xy=0,yy=0,z=0,zz=0; for(auto&p:V){ xx+=p[0]*p[0]; xy+=p[0]*p[1]; yy+=p[1]*p[1]; z+=p[2]; zz+=p[2]*p[2]; } xx/=nv; xy/=nv; yy/=nv; z/=nv; zz=zz/nv-z*z; double l11=sqrt(xx),l21=xy/l11,l22=sqrt(yy-l21*l21),sz=sqrt(zz);
  for(int v=0;v<nv;v++){ double u=V[v][0]/l11; W[v]={u,(V[v][1]-l21*u)/l22,(V[v][2]-z)/sz}; }
  double far=0,q4=0; for(int v=0;v<nv;v++){ double r2=dot(W[v],W[v]); far=max(far,r2); q4+=r2*r2; } far=.5*log(far)+.25*log(q4/nv);
  d.clear(); for(auto&e:ed){ P3 q=sub(W[e[0]],W[e[1]]); d.push_back(dot(q,q)); } for(auto&p:ee) d.push_back(ss2(W[ed[p.first][0]],W[ed[p.first][1]],W[ed[p.second][0]],W[ed[p.second][1]]));
  for(auto&p:vf){ const Pol&f=F[p.second]; V4 h=H[f.pl]; V4 g={h[0]*l11+h[1]*l21,h[1]*l22,h[2]*sz,h[3]+h[2]*z}; double r=sqrt(g[0]*g[0]+g[1]*g[1]+g[2]*g[2]); for(double&x:g) x/=r; const P3&q=W[p.first]; double t=g[0]*q[0]+g[1]*q[1]+g[2]*q[2]+g[3]; if(t*t>.05) continue; P3 o={q[0]-t*g[0],q[1]-t*g[1],q[2]-t*g[2]}; if(inside(f,g,o,W)) d.push_back(t*t); }
  int K=min<int>(120,d.size()); partial_sort(d.begin(),d.begin()+K,d.end()); small=sqrt(d[0]); double s=.5*log(d[0]),a=0,b=0; for(int i=0;i<16;i++) a+=.5*log(d[i]); for(int i=0;i<K;i++) b+=.5*log(d[i]); ok=true; return s+.6*a/16+.3*b/K-SPIKE*far; }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); if(fscanf(f,"%d %d",&n,&m)!=2) return 1; H.resize(n); for(auto&h:H) for(double&x:h) if(fscanf(f,"%lf",&x)!=1) return 1; F.resize(m); map<I3,int> id;
  for(auto&p:F){ int k; if(fscanf(f,"%d %d",&p.pl,&k)!=2) return 1; p.nb.resize(k); for(int&y:p.nb) if(fscanf(f,"%d",&y)!=1) return 1; for(int i=0;i<k;i++){ I3 t={p.pl,p.nb[i],p.nb[(i+1)%k]}; sort(t.begin(),t.end()); auto it=id.find(t); if(it==id.end()){ it=id.insert({t,(int)tri.size()}).first; tri.push_back(t); } p.c.push_back(it->second); } } fclose(f);
  int nv=tri.size(); V.resize(nv); W.resize(nv); map<pair<int,int>,int> seen; for(auto&p:F){ int k=p.c.size(); for(int i=0;i<k;i++){ int a=p.c[(i+k-1)%k],b=p.c[i]; auto q=minmax(a,b); if(!seen.count(q)){ seen[q]=ed.size(); ed.push_back({a,b,p.pl,p.nb[i]}); } } }
  for(size_t a=0;a<ed.size();a++) for(size_t b=a+1;b<ed.size();b++) if(ed[a][0]!=ed[b][0]&&ed[a][0]!=ed[b][1]&&ed[a][1]!=ed[b][0]&&ed[a][1]!=ed[b][1]) ee.push_back({a,b});
  for(size_t e=0;e<ed.size();e++) for(int j=0;j<m;j++){ auto has=[&](int w){ return tri[w][0]==F[j].pl||tri[w][1]==F[j].pl||tri[w][2]==F[j].pl; }; if(!has(ed[e][0])&&!has(ed[e][1])) ef.push_back({e,j}); }
  for(int w=0;w<nv;w++) for(int j=0;j<m;j++) if(tri[w][0]!=F[j].pl&&tri[w][1]!=F[j].pl&&tri[w][2]!=F[j].pl) vf.push_back({w,j});
  sd.assign(nv,0); se.assign(ed.size(),0); for(int w=0;w<nv;w++) sd[w]=corner(w,V[w])>0?1:-1; for(size_t e=0;e<ed.size();e++) se[e]=dot(sub(V[ed[e][1]],V[ed[e][0]]),crs(H[ed[e][2]],H[ed[e][3]]))>0?1:-1;
  bool ok; double cur=eval(ok); printf("corners %d edges %zu polygons %d holes %d start %s smallest feature %.2e\n",nv,ed.size(),m,(2-(nv-(int)ed.size()+m))/2,ok?"valid":"INVALID",small); if(!ok) return 1;
  double sec=atof(v[3]),T0=c>5?atof(v[5]):.3; mt19937_64 g(atoi(v[4])); normal_distribution<double> N; uniform_real_distribution<double> U; vector<double> st(n,1e-3); auto B=H; double best=cur,bs=small; auto t0=chrono::steady_clock::now(); long k=0; double t=0;
  while(true){ if((++k&63)==0){ t=chrono::duration<double>(chrono::steady_clock::now()-t0).count()/sec; if(t>1) break; } double T=T0*pow(.003,t); int i=g()%n; if(!(n%2&&i==n-1)) i&=~1; auto old=H; double z=st[i]*exp(N(g)); 
    if(n%2&&i==n-1) H[i][3]+=z*N(g)*fabs(H[i][2])*2; else { double r=sqrt(H[i][0]*H[i][0]+H[i][1]*H[i][1]+H[i][2]*H[i][2]); int w=g()%3; for(int q=0;q<4;q++) if(w<2||q==(int)(g()%4)) H[i][q]+=z*N(g)*r*(q==3?2:1); double q=sqrt(H[i][0]*H[i][0]+H[i][1]*H[i][1]+H[i][2]*H[i][2]); for(double&x:H[i]) x/=q; double e=old[i^1][2]*old[i][2]>0?1:-1; H[i^1]={-e*H[i][0],-e*H[i][1],e*H[i][2],e*H[i][3]}; }
    double x=eval(ok); if(ok&&(x>cur||U(g)<exp((x-cur)/T))){ cur=x; st[i]*=1.25; if(x>best){ best=x; B=H; bs=small; } } else { H=old; st[i]=max(1e-9,st[i]*(ok?.93:.9)); }
    if(k%4096==0){ // plane units: bring the frame back to a round cloud
      eval(ok); double xx=0,xy=0,yy=0,zm=0,zz=0; for(auto&p:V){ xx+=p[0]*p[0]; xy+=p[0]*p[1]; yy+=p[1]*p[1]; zm+=p[2]; zz+=p[2]*p[2]; } xx/=nv; xy/=nv; yy/=nv; zm/=nv; zz=zz/nv-zm*zm; double a=sqrt(xx),b=xy/a,e=sqrt(yy-b*b),s=sqrt(zz); auto fr=[&](vector<V4>&Q){ for(auto&h:Q){ h={h[0]*a+h[1]*b,h[1]*e,h[2]*s,h[3]+h[2]*zm}; double r=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]); for(double&y:h) y/=r; } }; fr(H); fr(B); } }
  H=B; double x=eval(ok); printf("seed %s tries %ld smallest feature %.2e score %.3f %s\n",v[4],k,small,x,ok?"valid":"INVALID"); f=fopen(v[2],"w"); fprintf(f,"%d %d\n",n,m); for(auto&h:H) fprintf(f,"%.17g %.17g %.17g %.17g\n",h[0],h[1],h[2],h[3]); for(auto&p:F){ fprintf(f,"%d %zu",p.pl,p.nb.size()); for(int y:p.nb) fprintf(f," %d",y); fputs("\n",f); } fclose(f); }
