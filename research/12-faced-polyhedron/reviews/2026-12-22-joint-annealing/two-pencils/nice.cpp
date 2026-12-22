// Middle patterns with few strips: R rows, C columns, symmetric under the half-turn (SYM=2: also under transposition), no checkerboard corner,
// every inner grid line carries exactly one strip, every outer line one or two.  usage: nice R C SYM [print]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <string>
using namespace std;typedef unsigned long long U;
int main(int c,char**v){int R=atoi(v[1]),C=atoi(v[2]),s=atoi(v[3]),pr=c>4?atoi(v[4]):0;vector<vector<int>>orb;vector<int>id(R*C,-1);for(int i=0;i<R*C;i++)if(id[i]<0){vector<int>o={i};id[i]=orb.size();for(size_t k=0;k<o.size();k++){int r=o[k]/C,q=o[k]%C;vector<int>im={(R-1-r)*C+C-1-q};if(s==2)im.push_back(q*C+r);for(int z:im)if(id[z]<0){id[z]=orb.size();o.push_back(z);}}orb.push_back(o);}
 int n=orb.size();long cnt=0;map<int,long>h;for(U m=0;m<(1ull<<n);m++){auto a=[&](int r,int q){return r<0||q<0||r>=R||q>=C?0:(int)(m>>id[r*C+q]&1);};bool ok=true;for(int r=0;r+1<R&&ok;r++)for(int q=0;q+1<C&&ok;q++){int x=a(r,q),y=a(r,q+1),z=a(r+1,q),w=a(r+1,q+1);if(x==w&&y==z&&x!=y)ok=false;}if(!ok)continue;int two=0;
  for(int l=0;l<=C&&ok;l++){int k=0,p=0;for(int r=0;r<R;r++){int d=a(r,l)-a(r,l-1);if(d&&d!=p)k++;p=d;}if(k<1||k>((l==0||l==C)?2:1))ok=false;two+=k==2;}for(int l=0;l<=R&&ok;l++){int k=0,p=0;for(int q=0;q<C;q++){int d=a(l,q)-a(l-1,q);if(d&&d!=p)k++;p=d;}if(k<1||k>((l==0||l==R)?2:1))ok=false;two+=k==2;}
  if(!ok)continue;cnt++;h[two]++;if(pr){string t;for(int r=0;r<R;r++){for(int q=0;q<C;q++)t+=a(r,q)?'#':'.';t+='/';}printf("%s %d\n",t.c_str(),two);}}
 if(!pr){printf("%d x %d sym %d: %ld patterns; outer lines with two strips:",R,C,s,cnt);for(auto&x:h)printf(" %d:%ld",x.first,x.second);printf("\n");}}
