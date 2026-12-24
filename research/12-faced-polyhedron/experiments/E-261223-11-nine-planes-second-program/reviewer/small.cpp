// Pass the same seven- and eight-plane text lists to the second search.
#define main driver
#include "../second.cpp"
#undef main

int main() {
  char signs[80];
  int index = 0;
  while (scanf("%79s", signs) == 1) {
    OM a{};
    a.n = strlen(signs) == 35 ? 7 : 8;
    int i = 0;
    for (int p = 0; p < a.n; ++p) for (int q = p+1; q < a.n; ++q)
      for (int r = q+1; r < a.n; ++r) for (int s = r+1; s < a.n; ++s)
        a.set(p,q,r,s,signs[i++] == '+' ? 1 : -1);
    Test t{};
    t.make(a);
    t.run();
    if (t.viable) printf("%d %ld %ld\n",index,t.viable,t.viableFinite);
    ++index;
  }
}
