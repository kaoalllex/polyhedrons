// Move the planes of a symmetric solid inside its realization space so that its smallest feature grows. The map never changes.
// Feature = shortest edge, smallest distance of two disjoint edges, smallest vertex-to-face distance; divided by the diameter.
// Annealing on log(feature) in logarithmic plane coordinates; proposals from differences of past states (self-scaling).
// usage: shape IN.txt OUT.txt SECONDS SEED T0 T1 CYCLES [SHARE [M ...]]     IN is written by shape_io.py, which also makes the exact check of the result.
// SHARE: then balance the shape while the smallest feature stays above SHARE times the best. M ...: then look for integer planes of size at most M
// (environment: TI seconds per M, SHARE the share of the best feature that the integer solid must keep); expand.py reads the last line 'M ...'.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <map>
#include <random>
#include <chrono>
#include <algorithm>
#include <cstring>
using namespace std; typedef array<double,3> P3; typedef array<int,3> I3;
int n,nb; vector<array<int,4>> bs,mk; vector<int> base; vector<array<int,4>> sg; vector<array<double,4>> B0; vector<vector<int>> L; vector<vector<int>> perm;
vector<I3> tri; vector<vector<int>> F; vector<array<int,4>> ed; /* v1 v2 X Y */ vector<pair<int,int>> ee,vf,ef; vector<array<int,2>> fr; int nv,ne;
vector<double> sd,se; vector<P3> V; vector<array<double,4>> H; vector<int> hot; vector<pair<int,int>> par;
static inline double dot(const P3&a,const P3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline P3 sub(const P3&a,const P3&b){return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
static inline double ss2(const P3&p1,const P3&q1,const P3&p2,const P3&q2){ P3 d1=sub(q1,p1),d2=sub(q2,p2),r=sub(p1,p2); double a=dot(d1,d1),e=dot(d2,d2),f=dot(d2,r),c=dot(d1,r),b=dot(d1,d2),den=a*e-b*b,s,t;
  s=den>1e-14*a*e?min(1.,max(0.,(b*f-c*e)/den)):0; t=(b*s+f)/e; if(t<0){t=0;s=min(1.,max(0.,-c/a));} else if(t>1){t=1;s=min(1.,max(0.,(b-c)/a));}
  P3 w={r[0]+d1[0]*s-d2[0]*t,r[1]+d1[1]*s-d2[1]*t,r[2]+d1[2]*s-d2[2]*t}; return dot(w,w); }
vector<array<double,4>> IB; bool INTEG=false; /* integer mode: the base planes themselves */
void setH(const vector<double>&x){ vector<array<double,4>> b(nb); for(int j=0;j<nb;j++) b[j]=B0[j]; for(size_t k=0;k<par.size();k++) b[par[k].first][par[k].second]*=exp(x[k]); if(INTEG) b=IB;
  for(int i=0;i<n;i++){ for(int c=0;c<4;c++) H[i][c]=abs(sg[i][c])==2?sg[i][c]/2*b[base[i]][c^1]:sg[i][c]*b[base[i]][c]; /* 2: the first two coordinates change places (S4) */ double r=sqrt(H[i][0]*H[i][0]+H[i][1]*H[i][1]+H[i][2]*H[i][2]); for(int c=0;c<4;c++) H[i][c]/=r; } }
double detv(int v,P3*p){ const auto&a=H[tri[v][0]],&b=H[tri[v][1]],&c=H[tri[v][2]]; double u0=b[1]*c[2]-b[2]*c[1],u1=b[2]*c[0]-b[0]*c[2],u2=b[0]*c[1]-b[1]*c[0],D=a[0]*u0+a[1]*u1+a[2]*u2;
  if(p){ double w0=c[1]*a[2]-c[2]*a[1],w1=c[2]*a[0]-c[0]*a[2],w2=c[0]*a[1]-c[1]*a[0],z0=a[1]*b[2]-a[2]*b[1],z1=a[2]*b[0]-a[0]*b[2],z2=a[0]*b[1]-a[1]*b[0];
    *p={-(a[3]*u0+b[3]*w0+c[3]*z0)/D,-(a[3]*u1+b[3]*w1+c[3]*z1)/D,-(a[3]*u2+b[3]*w2+c[3]*z2)/D}; } return D; }
bool inside(int X,const P3&p){ const auto&h=H[X]; int a=fabs(h[0])>fabs(h[1])?(fabs(h[0])>fabs(h[2])?0:2):(fabs(h[1])>fabs(h[2])?1:2),u=(a+1)%3,w=(a+2)%3; bool in=false; const auto&f=F[X]; int m=f.size();
  for(int i=0,j=m-1;i<m;j=i++){ const P3&A=V[f[j]],&C=V[f[i]]; if((A[w]>p[w])!=(C[w]>p[w])&&p[u]<(C[u]-A[u])*(p[w]-A[w])/(C[w]-A[w])+A[u]) in=!in; } return in; }
double edir(int e){ const auto&h=H[ed[e][2]],&g=H[ed[e][3]]; P3 c={h[1]*g[2]-h[2]*g[1],h[2]*g[0]-h[0]*g[2],h[0]*g[1]-h[1]*g[0]}; return dot(sub(V[ed[e][1]],V[ed[e][0]]),c); }
// smallest feature / diameter, or -1 when it is below thr or the map changed. Features are visited with the recently active ones first.
vector<int> ord; int NF; double Dcur;
inline double feat2(int k,double thr2){ if(k<ne) return thr2>1e300?0:({P3 d=sub(V[ed[k][0]],V[ed[k][1]]);dot(d,d);}); k-=ne;
  if(k<(int)ee.size()){ auto&p=ee[k]; return ss2(V[ed[p.first][0]],V[ed[p.first][1]],V[ed[p.second][0]],V[ed[p.second][1]]); } k-=ee.size();
  auto&p=vf[k]; const auto&h=H[p.second]; const P3&q=V[p.first]; double d=dot({h[0],h[1],h[2]},q)+h[3]; if(d*d>=thr2) return 9e99; P3 r={q[0]-d*h[0],q[1]-d*h[1],q[2]-d*h[2]}; return inside(p.second,r)?d*d:9e99; }
double eval(const vector<double>&x,double thr,bool full=false){ setH(x); for(int v=0;v<nv;v++){ double D=detv(v,&V[v]); if(!(D*sd[v]>0)) return -1; }
  for(int e=0;e<ne;e++) if(!(edir(e)*se[e]>0)) return -1;
  double D2=0; for(int a=0;a<nv;a++) for(int b=a+1;b<nv;b++){ P3 d=sub(V[a],V[b]); D2=max(D2,dot(d,d)); } Dcur=sqrt(D2); double t2=thr*thr*D2,m=9e99;
  for(int z=0;z<NF;z++){ int k=ord[z]; double q=feat2(k,full?9e98:max(t2,min(m,9e98))); if(q<m){ m=q; if(m<t2){ if(z>0) swap(ord[z],ord[z/2]); return -1; } } }
  for(auto&p:ef){ const auto&h=H[p.second]; const P3&a=V[ed[p.first][0]],&b=V[ed[p.first][1]]; double s=h[0]*a[0]+h[1]*a[1]+h[2]*a[2]+h[3],t=h[0]*b[0]+h[1]*b[1]+h[2]*b[2]+h[3]; if((s>0)==(t>0)) continue; double l=s/(s-t); if(inside(p.second,{a[0]+l*(b[0]-a[0]),a[1]+l*(b[1]-a[1]),a[2]+l*(b[2]-a[2])})) return -1; }
  return sqrt(m/D2); }
double FL=0; double eval2(const vector<double>&x){ double m=eval(x,FL); if(m<0) return -1; double D=Dcur; static vector<double> ce,cv; ce.assign(ne,9e99); cv.assign(nv,9e99); double J=0,k=0;
  for(int e=0;e<ne;e++){ P3 d=sub(V[ed[e][0]],V[ed[e][1]]); J+=.5*log(dot(d,d)/(D*D)); k++; }
  for(auto&p:ee){ double q=ss2(V[ed[p.first][0]],V[ed[p.first][1]],V[ed[p.second][0]],V[ed[p.second][1]]); ce[p.first]=min(ce[p.first],q); }
  for(auto&p:vf){ const auto&h=H[p.second]; const P3&q=V[p.first]; double d=dot({h[0],h[1],h[2]},q)+h[3]; if(d*d>=cv[p.first]) continue; P3 r={q[0]-d*h[0],q[1]-d*h[1],q[2]-d*h[2]}; if(inside(p.second,r)) cv[p.first]=d*d; }
  double J2=0,k2=0; for(double q:ce) if(q<9e98){ J2+=.5*log(q/(D*D)); k2++; } double J3=0,k3=0; for(double q:cv) if(q<9e98){ J3+=.5*log(q/(D*D)); k3++; }
  P3 ex={0,0,0}; for(auto&p:V) for(int z=0;z<3;z++) ex[z]=max(ex[z],fabs(p[z])); double mx=max(ex[0],max(ex[1],ex[2])); double J4=log(ex[0]/mx)+log(ex[1]/mx)+log(ex[2]/mx);
  return exp(J/k+.5*J2/max(1.,k2)+.5*J3/max(1.,k3)+.3*J4); }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); if(fscanf(f,"%d %d",&n,&nb)!=2) return 1; B0.resize(nb); mk.resize(nb); for(int j=0;j<nb;j++){ for(int k=0;k<4;k++) if(fscanf(f,"%lf",&B0[j][k])!=1) return 1; for(int k=0;k<4;k++) if(fscanf(f,"%d",&mk[j][k])!=1) return 1; }
  base.resize(n); sg.resize(n); L.resize(n); H.resize(n); for(int i=0;i<n;i++){ int m; if(fscanf(f,"%d %d %d %d %d %d",&base[i],&sg[i][0],&sg[i][1],&sg[i][2],&sg[i][3],&m)!=6) return 1; L[i].resize(m); for(int&y:L[i]) if(fscanf(f,"%d",&y)!=1) return 1; } int ng; if(fscanf(f,"%d",&ng)!=1) return 1; perm.assign(ng,vector<int>(n)); for(auto&p:perm) for(int&y:p) if(fscanf(f,"%d",&y)!=1) return 1; fclose(f);
  double T=atof(v[3]),T0=atof(v[5]),T1=atof(v[6]); int cyc=atoi(v[7]); mt19937_64 g(atoi(v[4])); normal_distribution<double> N; uniform_real_distribution<double> U;
  for(int j=0;j<nb;j++){ int last=-1; for(int k=0;k<4;k++) if(mk[j][k]) last=k; for(int k=0;k<4;k++) if(mk[j][k]&&k!=last) par.push_back({j,k}); } int d=par.size();
  map<I3,int> id; F.resize(n); auto S=[&](int a,int b,int c){ I3 t={a,b,c}; sort(t.begin(),t.end()); auto it=id.find(t); if(it!=id.end()) return it->second; int k=tri.size(); id[t]=k; tri.push_back(t); return k; };
  for(int X=0;X<n;X++){ int m=L[X].size(); for(int i=0;i<m;i++) F[X].push_back(S(X,L[X][i],L[X][(i+1)%m])); } nv=tri.size(); V.resize(nv);
  map<pair<int,int>,int> eid; for(int X=0;X<n;X++){ int m=F[X].size(); for(int i=0;i<m;i++){ int a=F[X][(i+m-1)%m],b=F[X][i]; auto k=minmax(a,b); if(!eid.count(k)){ eid[k]=ed.size(); ed.push_back({a,b,X,L[X][i]}); } } } ne=ed.size();
  auto gv=[&](const vector<int>&p,int a){ I3 t={p[tri[a][0]],p[tri[a][1]],p[tri[a][2]]}; sort(t.begin(),t.end()); return id.at(t); };
  auto erep=[&](int e){ for(auto&p:perm){ pair<int,int> k=minmax(gv(p,ed[e][0]),gv(p,ed[e][1])); if(eid.at(k)<e) return false; } return true; }; auto vrep=[&](int a){ for(auto&p:perm) if(gv(p,a)<a) return false; return true; };
  for(int a=0;a<ne;a++) if(erep(a)) for(int b=0;b<ne;b++) if(b!=a&&ed[a][0]!=ed[b][0]&&ed[a][0]!=ed[b][1]&&ed[a][1]!=ed[b][0]&&ed[a][1]!=ed[b][1]&&!(erep(b)&&b<a)) ee.push_back({a,b});
  auto on=[&](int a,int X){ return tri[a][0]==X||tri[a][1]==X||tri[a][2]==X; }; for(int a=0;a<nv;a++) if(vrep(a)) for(int X=0;X<n;X++) if(!on(a,X)) vf.push_back({a,X});
  for(int e=0;e<ne;e++) if(erep(e)) for(int X=0;X<n;X++) if(!on(ed[e][0],X)&&!on(ed[e][1],X)) ef.push_back({e,X});
  NF=ne+ee.size()+vf.size(); for(int i=0;i<NF;i++) ord.push_back(i); vector<double> x(d,0.); setH(x); for(int a=0;a<nv;a++) sd.push_back(detv(a,&V[a])); for(int e=0;e<ne;e++) se.push_back(edir(e));
  double q=eval(x,0); const bool M2=c>8; if(M2){ FL=atof(v[8])*q; }  /* second stage: keep the smallest feature above a share of the start value */ if(M2) q=eval2(x); printf("n %d params %d V %d E %d features %d start %.4g\n",n,d,nv,ne,NF,q); fflush(stdout); if(q<=0) return 2; vector<double> bx=x; double bq=q; vector<vector<double>> A; auto t0=chrono::steady_clock::now(); auto el=[&]{ return chrono::duration<double>(chrono::steady_clock::now()-t0).count(); };
  long it=0,ac=0; double s=1e-3,nx=30; int nacc=0,ntry=0; while(true){ double t=el()/T; if((it&255)==0&&t>=1) break; double w=fmod(t*cyc,1.),Te=T0*pow(T1/T0,w); it++; vector<double> y=x; double r=U(g); bool de=A.size()>50&&r<.6;
    if(de){ auto&a=A[g()%A.size()],&b=A[g()%A.size()]; double ga=U(g)<.1?1.:2.4/sqrt(2.*d)*exp(N(g)-1); for(int k=0;k<d;k++) y[k]+=ga*(a[k]-b[k])+1e-3*s*N(g); }
    else { double z=s*exp(1.5*N(g)); int m=U(g)<.5?1:U(g)<.5?2:d; if(m==d) for(int k=0;k<d;k++) y[k]+=z*N(g)/sqrt(d); else while(m--) y[g()%d]+=z*N(g); ntry++; }
    { double m=0; for(double z:y) m+=z; m/=d; for(double&z:y) z=min(9.,max(-9.,z-m)); }  /* the overall scale is free: keep the mean at zero */ double th=q*exp(Te*log(U(g)+1e-300)); double p=M2?eval2(y):eval(y,th); if(p<th) p=-1; if(p>0){ x=y; q=p; ac++; if(!de) nacc++; if(A.size()<4000) A.push_back(x); else A[g()%A.size()]=x; if(q>bq){ bq=q; bx=x; } }
    if(ntry>=200){ s*=nacc>40?1.3:nacc<20?.7:1; s=min(s,.3); ntry=nacc=0; } if(el()>nx){ printf("%5.0f s it %ld acc %ld T %.3f s %.2g cur %.4g best %.5g\n",el(),it,ac,Te,s,q,bq); fflush(stdout); nx+=30; }
    if((it&0xffff)==0&&q<bq*exp(-12*Te)){ x=bx; q=bq; }  /* back to the best state when the walk is lost */ }
  // integer stage: argument 9.. = bounds on the coefficients; annealing on integer base planes, start = roundings of the best real solid
  vector<array<double,4>> R(nb); for(int j=0;j<nb;j++){ R[j]=B0[j]; } for(size_t k=0;k<par.size();k++) R[par[k].first][par[k].second]*=exp(bx[k]); double fl=FL; double TI=atof(getenv("TI")?getenv("TI"):"15"); double share=atof(getenv("SHARE")?getenv("SHARE"):".9");
  for(int a=9;a<c;a++){ int M=atoi(v[a]); INTEG=true; IB=R; FL=0; auto t1=chrono::steady_clock::now(); auto e2=[&]{ return chrono::duration<double>(chrono::steady_clock::now()-t1).count(); }; double best=-1; vector<array<double,4>> BB; long tr=0,ok=0;
    while(e2()<TI){ /* rounding start with a random diagonal scaling */ double jit=.25*U(g),lam=exp(-4.5*U(g)); array<double,3> dg={lam*exp(jit*N(g)),lam*exp(jit*N(g)),lam*exp(jit*N(g))}; for(auto&z:sg) if(abs(z[0])==2) dg[1]=dg[0]; for(int j=0;j<nb;j++){ array<double,4> h=R[j]; for(int z=0;z<3;z++) h[z]*=dg[z]; double mx=0; for(double q:h) mx=max(mx,fabs(q)); double be=9e9; for(int t=0;t<40;t++){ double sc=M*(.35+.65*U(g))/mx; array<double,4> q; double er=0,nn=0; for(int z=0;z<4;z++){ q[z]=rint(h[z]*sc); er+=(q[z]-h[z]*sc)*(q[z]-h[z]*sc); nn+=h[z]*h[z]*sc*sc; } if(er/nn<be){ be=er/nn; IB[j]=q; } } }
      tr++; FL=0; double m=eval(bx,0); if(m<=0) continue; ok++; double q=log(m); auto cur=IB; double t2=e2(),span=max(1.,min(TI/3,TI-t2)); /* anneal: first raise the smallest feature, then the balance above a share of it */ double bm=m; auto bb=IB; for(int st=0;st<2;st++){ if(st==1){ IB=cur=bb; FL=share*bm; q=log(max(1e-300,eval2(bx))); } double t3=e2(); while(true){ double w=(e2()-t3)/(span/2); if(w>=1) break; double Te=(st?.02:.2)*pow(.02,w); for(int z=0;z<200;z++){ IB=cur; int k=U(g)<.6?1:2; while(k--){ int j=g()%nb,y=g()%4; if(!mk[j][y]) continue; IB[j][y]+=(g()&1?1:-1)*(U(g)<.8?1:1+(int)(g()%3)); if(fabs(IB[j][y])>M) IB[j][y]=cur[j][y]; } double th=q+Te*log(U(g)+1e-300),p; if(st==0){ p=eval(bx,exp(th)); p=p>0?log(p):-1e9; } else { p=eval2(bx); p=p>0?log(p):-1e9; } if(p>=th){ cur=IB; q=p; if(st==0&&exp(p)>bm){ bm=exp(p); bb=IB; } if(st==1){ double J=exp(p); if(J>best){ best=J; BB=IB; } } } } } } }
    if(BB.empty()){ printf("M %d: no valid rounding in %ld tries (%ld valid starts)\n",M,tr,ok); fflush(stdout); continue; } IB=BB; FL=0; double mf=eval(bx,0); printf("M %d: smallest feature %.4g balance %.4g tries %ld valid %ld planes",M,mf,best,tr,ok); for(auto&h:IB) printf(" [%g,%g,%g,%g]",h[0],h[1],h[2],h[3]); printf("\n"); fflush(stdout); }
  INTEG=false; FL=fl;
  FL=0; double mf=eval(bx,0); setH(bx); f=fopen(v[2],"w"); fprintf(f,"%.10g\n",mf); { double D2=0; for(int a=0;a<nv;a++) detv(a,&V[a]); for(int a=0;a<nv;a++) for(int b=0;b<a;b++){ P3 d=sub(V[a],V[b]); D2=max(D2,dot(d,d)); } for(int i=0;i<n;i++) fprintf(f,"%.17g %.17g %.17g %.17g\n",H[i][0],H[i][1],H[i][2],H[i][3]/sqrt(D2)); }  /* diameter 1 */ fclose(f); printf("final %.5g smallest feature %.4g it %ld acc %ld\n",bq,mf,it,ac); }
