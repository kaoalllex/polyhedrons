// How thin can the plates of a solid with 11 faces be?  Walk inside the chamber of one type (signs of all determinants fixed), minimise W1 log|v1| + W2 log|v2|, where plane 2 = L0 + v1 and plane b = -(L2 + v2).
// beam_frame.py frame file | thin SEED W1 W2 SECONDS      one line for every type; the frame is fixed by x = L0 + L1 + L2 + L3, so the thickness means something
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <vector>
using namespace std; typedef array<double,4> V;
static double det(const V&a,const V&b,const V&c,const V&d){double m=0;auto s=[&](int i,int j){return a[i]*b[j]-a[j]*b[i];};auto t=[&](int i,int j){return c[i]*d[j]-c[j]*d[i];};
 return s(0,1)*t(2,3)-s(0,2)*t(1,3)+s(0,3)*t(1,2)+s(1,2)*t(0,3)-s(1,3)*t(0,2)+s(2,3)*t(0,1);}
int main(int c,char**a){int seed=atoi(a[1]);double W1=atof(a[2]),W2=atof(a[3]),sec=atof(a[4]);mt19937_64 R(seed);normal_distribution<double>G;uniform_real_distribution<double>U;
 string l;int t=0;while(getline(cin,l)){stringstream s(l);double k,A,B,q0,u,e0,s0,C,r0;s>>k>>A>>B>>q0>>u>>e0>>s0>>C>>r0;array<double,6>z={-k,-A,B,q0,-u,e0};V p={s0,-1,-C,r0};
  auto build=[&](const array<double,6>&v,const V&p){vector<V>P(11);auto T=[](V u){return V{u[1],u[0],u[3],u[2]};};P[0]={1,0,0,0};P[1]={0,1,0,0};P[2]={0,0,1,0};P[3]={0,0,0,1};
   P[4]={1,v[0],v[1],v[2]};P[5]=T(P[4]);P[6]={v[3],v[4],1,v[5]};for(double&x:P[6])x=-x;P[7]=T(P[6]);P[8]=p;P[9]=T(p);P[10]={1,1,1,1};return P;};
  auto sig=[&](const vector<V>&P){string s;for(int i=0;i<11;i++)for(int j=i+1;j<11;j++)for(int k=j+1;k<11;k++)for(int m=k+1;m<11;m++)s+=det(P[i],P[j],P[k],P[m])>0?'+':'-';return s;};
  array<double,6>v;for(int i=0;i<6;i++)v[i]=z[i];string S=sig(build(v,p));auto n=[&](const array<double,6>&v,int o){return log(max({fabs(v[o]),fabs(v[o+1]),fabs(v[o+2])}));};
  auto E=[&](const array<double,6>&v){return W1*n(v,0)+W2*n(v,3);};double e=E(v),T=.3;auto t0=chrono::steady_clock::now();long it=0,ac=0;double q=1;
  auto bv=v;auto bp=p;double be=e;
  while(true){if(!(it++&255)&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>sec)break;auto w=v;V r=p;double h=exp(log(1e-4)+U(R)*log(2e4));int k=R()%6;
   if(k==0)for(int i=0;i<3;i++)w[i]*=exp(h*G(R)*.5);else if(k==1)for(int i=3;i<6;i++)w[i]*=exp(h*G(R)*.5);else if(k==2){double f=exp(h*G(R));for(int i=0;i<3;i++)w[i]*=f;}else if(k==3){double f=exp(h*G(R));for(int i=3;i<6;i++)w[i]*=f;}
   else if(k==4)r[R()%4]*=exp(h*G(R));else for(double&x:r)x*=exp(h*G(R)*.5);
   if(R()%4==0){int i=R()%6;w[i]+=h*fabs(w[i])*G(R);}
   double e2=E(w);if(e2>e&&U(R)>exp((e-e2)/T))continue;if(sig(build(w,r))!=S)continue;double m=0;for(double x:r)m=max(m,fabs(x));for(double&x:r)x/=m;v=w;p=r;e=e2;ac++;if(e<be){be=e;bv=v;bp=p;}}
  printf("%2d eps1 %.2e eps2 %.2e | v1",t++,exp(n(bv,0)),exp(n(bv,3)));for(int i=0;i<6;i++)printf("%s%.3g",i==3?" | v2 ":" ",bv[i]);printf(" | p %.3g %.3g %.3g %.3g (%ld steps, %ld accepted)\n",bp[0],bp[1],bp[2],bp[3],it,ac);fflush(stdout);}}
