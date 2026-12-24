// Compile with -std=c++17 -O3 and -I pointing to the first experiment.
#include "search.hpp"
#include <iostream>

template<int N> int check(const string &signs) {
  static Search<N> x;
  OM a = read_om(N, signs.c_str());
  set<int> want;
  for (int q; cin >> q;) want.insert(q);
  int total = 0, matches = 0;
  for (int l = 0; l < (N == 9 ? 36 : 1); ++l) {
    x.open = N == 9 ? 1ULL << l : 0;
    x.all(a, [&](const auto &s) {
      auto r = x.test(a, s.I);
      if (!r.discs || !r.corners || !r.bounded) return;
      ++total;
      set<int> keep, opposite;
      for (int j = 0; j < x.NC; ++j) if (s.I.has(j)) {
        keep.insert(x.mask[j]);
        opposite.insert(x.mask[j ^ 1]);
      }
      if (keep == want || opposite == want) {
        ++matches;
        cout << N << " planes, " << r.pairs << " pairs, " << r.vertices
             << " vertices, genus " << r.genus2/2 << ", open mask " << x.open << endl;
      }
    });
  }
  cout << matches << " exact matches among " << total << " passing sets" << endl;
  return matches != 1;
}

int main() {
  string signs;
  cin >> signs;
  return signs.size() == 126 ? check<9>(signs) : check<10>(signs);
}
