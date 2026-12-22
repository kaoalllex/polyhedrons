// Joint annealing engine: planes in general position up to a symmetry group, one flag (solid or void) per orbit of bounded cells.
// Energy per orbit = w0*missing pairs + w1*extra face components + w2*face holes + w3*bad vertices + mu*corner vertices.
#pragma once
#include "grp.hpp"
template<class B> struct Eng{
 static const int RM=24;double TD=1e-7,TV=1e-9;/* near-degeneracy limits */Tab I;/* group tables */int N=0,g=1,R=0,nV=0,nP=0;U32 full_=0;double w[4]={1,1.2,1.2,1};double mu=0;u8 corv[256];u8 mt[400][64];/* missing count of a pair orbit as a function of its edge-end counter */
 void need(const char*q){for(int p=0;p<400;p++)for(int c=0;c<64;c++)mt[p][c]=!c;while(q&&*q){int a,b,k,n=0;if(sscanf(q,"%d-%d:%d%n",&a,&b,&k,&n)!=3)break;int p=pid[a][b];for(int c=0;c<64;c++)mt[p][c]=c<k?(k-c+1)/2:(c-k)&1;q+=n;if(*q==',')q++;}}
 struct CT{u8 i,j,k;U32 mask;};vector<CT>ct;struct TR{int16_t v;u8 e;};vector<TR>tix;/* by sorted triple index */vector<array<u8,3>>po;vector<int8_t>ro;vector<vector<int>>pid;vector<array<u8,3>>pps;/* pair i,j and a plane parallel to its line */
 struct Inc{int16_t v;u8 e,p,x,y;int8_t r;};vector<Inc>inc;/* incidences vertex on representative plane */
 u8 ec[256][3];U32 spread[1200][8];
 struct CellTog{U32 mask;u8 np,nv;u8 p[RM];B A[RM];u16 v[96];u8 x[96];};
 struct St{vector<V4>gen,H;vector<U32>base;int nO=0;vector<CellTog>c;vector<u8>f;vector<int16_t>cmap;vector<u8>fmap;vector<U32>cused,fused;B nb[RM][sizeof(B)*8];B outer[RM];u8 oc[RM][sizeof(B)*8];int nF[RM];B A[RM];vector<u8>pat;int cnt[400];double ep[RM];int bad=0,miss=0,cor=0;double e=0;};
 static inline int tid(int a,int b,int c){return a*1024+b*32+c;}
 bool init(const string&grp,const string&orbs){if(!I.init(grp,orbs))return false;N=I.N;g=I.g;R=I.R;full_=(1u<<N)-1;ro.assign(MX,-1);for(int r=0;r<R;r++)ro[I.reps[r]]=r;tix.assign(32768,{-1,0});map<U32,int>can;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++){if(I.par[i][j]>>k&1)continue;U32 m=1u<<i|1u<<j|1u<<k;if(can.count(m))continue;int v=ct.size();ct.push_back({(u8)i,(u8)j,(u8)k,m});for(int a=0;a<g;a++){U32 z=I.image(a,m);if(can.count(z))continue;can[z]=v;int q[3],n=0;for(int b=0;b<N;b++)if(z>>b&1)q[n++]=b;tix[tid(q[0],q[1],q[2])]={(int16_t)v,(u8)a};}}
  {map<U32,int>s;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=0;k<N;k++)if(k!=i&&k!=j&&(I.par[i][j]>>k&1)){U32 c=~0u;for(int a=0;a<g;a++)c=min(c,I.image(a,1u<<i|1u<<j)<<16|I.image(a,1u<<k));if(!s.count(c)){s[c]=1;pps.push_back({(u8)i,(u8)j,(u8)k});}}}
  nV=ct.size();map<U32,int>pc;pid.assign(N,vector<int>(N,-1));for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){U32 m=1u<<i|1u<<j,c=~0u;for(int a=0;a<g;a++)c=min(c,I.image(a,m));if(!pc.count(c)){int z=pc.size();pc[c]=z;}pid[i][j]=pid[j][i]=pc[c];}nP=pc.size();
  for(auto&t:ct)po.push_back({(u8)pid[t.j][t.k],(u8)pid[t.i][t.k],(u8)pid[t.i][t.j]});
  for(int v=0;v<nV;v++)for(int o=0;o<8;o++)spread[v][o]=(o&1?1u<<ct[v].i:0)|(o&2?1u<<ct[v].j:0)|(o&4?1u<<ct[v].k:0);
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++){auto t=tix[tid(i,j,k)];if(t.v<0)continue;int q[3]={i,j,k};for(int z=0;z<3;z++)if(ro[q[z]]>=0)inc.push_back({t.v,t.e,(u8)q[z],(u8)q[(z+1)%3],(u8)q[(z+2)%3],ro[q[z]]});}
  for(int p=0;p<256;p++)for(int z=0;z<3;z++){int o1=1<<((z+1)%3),o2=1<<((z+2)%3),c=0;for(int s=0;s<2;s++){int b=s?1<<z:0;c+=(p>>b&1)^(p>>(b|o1)&1)^(p>>(b|o2)&1)^(p>>(b|o1|o2)&1);}ec[p][z]=c;}for(int p=0;p<256;p++)corv[p]=ec[p][0]&&ec[p][1]&&ec[p][2];
  return true;}
 void alloc(St&S){S.cmap.assign(1u<<N,-2);S.fmap.assign((size_t)R<<N,254);S.cused.clear();S.fused.clear();S.base.assign(nV+1,0);S.pat.assign(nV,0);}
 // signs of all planes at the canonical vertices; false if nearly degenerate
 bool signs(const vector<V4>&H,vector<U32>&base)const{double X[MX],Y[MX],Z[MX],W[MX];for(int i=0;i<N;i++){X[i]=H[i][0];Y[i]=H[i][1];Z[i]=H[i][2];W[i]=H[i][3];}for(int i=N;i<MX;i++)X[i]=Y[i]=Z[i]=0,W[i]=1;const int M=(N+3)&~3;
  for(int v=0;v<nV;v++){int i=ct[v].i,j=ct[v].j,k=ct[v].k;double a=Y[j]*Z[k]-Z[j]*Y[k],b=Z[j]*X[k]-X[j]*Z[k],c=X[j]*Y[k]-Y[j]*X[k];double D=X[i]*a+Y[i]*b+Z[i]*c;if(fabs(D)<TD)return false;double d=Y[k]*Z[i]-Z[k]*Y[i],e=Z[k]*X[i]-X[k]*Z[i],f=X[k]*Y[i]-Y[k]*X[i],q=Y[i]*Z[j]-Z[i]*Y[j],h=Z[i]*X[j]-X[i]*Z[j],l=X[i]*Y[j]-Y[i]*X[j];double s=-1/D,x=(W[i]*a+W[j]*d+W[k]*q)*s,y=(W[i]*b+W[j]*e+W[k]*h)*s,z=(W[i]*c+W[j]*f+W[k]*l)*s;double val[MX];for(int t=0;t<M;t++)val[t]=X[t]*x+Y[t]*y+Z[t]*z+W[t];val[i]=val[j]=val[k]=1;U32 m=0;double mn=1;for(int t=0;t<M;t++){m|=(U32)(val[t]>0)<<t;double q_=fabs(val[t]);mn=q_<mn?q_:mn;}if(mn<TV)return false;base[v]=(m&full_&~ct[v].mask)|(D>0?1u<<31:0);}
  U32 ps=0;for(size_t t=0;t<pps.size();t++){int i=pps[t][0],j=pps[t][1],s=pps[t][2];double g11=X[i]*X[i]+Y[i]*Y[i]+Z[i]*Z[i],g22=X[j]*X[j]+Y[j]*Y[j]+Z[j]*Z[j],g12=X[i]*X[j]+Y[i]*Y[j]+Z[i]*Z[j],dt=g11*g22-g12*g12;if(fabs(dt)<TD)return false;double al=(-W[i]*g22+W[j]*g12)/dt,be=(-W[j]*g11+W[i]*g12)/dt,q=X[s]*(al*X[i]+be*X[j])+Y[s]*(al*Y[i]+be*Y[j])+Z[s]*(al*Z[i]+be*Z[j])+W[s];if(fabs(q)<TV)return false;ps|=(U32)(q>0)<<t;}base[nV]=ps;return true;}
 inline U32 baseOf(const St&S,int a,int b,int c)const{auto t=tix[tid(a,b,c)];return I.image(t.e,S.base[t.v]&full_);}
 inline int orbit(St&S,U32 m){int o=S.cmap[m];if(o!=-2)return o;if((int)S.c.size()<=S.nO)S.c.resize(S.nO+32);auto&c=S.c[S.nO];U32 mn=~0u;for(int a=0;a<g;a++){U32 z=I.image(a,m);S.cmap[z]=S.nO;S.cused.push_back(z);mn=min(mn,z);}c.mask=mn;c.np=c.nv=0;return S.nO++;}
 static inline int pslot(CellTog&c,int r){for(int i=0;i<c.np;i++)if(c.p[i]==r)return i;int i=c.np++;c.p[i]=r;c.A[i]=0;return i;}
 bool build(St&S){for(U32 z:S.cused)S.cmap[z]=-2;for(U32 z:S.fused)S.fmap[z]=254;S.cused.clear();S.fused.clear();S.nO=0;const auto&H=S.H;
  for(int r=0;r<R;r++){S.nF[r]=0;S.outer[r]=0;}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){double d0=H[i][1]*H[j][2]-H[i][2]*H[j][1],d1=H[i][2]*H[j][0]-H[i][0]*H[j][2],d2=H[i][0]*H[j][1]-H[i][1]*H[j][0];U32 m=0;for(int s=0;s<N;s++)m|=(U32)(H[s][0]*d0+H[s][1]*d1+H[s][2]*d2>0)<<s;U32 bi=1u<<i,bj=1u<<j;m&=full_&~bi&~bj;U32 n=full_&~m&~bi&~bj;
   if(U32 pp=I.par[i][j]){double g11=H[i][0]*H[i][0]+H[i][1]*H[i][1]+H[i][2]*H[i][2],g22=H[j][0]*H[j][0]+H[j][1]*H[j][1]+H[j][2]*H[j][2],g12=H[i][0]*H[j][0]+H[i][1]*H[j][1]+H[i][2]*H[j][2],dt=g11*g22-g12*g12,al=(-H[i][3]*g22+H[j][3]*g12)/dt,be=(-H[j][3]*g11+H[i][3]*g12)/dt,x=al*H[i][0]+be*H[j][0],y=al*H[i][1]+be*H[j][1],z=al*H[i][2]+be*H[j][2];while(pp){int s=__builtin_ctz(pp);pp&=pp-1;double q=H[s][0]*x+H[s][1]*y+H[s][2]*z+H[s][3];if(fabs(q)<TV)return false;U32 bs=1u<<s;if(q>0){m|=bs;n|=bs;}else{m&=~bs;n&=~bs;}}}
   for(int o=0;o<4;o++){U32 z=(o&1?bi:0)|(o&2?bj:0);for(U32 q:{m|z,n|z})if(S.cmap[q]==-2){S.cmap[q]=-1;S.cused.push_back(q);}}
   for(int side=0;side<2;side++){int p=side?j:i,q=side?i:j;int r=ro[p];if(r<0)continue;for(U32 z:{m,n})for(int o=0;o<2;o++){U32 key=(U32)r<<N|z|(o?1u<<q:0);if(S.fmap[key]==254){S.fmap[key]=255;S.fused.push_back(key);}}}}
  for(auto&t:inc){U32 m=I.image(t.e,S.base[t.v]&full_);U32 bp=1u<<t.p,bx=1u<<t.x,by=1u<<t.y;int r=t.r;int id[4];for(int o=0;o<4;o++){U32 q=m|(o&1?bx:0)|(o&2?by:0);U32 key=(U32)r<<N|q;int f=S.fmap[key];if(f==254){f=S.nF[r]++;S.fmap[key]=f;S.fused.push_back(key);S.nb[r][f]=0;S.oc[r][f]=0;for(U32 c:{q,q|bp}){int k=orbit(S,c);if(k>=0){auto&z=S.c[k];z.A[pslot(z,r)]^=(B)1<<f;}}}id[o]=f;}
   static const int E[4][2]={{0,1},{2,3},{0,2},{1,3}};for(auto&e:E){int a=id[e[0]],b=id[e[1]];if(a==255){if(b!=255){S.outer[r]|=(B)1<<b;S.oc[r][b]++;}}else if(b==255){S.outer[r]|=(B)1<<a;S.oc[r][a]++;}else{S.nb[r][a]|=(B)1<<b;S.nb[r][b]|=(B)1<<a;}}}
  for(int v=0;v<nV;v++){U32 b=S.base[v]&full_;for(int o=0;o<8;o++){int k=orbit(S,b|spread[v][o]);if(k>=0){auto&c=S.c[k];if(c.nv&&c.v[c.nv-1]==v)c.x[c.nv-1]^=1<<o;else{c.v[c.nv]=v;c.x[c.nv]=1<<o;c.nv++;}}}}
  return true;}
 static inline int comps(B A,const B*nb){int c=0;while(A){B fr=A&-A;A^=fr;while(fr){int i=ctzb(fr);fr&=fr-1;B n=nb[i]&A;A^=n;fr|=n;}c++;}return c;}
 inline double faceE(const St&S,int r,B A)const{if(!A)return 3*w[1];B all=S.nF[r]>=(int)sizeof(B)*8?~(B)0:(((B)1<<S.nF[r])-1);B J=all&~A;int c=comps(A,S.nb[r])-1;B fr=J&S.outer[r];J^=fr;while(fr){int i=ctzb(fr);fr&=fr-1;B n=S.nb[r][i]&J;J^=n;fr|=n;}int h=J?comps(J,S.nb[r]):0;return w[1]*c+w[2]*h;}
 void full(St&S){fill(S.pat.begin(),S.pat.end(),0);for(int r=0;r<R;r++)S.A[r]=0;for(int o=0;o<S.nO;o++)if(S.f[o]){auto&c=S.c[o];for(int i=0;i<c.np;i++)S.A[c.p[i]]^=c.A[i];for(int i=0;i<c.nv;i++)S.pat[c.v[i]]^=c.x[i];}for(int p=0;p<nP;p++)S.cnt[p]=0;S.bad=0;S.cor=0;for(int v=0;v<nV;v++){u8 p=S.pat[v];S.bad+=badv[p];S.cor+=corv[p];for(int z=0;z<3;z++)S.cnt[po[v][z]]+=ec[p][z];}S.miss=0;for(int p=0;p<nP;p++)S.miss+=mt[p][S.cnt[p]&63];S.e=w[0]*S.miss+w[3]*S.bad+mu*S.cor;for(int r=0;r<R;r++){S.ep[r]=faceE(S,r,S.A[r]);S.e+=S.ep[r];}}
 // change of vertex pattern in the counters
 inline void vdelta(St&S,int v,u8 a,u8 b){S.bad+=badv[b]-badv[a];S.cor+=corv[b]-corv[a];auto&q=po[v];for(int z=0;z<3;z++){int d=ec[b][z]-ec[a][z];if(d){int&c=S.cnt[q[z]];S.miss-=mt[q[z]][c&63];c+=d;S.miss+=mt[q[z]][c&63];}}}
 // local topology: components of the neighbours g (inside X) of a facet, linked by common neighbours in X (X excludes the facet)
 static inline void grow(B&fr,B&g,B X,const B*nb){while(fr&&g){int i=ctzb(fr);fr&=fr-1;B h=nb[i]&X;if(!h)continue;for(B r=g;r;){int j=ctzb(r);B b=(B)1<<j;r^=b;if(nb[j]&h){g^=b;fr|=b;}}}}
 static inline int locc(B g,B X,const B*nb){int c=0;while(g){B fr=g&-g;g^=fr;grow(fr,g,X,nb);c++;}return c;}
 // number of global components of X (which excludes the facet) that contain the neighbours g; early exit
 static inline int globc(B g,B X,const B*nb){int k=0;while(g){k++;B s=g&-g;g^=s;B g0=g,fr=s;grow(fr,g,X,nb);if(!g)return k;B vis=s|(g0&~g);fr=vis;while(fr){int i=ctzb(fr);fr&=fr-1;B m=nb[i]&X&~vis;vis|=m;fr|=m;g&=~m;if(!g)return k;}}return k;}
 // the same for the complement, where all facets in out are joined at infinity; at: the facet itself touches infinity
 static inline int globo(B g,B X,const B*nb,B out,bool at){int k=0;B O=out&X,h=g&O;bool o=at||h;g&=~h;if(h&&g){B fr=h,g0=g;grow(fr,g,X,nb);O|=g0&~g;}while(g){B s=g&-g;g^=s;B g0=g,fr=s;grow(fr,g,X,nb);B vis=s|(g0&~g);fr=vis;bool t=false;while(fr){int i=ctzb(fr);fr&=fr-1;B m=nb[i]&X;if(m&O){t=true;break;}m&=~vis;vis|=m;fr|=m;g&=~m;}if(t){o=true;O|=vis;}else k++;}return k+o;}
 // change of the face energy when facet f is toggled in A; false when A has no other facet
 inline bool local(const St&S,int r,int f,B A,double&dl)const{B bf=(B)1<<f,A1=A&~bf;if(!A1)return false;const B*nb=S.nb[r];B n=nb[f],a=n&A,j=n&~A;B all=S.nF[r]>=(int)sizeof(B)*8?~(B)0:(((B)1<<S.nF[r])-1);B J1=all&~A&~bf;int al=a?((a&(a-1))?globc(a,A1,nb):1):0;bool at=S.oc[r][f]>0;int be=(j||at)?((!at&&!(j&(j-1)))||(at&&!j)?1:globo(j,J1,nb,S.outer[r],at)):0;
  if(!(A&bf))dl+=w[1]*(1-al)+w[2]*(be-1);else dl+=w[1]*(al-1)+w[2]*(1-be);return true;}
 // largest possible decrease of the face energy when the facets in t are toggled
 inline double maxgain(const St&S,int r,B t)const{double e=S.ep[r];if(e<=0)return 0;B A=S.A[r];if(!A)return e;double s=0;const B*nb=S.nb[r];for(B u=t;u;){int f=ctzb(u);B bf=(B)1<<f;u^=bf;B n=nb[f];int oc=S.oc[r][f]>0;if(!(A&bf)){int na=popb(n&(A|t));if(na>1)s+=(na-1)*w[1];if(!oc&&!(n&~(A|t)))s+=w[2];}else{int nj=popb(n&(~A|t))+oc;if(nj>1)s+=(nj-1)*w[2];if(!(n&A&~t))s+=w[1];}}return s<e?s:e;}
 inline bool flip(St&S,int o,double thr){auto&c=S.c[o];double gain=0,mg[RM];for(int i=0;i<c.np;i++){mg[i]=c.A[i]?maxgain(S,c.p[i],c.A[i]):0;gain+=mg[i];}
  int b0=S.bad,m0=S.miss,k0=S.cor;for(int i=0;i<c.nv;i++){int v=c.v[i];u8 p=S.pat[v],q=p^c.x[i];vdelta(S,v,p,q);S.pat[v]=q;}double d=w[3]*(S.bad-b0)+w[0]*(S.miss-m0)+mu*(S.cor-k0);double np[RM];bool ok=d-gain<=thr;for(int i=0;ok&&i<c.np;i++){int r=c.p[i];if(!c.A[i]){np[i]=S.ep[r];continue;}B A=S.A[r];double dl=0;bool lo=true;for(B u=c.A[i];u;){int f=ctzb(u);B bf=(B)1<<f;u^=bf;if(!local(S,r,f,A,dl)){lo=false;break;}A^=bf;}np[i]=lo?S.ep[r]+dl:faceE(S,r,S.A[r]^c.A[i]);d+=np[i]-S.ep[r];gain-=mg[i];if(d-gain>thr)ok=false;}
  if(!ok){for(int i=0;i<c.nv;i++){int v=c.v[i];u8 p=S.pat[v],q=p^c.x[i];vdelta(S,v,p,q);S.pat[v]=q;}return false;}
  for(int i=0;i<c.np;i++){S.A[c.p[i]]^=c.A[i];S.ep[c.p[i]]=np[i];}S.f[o]^=1;S.e+=d;return true;}
 // ---- mutation of a quadruple orbit
 inline void togA(St&S,int o,int r,int f){if(o<0)return;auto&c=S.c[o];c.A[pslot(c,r)]^=(B)1<<f;if(S.f[o])S.A[r]^=(B)1<<f;}
 inline void togV(St&S,int o,int v,u8 b){if(o<0)return;auto&c=S.c[o];int i=0;while(i<c.nv&&c.v[i]!=v)i++;if(i==c.nv){c.v[i]=v;c.x[i]=b;c.nv++;}else{c.x[i]^=b;if(!c.x[i]){c.nv--;c.v[i]=c.v[c.nv];c.x[i]=c.x[c.nv];}}if(S.f[o])S.pat[v]^=b;}
 // returns orbit of the simplex cell, -1 when the simplex is not a cell now
 int mutate(St&S,U32 q0){U32 qs[24],ms[24];int ni=0;for(int a=0;a<g;a++){U32 z=I.image(a,q0);bool d=false;for(int k=0;k<ni;k++)d|=qs[k]==z;if(!d)qs[ni++]=z;}
  for(int n=0;n<ni;n++){U32 q=qs[n];int p[4],k=0;for(U32 t=q;t;t&=t-1)p[k++]=__builtin_ctz(t);U32 b[4]={baseOf(S,p[1],p[2],p[3]),baseOf(S,p[0],p[2],p[3]),baseOf(S,p[0],p[1],p[3]),baseOf(S,p[0],p[1],p[2])};U32 c=b[0]&~q;for(int z=1;z<4;z++)if((b[z]&~q)!=c)return -1;for(int z=0;z<4;z++)c|=b[z]&(1u<<p[z]);ms[n]=c;}
  int o0=S.cmap[ms[0]];if(o0<0)return -1;auto&c0=S.c[o0];U32 mn=~0u;for(int n=0;n<ni;n++){U32 z=ms[n]^qs[n];if(S.cmap[z]!=-2)return -1;}for(int a=0;a<g;a++){U32 z=I.image(a,ms[0]^qs[0]);S.cmap[z]=o0;S.cused.push_back(z);mn=min(mn,z);}
  bool tp[RM]={};int tv[128];u8 tvp[128];int nt=0;
  for(int n=0;n<ni;n++){U32 q=qs[n],m=ms[n];for(U32 t=q;t;t&=t-1){int p=__builtin_ctz(t);U32 bp=1u<<p,o3=q&~bp;int r=ro[p];
    if(r>=0){tp[r]=true;U32 k0=(m&~bp),k1=k0^o3;u8*fm=&S.fmap[(size_t)r<<N];int f=fm[k0];B bf=(B)1<<f;togA(S,S.cmap[m^bp],r,f);togA(S,S.cmap[m^o3],r,f);for(U32 u=o3;u;u&=u-1){U32 x=u&-u;int h=fm[k0^x];if(h!=255)S.nb[r][h]&=~bf;}S.nb[r][f]=0;S.outer[r]&=~bf;S.oc[r][f]=0;for(U32 u=o3;u;u&=u-1){U32 x=u&-u;int h=fm[k1^x];if(h==255){S.outer[r]|=bf;S.oc[r][f]+=2;}else{S.nb[r][h]|=bf;S.nb[r][f]|=(B)1<<h;}}fm[k0]=254;fm[k1]=f;S.fused.push_back((U32)r<<N|k1);}
    int q3[3],k=0;for(U32 u=o3;u;u&=u-1)q3[k++]=__builtin_ctz(u);int v=tix[tid(q3[0],q3[1],q3[2])].v;if(ct[v].mask==o3){tv[nt]=v;tvp[nt++]=S.pat[v];U32 b0=S.base[v]&full_,b1=b0^bp;for(int o=0;o<8;o++)togV(S,S.cmap[b0|spread[v][o]],v,1<<o);for(int o=0;o<8;o++)togV(S,S.cmap[b1|spread[v][o]],v,1<<o);S.base[v]^=bp;}}}
  for(int a=0;a<g;a++)S.cmap[I.image(a,ms[0])]=-2;c0.mask=mn;
  int b0=S.bad,m0=S.miss,k0=S.cor;for(int i=0;i<nt;i++)vdelta(S,tv[i],tvp[i],S.pat[tv[i]]);S.e+=w[3]*(S.bad-b0)+w[0]*(S.miss-m0)+mu*(S.cor-k0);for(int r=0;r<R;r++)if(tp[r]){double z=faceE(S,r,S.A[r]);S.e+=z-S.ep[r];S.ep[r]=z;}
  if(S.cused.size()>20000){vector<U32>u;for(U32 z:S.cused)if(S.cmap[z]!=-2)u.push_back(z);sort(u.begin(),u.end());u.erase(unique(u.begin(),u.end()),u.end());S.cused.swap(u);}if(S.fused.size()>20000){vector<U32>u;for(U32 z:S.fused)if(S.fmap[z]!=254)u.push_back(z);sort(u.begin(),u.end());u.erase(unique(u.begin(),u.end()),u.end());S.fused.swap(u);}
  return o0;}

 // the vertex of a triple orbit passes through infinity: one bounded cell orbit becomes unbounded, another one bounded.  Returns the new orbit, -1 if impossible now
 int mutateInf(St&S,U32 t0,bool&was){U32 ts[24],T0[24],T1[24],C1[24],C2[24];int ni=0;for(int a=0;a<g;a++){U32 z=I.image(a,t0);bool d=false;for(int k=0;k<ni;k++)d|=ts[k]==z;if(!d)ts[ni++]=z;}
  for(int n=0;n<ni;n++)for(int m=0;m<n;m++)if(__builtin_popcount(ts[n]&ts[m])>1)return -1;/* two vertices of one line leave together */
  for(int n=0;n<ni;n++){U32 t=ts[n];int p[3],k=0;for(U32 u=t;u;u&=u-1)p[k++]=__builtin_ctz(u);if(I.par[p[0]][p[1]]|I.par[p[1]][p[2]]|I.par[p[0]][p[2]])return -1;U32 b=baseOf(S,p[0],p[1],p[2]),oth=full_&~t,s=0;
   for(int z=0;z<3;z++){int y1=p[z==0?1:0],y2=p[z==2?1:2];int sg=-1;for(int l=0;l<N;l++)if(!(t>>l&1)){int q[3]={y1,y2,l};if(q[2]<q[1])swap(q[1],q[2]);if(q[1]<q[0])swap(q[0],q[1]);int w_=baseOf(S,q[0],q[1],q[2])>>p[z]&1;if(sg<0)sg=w_;else if(sg!=w_)return -1;}if(!sg)s|=1u<<p[z];}
   T0[n]=b|s;C1[n]=b|(t&~s);C2[n]=(~b&oth)|(t&~s);T1[n]=(~b&oth)|s;if(S.cmap[C1[n]]<0||S.cmap[C2[n]]!=-1||S.cmap[T0[n]]!=-1||S.cmap[T1[n]]!=-2)return -1;}
  int o1=S.cmap[C1[0]];was=S.f[o1];if(was)flip(S,o1,1e18);bool tp[RM]={};
  // vertex patterns and signs
  int q0[3],k0=0;for(U32 u=t0;u;u&=u-1)q0[k0++]=__builtin_ctz(u);int v=tix[tid(q0[0],q0[1],q0[2])].v;u8 p0=S.pat[v];U32 b0=S.base[v]&full_,oth=full_&~ct[v].mask,b1=~b0&oth;for(int o=0;o<8;o++)togV(S,S.cmap[b0|spread[v][o]],v,1<<o);
  // facets: the facet of C1 becomes unbounded
  struct FI{int r,p,f;U32 key;};FI fi[72];int nf=0;
  for(int n=0;n<ni;n++)for(U32 u=ts[n];u;u&=u-1){int p=__builtin_ctz(u),r=ro[p];if(r<0)continue;U32 bp=1u<<p;tp[r]=true;u8*fm=&S.fmap[(size_t)r<<N];int f=fm[C1[n]&~bp];B bf=(B)1<<f;togA(S,S.cmap[C1[n]^bp],r,f);fi[nf++]={r,p,f,C2[n]&~bp};for(B m=S.nb[r][f];m;m&=m-1){int h=ctzb(m);S.nb[r][h]&=~bf;S.oc[r][h]+=2;S.outer[r]|=(B)1<<h;}S.nb[r][f]=0;S.oc[r][f]=0;S.outer[r]&=~bf;fm[C1[n]&~bp]=255;fm[T0[n]&~bp]=254;fm[T1[n]&~bp]=255;S.fused.push_back((U32)r<<N|(T1[n]&~bp));}
  S.base[v]^=oth|1u<<31;for(int a=0;a<g;a++){S.cmap[I.image(a,T0[0])]=-2;U32 z=I.image(a,T1[0]);S.cmap[z]=-1;S.cused.push_back(z);S.cmap[I.image(a,C1[0])]=-1;}
  for(int o=0;o<8;o++)togV(S,S.cmap[b1|spread[v][o]],v,1<<o);
  for(int n=0;n<nf;n++)S.fmap[(size_t)fi[n].r<<N|fi[n].key]=fi[n].f;
  for(int n=0;n<nf;n++){int r=fi[n].r,p=fi[n].p,f=fi[n].f;U32 key=fi[n].key;u8*fm=&S.fmap[(size_t)r<<N];U32 xs=0;for(int x=0;x<N;x++)if(x!=p)for(int y=x+1;y<N;y++)if(y!=p){int q[3]={p,x,y};if(q[1]<q[0])swap(q[0],q[1]);if(q[2]<q[1])swap(q[1],q[2]);auto t=tix[tid(q[0],q[1],q[2])];if(t.v<0)continue;U32 ig=1u<<p|1u<<x|1u<<y;if(((I.image(t.e,S.base[t.v]&full_)^key)&full_&~ig)==0)xs|=1u<<x|1u<<y;}
   B bf=(B)1<<f;for(U32 u=xs;u;u&=u-1){int h=fm[key^(u&-u)];if(h==255){S.outer[r]|=bf;S.oc[r][f]+=2;}else{S.nb[r][f]|=(B)1<<h;S.nb[r][h]|=bf;S.oc[r][h]-=2;if(!S.oc[r][h])S.outer[r]&=~((B)1<<h);}}
   togA(S,S.cmap[key|1u<<p],r,f);togA(S,S.cmap[key],r,f);}
  // the new bounded orbit
  auto&c=S.c[o1];c.nv=c.np=0;U32 mn=~0u,cs[24];int nc=0;for(int a=0;a<g;a++){U32 z=I.image(a,C2[0]);S.cmap[z]=o1;mn=min(mn,z);bool d=false;for(int k=0;k<nc;k++)d|=cs[k]==z;if(!d)cs[nc++]=z;}c.mask=mn;S.f[o1]=0;
  for(int n=0;n<nc;n++)for(int r=0;r<R;r++){int f=S.fmap[(size_t)r<<N|(cs[n]&~(1u<<I.reps[r]))];if(f<254)c.A[pslot(c,r)]^=(B)1<<f;}
  for(int y=0;y<nV;y++){U32 tm=ct[y].mask;u8 x=0;for(int n=0;n<nc;n++)if(((cs[n]^S.base[y])&full_&~tm)==0){int o=(cs[n]>>ct[y].i&1)|(cs[n]>>ct[y].j&1)<<1|(cs[n]>>ct[y].k&1)<<2;x^=1<<o;}if(x){c.v[c.nv]=y;c.x[c.nv]=x;c.nv++;}}
  int d0=S.bad,m0=S.miss,h0=S.cor;vdelta(S,v,p0,S.pat[v]);S.e+=w[3]*(S.bad-d0)+w[0]*(S.miss-m0)+mu*(S.cor-h0);for(int r=0;r<R;r++)if(tp[r]){double z=faceE(S,r,S.A[r]);S.e+=z-S.ep[r];S.ep[r]=z;}return o1;}
 u64 code(const int*cnt)const{auto mix=[](u64 h){h^=h>>31;h*=0x9E3779B97F4A7C15ull;h^=h>>29;h*=0xBF58476D1CE4E5B9ull;return h^(h>>32);};vector<u64>c(N,1),d(N);for(int r=0;r<4;r++){for(int i=0;i<N;i++){u64 z=0;for(int j=0;j<N;j++)if(j!=i)z+=mix(c[j]*31+cnt[pid[i][j]]+17);d[i]=mix(z+c[i]*1000003);}c=d;}u64 z=0;for(u64 x:c)z+=mix(x);return z;}
 // quadruple orbits in which two sign tables differ; -1 when too many or not finite
 int quads(const vector<U32>&a,const vector<U32>&b,U32*q,int K)const{if(a[nV]!=b[nV])return -2;int n=0;for(int v=0;v<nV;v++){U32 d=a[v]^b[v];if(!d)continue;if(d>>31){d=(d^~ct[v].mask)&full_&~ct[v].mask;if(n==K)return -1;q[n++]=ct[v].mask;}for(;d;d&=d-1){U32 m=ct[v].mask|(d&-d),c=~0u;for(int e=0;e<g;e++)c=min(c,I.image(e,m));bool f=false;for(int i=0;i<n;i++)f|=q[i]==c;if(!f){if(n==K)return -1;q[n++]=c;}}}
  for(int i=0;i<n;i++){int p[4],k=0;for(U32 t=q[i];t;t&=t-1)p[k++]=__builtin_ctz(t);if(k==3){if(I.par[p[0]][p[1]]|I.par[p[1]][p[2]]|I.par[p[0]][p[2]])return -3;continue;}for(int z=0;z<4;z++){int t[3],c=0;for(int y=0;y<4;y++)if(y!=z)t[c++]=p[y];if(tix[tid(t[0],t[1],t[2])].v<0)return -1;}}return n;}
 void carry(const St&A,St&Q,Rng&rng)const{Q.f.assign(Q.nO,0);for(int o=0;o<Q.nO;o++){U32 m=Q.c[o].mask;int k=A.cmap[m];if(k>=0)Q.f[o]=A.f[k];else{k=A.cmap[m^(1u<<rng.below(N))];Q.f[o]=(rng.next()&1)&&k>=0?A.f[k]:rng.next()&1;}}}
};
