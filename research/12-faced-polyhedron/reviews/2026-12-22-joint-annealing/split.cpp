// Splitting one face plane X of a face-neighbourly solid into two nearly equal planes X, X' = X + eps*w (w vanishes on a line l of X):
// does a choice of the thin cells between them give a solid with n+1 pairwise adjacent faces?
// usage: split SOLFILE FIRST LAST FREE [EPS]     FREE 0: only the thin cells are free; 1: also every cell that touches X; 2: all cells free
#include "bsat.hpp"
#include <set>
int main(int argc,char**argv){initVCL();FILE*f=fopen(argv[1],"r");int i0=atoi(argv[2]),i1=atoi(argv[3]),FR=atoi(argv[4]);double eps=argc>5?atof(argv[5]):1e-9,jit=argc>6?atof(argv[6]):1e-7;mt19937_64 rng(1);normal_distribution<double>G(0,1);static char buf[1<<20];auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};long all=0,sat=0,bad=0,lim=0;char fn[200];const char*b=strrchr(argv[1],'/');snprintf(fn,200,"split_%s_%d_%d_f%d.txt",b?b+1:argv[1],i0,i1,FR);
 for(int id=0;fgets(buf,sizeof buf,f);id++){if(id<i0||id>i1||buf[0]=='#')continue;char*p=buf;int n,k;if(sscanf(p,"%d%n",&n,&k)!=1)continue;p+=k;vector<V4>H;for(int i=0;i<n;i++){V4 h;sscanf(p," %lf,%lf,%lf,%lf%n",&h[0],&h[1],&h[2],&h[3],&k);p+=k;double z=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);for(auto&x:h)x=x/z+jit*G(rng);H.push_back(h);}
  while(*p&&(*p==' '))p++;if(!strncmp(p,"cells",5))p+=5;unordered_set<U32>S;vector<long>nums;long q;while(sscanf(p,"%ld%n",&q,&k)==1){nums.push_back(q);p+=k;}size_t st=0;if(nums.size()>1&&nums[0]==(long)nums.size()-1)st=1;for(size_t i=st;i<nums.size();i++)S.insert(nums[i]);
  // vertices of every plane
  for(int X=0;X<n;X++){vector<V3>P;for(int a=0;a<n;a++)for(int c=a+1;c<n;c++){if(a==X||c==X)continue;const V4&A=H[X],&B=H[a],&C=H[c];double bc[3]={B[1]*C[2]-B[2]*C[1],B[2]*C[0]-B[0]*C[2],B[0]*C[1]-B[1]*C[0]},ca[3]={C[1]*A[2]-C[2]*A[1],C[2]*A[0]-C[0]*A[2],C[0]*A[1]-C[1]*A[0]},ab[3]={A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]};double D=A[0]*bc[0]+A[1]*bc[1]+A[2]*bc[2];if(fabs(D)<1e-6)continue;V3 v;for(int z=0;z<3;z++)v[z]=-(A[3]*bc[z]+B[3]*ca[z]+C[3]*ab[z])/D;P.push_back(v);}
   int m=P.size();set<vector<bool>>seen;long loc=0,ls=0;map<int,int>gs;
   for(int a=0;a<m;a++)for(int c=a+1;c<m;c++)for(int s=0;s<4;s++){V3 d={P[c][0]-P[a][0],P[c][1]-P[a][1],P[c][2]-P[a][2]};double L=sqrt(dot3(&d[0],&d[0]));if(L<1e-6)continue;const V4&A=H[X];V3 u={(A[1]*d[2]-A[2]*d[1])/L,(A[2]*d[0]-A[0]*d[2])/L,(A[0]*d[1]-A[1]*d[0])/L};double t=1e-5*L;V3 q1=P[a],q2=P[c];for(int z=0;z<3;z++){q1[z]+=(s&1?t:-t)*u[z];q2[z]+=(s&2?t:-t)*u[z];}V3 e={q2[0]-q1[0],q2[1]-q1[1],q2[2]-q1[2]};double l=sqrt(dot3(&e[0],&e[0]));V3 w={(A[1]*e[2]-A[2]*e[1])/l,(A[2]*e[0]-A[0]*e[2])/l,(A[0]*e[1]-A[1]*e[0])/l};double w3=-dot3(&w[0],&q1[0]);
     vector<bool>g(m);double mn=1e9,mx=0;for(int z=0;z<m;z++){double x=dot3(&w[0],&P[z][0])+w3;g[z]=x>0;mn=min(mn,fabs(x));mx=max(mx,fabs(x));}if(mn<1e-9*mx)continue;if(!g[0])g.flip();if(!seen.insert(g).second)continue;
     Inst I;I.H=H;double sc=eps/max(1.,mx);V4 h={A[0]+sc*w[0],A[1]+sc*w[1],A[2]+sc*w[2],A[3]+sc*w3};I.H.push_back(h);U32 bx=1u<<X,by=1u<<n;loc++;all++;
     auto fixed=[&](U32 q)->int{bool thin=!(q&bx)!=!(q&by);if(thin||FR==2)return -1;U32 o=q&~by;int st=S.count(o);if(FR==1&&S.count(o)+S.count(o^bx)>=0){static thread_local int dummy;(void)dummy;return -2-st;}return st;};
     // FREE 1: cells having a facet on X are free, the others fixed
     function<int(U32)>fx=[&](U32 q)->int{int r=fixed(q);if(r>=-1)return r;return I.fid[X].count((q&~bx)|by)&&I.fid[X].count((q&~bx)&~by)?-1:-2-r;};
     if(!I.build(FR==1?fx:function<int(U32)>(fixed),[](int,int){return true;},1e-16)){bad++;continue;}vector<U32>out;int r=I.solve(100000,out,FR==2?200000:-1);if(r==0)lim++;if(r!=10)continue;sat++;ls++;
     FILE*o=fopen(fn,"a");fprintf(o,"%d",n+1);for(auto&h:I.H)fprintf(o," %.17g,%.17g,%.17g,%.17g",h[0],h[1],h[2],h[3]);fprintf(o," %d",(int)out.size());for(U32 q:out)fprintf(o," %u",q);fprintf(o,"\n");fclose(o);}
   printf("%s solid %d plane %d: %d vertices, %ld line types, %ld SAT (%.0f s)\n",argv[1],id,X,m,loc,ls,el());fflush(stdout);}}
 printf("total %ld types, %ld SAT, %ld degenerate, %ld limit, %.0f s\n",all,sat,bad,lim,el());}
