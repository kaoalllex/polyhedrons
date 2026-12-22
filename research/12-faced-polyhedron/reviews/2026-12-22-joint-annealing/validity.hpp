#pragma once
#include "tents.hpp"
static bool solve3f(const V4&a,const V4&b,const V4&c,V3&r){V3 A={a[0],a[1],a[2]},B={b[0],b[1],b[2]},C={c[0],c[1],c[2]};V3 bc=cr(B,C),ca=cr(C,A),ab=cr(A,B);double D=dot(A,bc);if(fabs(D)<1e-10)return false;for(int k=0;k<3;k++)r[k]=-(a[3]*bc[k]+b[3]*ca[k]+c[3]*ab[k])/D;return true;}
static bool corners(Solid&g){int n=g.n;g.P.resize(n);for(int X=0;X<n;X++){auto&l=g.L[X];int m=l.size();g.P[X].resize(m);for(int i=0;i<m;i++){if(!solve3f(g.H[X],g.H[l[i]],g.H[l[(i+1)%m]],g.P[X][i]))return false;if(dot(g.P[X][i],g.P[X][i])>1e4)return false;}}return true;}
static bool valid(Solid&g){int n=g.n;auto&L=g.L;if(!corners(g))return false;
 for(int X=0;X<n;X++){auto&P=g.P[X];int m=P.size();int a=0;for(int k=1;k<3;k++)if(fabs(g.H[X][k])>fabs(g.H[X][a]))a=k;int u=(a+1)%3,v=(a+2)%3;auto o=[&](const V3&A,const V3&B,const V3&C){return (B[u]-A[u])*(C[v]-A[v])-(B[v]-A[v])*(C[u]-A[u]);};
  for(int i=0;i<m;i++)for(int j=i+2;j<m;j++){if(i==0&&j==m-1)continue;const V3&A=P[i],&B=P[(i+1)%m],&C=P[j],&D=P[(j+1)%m];double o1=o(A,B,C),o2=o(A,B,D);if((o1>0)==(o2>0))continue;double o3=o(C,D,A),o4=o(C,D,B);if((o3>0)!=(o4>0))return false;}}
 for(int X=0;X<n;X++)for(int Y=X+1;Y<n;Y++){V3 d=cr({g.H[X][0],g.H[X][1],g.H[X][2]},{g.H[Y][0],g.H[Y][1],g.H[Y][2]});double tog[2][64];int nt[2]={0,0};double sh[32][2];int ns=0;double crit[128];int nc=0;
  for(int z=0;z<2;z++){int Z=z?Y:X,W=z?X:Y;auto&P=g.P[Z];int m=P.size();double f[64];for(int i=0;i<m;i++){int e1=L[Z][i],e2=L[Z][(i+1)%m];f[i]=(e1==W||e2==W)?0:ev(g.H[W],P[i]);}
   for(int i=0;i<m;i++){int pr=(i+m-1)%m;if(L[Z][i]==W){double t0=dot(P[pr],d),t1=dot(P[i],d);double a=f[(i+m-2)%m],b=f[(i+1)%m];if(z==0){sh[ns][0]=min(t0,t1);sh[ns][1]=max(t0,t1);ns++;crit[nc++]=t0;crit[nc++]=t1;}if((a>0)!=(b>0))tog[z][nt[z]++]=(t0+t1)/2;}
    else if(f[pr]!=0&&f[i]!=0&&((f[pr]>0)!=(f[i]>0))){double s=f[pr]/(f[pr]-f[i]);double t=dot(P[pr],d)+s*(dot(P[i],d)-dot(P[pr],d));tog[z][nt[z]++]=t;crit[nc++]=t;}}}
  /* two edges on one line must not overlap or touch */for(int k=0;k<ns;k++)for(int l=k+1;l<ns;l++)if(sh[k][0]<=sh[l][1]&&sh[l][0]<=sh[k][1])return false;
  sort(crit,crit+nc);for(int c=0;c+1<nc;c++){double t=(crit[c]+crit[c+1])/2;bool s=false;for(int k=0;k<ns;k++)if(sh[k][0]<=t&&t<=sh[k][1])s=true;if(s)continue;int q[2]={0,0};for(int z=0;z<2;z++)for(int k=0;k<nt[z];k++)if(tog[z][k]>t)q[z]^=1;if(q[0]&&q[1])return false;}}
 return true;}
static void nrm(V4&h){double l=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]);for(auto&x:h)x/=l;}
// centre and scale to the unit box; perturb slightly until the float validity test passes
static bool prepare(Solid&S,mt19937_64&rng){normal_distribution<double>N(0,1);int n=S.n;V3 c={0,0,0};int cnt=0;for(auto&P:S.P)for(auto&p:P){for(int k=0;k<3;k++)c[k]+=p[k];cnt++;}for(auto&x:c)x/=cnt;V3 s={0,0,0};for(auto&P:S.P)for(auto&p:P)for(int k=0;k<3;k++)s[k]=max(s[k],fabs(p[k]-c[k]));
 for(auto&h:S.H){h[3]+=h[0]*c[0]+h[1]*c[1]+h[2]*c[2];for(int k=0;k<3;k++)h[k]*=s[k];nrm(h);}
 for(int t=0;t<20000;t++){Solid G=S;double e=t?pow(10.,-6+4.*(t%100)/100):0;for(auto&h:G.H){for(auto&x:h)x+=e*N(rng);nrm(h);}if(valid(G)){S=G;return true;}}return false;}
