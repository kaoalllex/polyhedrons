// Independent check of what the two searches for nine faces share: the list of arrangements of nine planes, and the cells that are made from its signs.
// Nothing of arrangements.hpp or planes9.cpp is used here.  The shared code is called in part 3 only, as the object under test (shared_cells.cpp).
//
// n planes in general position (vectors v_0, ..., v_(n-1) in R^4) are described by the signs x(a, b, c, d) of the determinants of four of them, a < b < c < d.
// These signs satisfy the three-term Grassmann-Pluecker relations (GP): for planes a, b and four others c, d, e, f the three numbers
//     x(a,b,c,d) x(a,b,e,f),   - x(a,b,c,e) x(a,b,d,f),   x(a,b,c,f) x(a,b,d,e)
// are not all equal, because the products of the determinants have the sum 0.  A sign map is any solution of all these relations.
// Two sign maps are equivalent if new names, turning planes over and a change of all signs lead from one to the other.  A type is a class of equivalent maps.
//
// Part 1. All types of 5 to 8 planes.  Every type of n planes is extended by one more plane in all ways that satisfy GP; an exact canonical form removes doubles.
//   Canonical form: take any two planes a, b, then the others in the order in which they cut the line of a and b, from any start and in both directions (2 (n - 2) orders).
//   Turning over is removed by linear algebra over two elements.  The least sign string of all these orders is the form; the number of orders that give it is the number of symmetries.
//   So the number of maps with named planes, up to turning over and a change of all signs, is R(n) = sum of n! / symmetries, and R(n + 1) = sum of n! / symmetries * extensions / 2.
// Part 2. The list of nine planes: every entry satisfies GP, all forms are different, and the sum of 9! / symmetries is R(9).  R(9) comes from part 1 only, so no type can be missing.
// Part 3. For every entry: the cells of the shared code are exactly the side patterns q for which no five planes have a dependency with the signs of q or of -q (Gordan's theorem).
//
// build: clang++ -O3 -march=native -std=c++17 -I ../E-261223-10-all-arrangements-of-nine-planes -o shared_check shared_check.cpp shared_cells.cpp
// usage: shared_check LIST9 THREADS        SPOIL=drop, copy, sign or cells: one entry is left out, replaced by a renamed copy of another one, gets one wrong sign, or one cell is taken away; the check has to fail then
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <mutex>
#include <string>
#include <thread>
#include <vector>
int shared_cells(unsigned __int128 key, unsigned long long *out);                 // shared_cells.cpp, the object under test
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static const int MAX = 9;
struct Map { int n; int8_t x[MAX][MAX][MAX][MAX]; };                            // x for every order of the four planes; 0 if a plane is repeated

static void put(Map &m, int a, int b, int c, int d, int s) {
  int v[4] = {a, b, c, d}, p[4] = {0, 1, 2, 3};
  do {
    int odd = 0; for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) odd ^= p[i] > p[j];
    m.x[v[p[0]]][v[p[1]]][v[p[2]]][v[p[3]]] = odd ? -s : s;
  } while (std::next_permutation(p, p + 4));
}
static Map unpack(int n, u128 key) {                                             // the first quadruple in alphabetical order is the highest bit, 1 is +
  Map m; m.n = n; memset(m.x, 0, sizeof m.x); int bit = n * (n - 1) * (n - 2) * (n - 3) / 24;
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) put(m, a, b, c, d, key >> --bit & 1 ? 1 : -1);
  return m;
}
static bool relations(const Map &m) {
  int n = m.n;
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
    int o[MAX], k = 0; for (int i = 0; i < n; i++) if (i != a && i != b) o[k++] = i;
    for (int c = 0; c < k; c++) for (int d = c + 1; d < k; d++) for (int e = d + 1; e < k; e++) for (int f = e + 1; f < k; f++) {
      const auto &y = m.x[a][b];
      int s = y[o[c]][o[d]] * y[o[e]][o[f]] - y[o[c]][o[e]] * y[o[d]][o[f]] + y[o[c]][o[f]] * y[o[d]][o[e]];
      if (s == 3 || s == -3) return false;
    }
  }
  return true;
}

// ---- canonical form
struct Shape {                                                                   // quadruples in alphabetical order; how to undo turning over and the change of all signs
  int n, m = 0, q[126][4], basis[126]; unsigned need[126];                       // basis: number of a free quadruple or -1; need: the free quadruples whose characters add up to this one
  Shape(int n) : n(n) {
    std::vector<std::array<unsigned, 2>> rows; int free = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) {
      q[m][0] = a; q[m][1] = b; q[m][2] = c; q[m][3] = d; unsigned v = 1u << a | 1u << b | 1u << c | 1u << d | 1u << n, sum = 0;
      for (auto &r : rows) if (v & (r[0] & -r[0])) { v ^= r[0]; sum ^= r[1]; }
      if (v) { basis[m] = free; need[m] = 0; rows.push_back({v, sum ^ 1u << free++}); } else { basis[m] = -1; need[m] = sum; }
      m++;
    }
    if (free != n) { fprintf(stderr, "rank\n"); exit(1); }
  }
};
struct Form { u128 key; int symmetries; };
static Form canonical(const Map &m, const Shape &S) {
  int n = m.n, k = n - 2, best[126], count = 0; bool have = false;
  for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) if (b != a) {
    const auto &y = m.x[a][b]; int o[MAX], line[MAX], t = 0; for (int i = 0; i < n; i++) if (i != a && i != b) o[t++] = i;
    // on the line of a and b: turn the others so that all are positive at the point of o[0]; then "i before j" is y(i, j) > 0
    line[0] = o[0]; unsigned used = 1;
    for (int i = 1; i < k; i++) { int before = 1; for (int j = 1; j < k; j++) if (j != i && y[o[0]][o[i]] * y[o[0]][o[j]] * y[o[j]][o[i]] > 0) before++; line[before] = o[i]; used |= 1u << before; }
    if (used != (1u << k) - 1) { fprintf(stderr, "no order on a line\n"); exit(1); }
    for (int start = 0; start < k; start++) for (int dir = 1; dir < k; dir += k - 2) {      // dir = 1 forwards, k - 1 backwards
      int L[MAX] = {a, b}; for (int i = 0, at = start; i < k; i++, at = (at + dir) % k) L[2 + i] = line[at];
      unsigned free = 0; bool less = !have; int s = 0;
      for (; s < S.m; s++) {
        const int *q = S.q[s]; int minus = m.x[L[q[0]]][L[q[1]]][L[q[2]]][L[q[3]]] < 0, v = 0;
        if (S.basis[s] >= 0) free |= unsigned(minus) << S.basis[s]; else v = minus ^ (__builtin_popcount(free & S.need[s]) & 1);
        if (!less) { if (v > best[s]) break; if (v < best[s]) less = true; }
        if (less) best[s] = v;
      }
      if (s < S.m) continue;
      if (less) { have = true; count = 1; } else count++;
    }
  }
  u128 key = 0; for (int s = 0; s < S.m; s++) key = key << 1 | unsigned(!best[s]);
  return {key, count};
}

// ---- all ways to add one plane: the unknowns are x(a, b, c, new) for the triples of old planes
struct Extensions {
  int n, t = 0, id[MAX][MAX][MAX], tri[56][3]; const Map &m;
  struct Rule { int u, w, su, sw, sv; };                                         // not all of su * x(u), sw * x(w), sv * x(this) are equal
  std::vector<Rule> rules[56]; int8_t val[56]; long solutions = 0;
  int parity(int a, int b, int c) const { return ((a > b) + (a > c) + (b > c)) & 1 ? -1 : 1; }
  Extensions(const Map &m) : n(m.n), m(m) {
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) { int p[3] = {a, b, c}; do id[p[0]][p[1]][p[2]] = t; while (std::next_permutation(p, p + 3)); tri[t][0] = a; tri[t][1] = b; tri[t][2] = c; t++; }
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = 0; c < n; c++) for (int d = c + 1; d < n; d++) for (int e = d + 1; e < n; e++) {
      if (c == a || c == b || d == a || d == b || e == a || e == b) continue;    // GP for a, b and c, d, e, new
      int i[3] = {id[a][b][e], id[a][b][d], id[a][b][c]}, s[3] = {m.x[a][b][c][d] * parity(a, b, e), -m.x[a][b][c][e] * parity(a, b, d), m.x[a][b][d][e] * parity(a, b, c)};
      for (int k = 0; k < 3; k++) rules[i[k]].push_back({i[(k + 1) % 3], i[(k + 2) % 3], s[(k + 1) % 3], s[(k + 2) % 3], s[k]});
    }
    memset(val, 0, sizeof val);
  }
  bool set(int v, int s, std::vector<int> &trail) {
    size_t at = trail.size(); val[v] = s; trail.push_back(v);
    for (; at < trail.size(); at++) { int z = trail[at]; for (const Rule &r : rules[z]) {
      int me = r.sv * val[z], a = r.su * val[r.u], b = r.sw * val[r.w];
      if (a == me && b == me) return false;
      if (a == me && !b) { val[r.w] = -me * r.sw; trail.push_back(r.w); } else if (b == me && !a) { val[r.u] = -me * r.su; trail.push_back(r.u); } } }
    return true;
  }
  bool rest() const {                                                            // GP for a, new and c, d, e, f
    for (int a = 0; a < n; a++) { int o[MAX], k = 0; for (int i = 0; i < n; i++) if (i != a) o[k++] = i; int y[MAX][MAX];
      for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++) y[i][j] = val[id[a][o[i]][o[j]]] * parity(a, o[i], o[j]);
      for (int c = 0; c < k; c++) for (int d = c + 1; d < k; d++) for (int e = d + 1; e < k; e++) for (int f = e + 1; f < k; f++) { int s = y[c][d] * y[e][f] - y[c][e] * y[d][f] + y[c][f] * y[d][e]; if (s == 3 || s == -3) return false; } }
    return true;
  }
  template <class F> void go(int v, std::vector<int> &trail, F &found) {
    while (v < t && val[v]) v++;
    if (v == t) { if (rest()) { solutions++; found(); } return; }
    for (int s = 1; s >= -1; s -= 2) { size_t keep = trail.size(); if (set(v, s, trail)) go(v + 1, trail, found); while (trail.size() > keep) { val[trail.back()] = 0; trail.pop_back(); } }
  }
  template <class F> long run(F found) { std::vector<int> trail; go(0, trail, found); return solutions; }
  Map extended() const { Map e = m; e.n = n + 1; for (int i = 0; i < t; i++) put(e, tri[i][0], tri[i][1], tri[i][2], n, val[i]); return e; }
};

static long factorial(int n) { return n < 2 ? 1 : n * factorial(n - 1); }
template <class F> static void parallel(int threads, long count, long step, F work) {
  std::atomic<long> next(0); std::vector<std::thread> T;
  for (int i = 0; i < threads; i++) T.emplace_back([&] { for (long a; (a = next.fetch_add(step)) < count;) work(a, std::min(a + step, count)); });
  for (auto &t : T) t.join();
}

int main(int argc, char **argv) {
  if (argc != 3) { fprintf(stderr, "usage: shared_check LIST9 THREADS\n"); return 2; }
  char *end; long threads = strtol(argv[2], &end, 10); if (*end || end == argv[2] || threads < 1 || threads > 256) { fprintf(stderr, "THREADS has to be a number from 1 to 256\n"); return 2; } std::string spoil = getenv("SPOIL") ? getenv("SPOIL") : ""; bool ok = true;
  // part 1
  std::vector<Form> types = {canonical(unpack(5, 31), Shape(5))}; long R = factorial(5) / types[0].symmetries; printf("5 planes: 1 type, %ld named\n", R); ok &= R == 1;
  for (int n = 5; n < 9; n++) {
    std::atomic<long> named(0), all(0); std::map<u128, int> next; std::mutex lock; Shape S(n + 1);
    parallel(threads, types.size(), 1, [&](long i, long) {
      Map m = unpack(n, types[i].key); Extensions E(m); std::map<u128, int> mine;
      long k = n < 8 ? E.run([&] { Form f = canonical(E.extended(), S); mine[f.key] = f.symmetries; }) : E.run([] {});
      if (k & 1) { fprintf(stderr, "odd number of extensions\n"); exit(1); }
      named += factorial(n) / types[i].symmetries * (k / 2); all += k / 2; std::lock_guard<std::mutex> g(lock); next.insert(mine.begin(), mine.end()); });
    R = named;
    if (n == 8) { printf("9 planes: %ld named, from %ld extensions of the types of 8 planes (counted, not stored)\n", R, all.load()); break; }
    types.clear(); long sum = 0; for (auto &[k, s] : next) { types.push_back({k, s}); sum += factorial(n + 1) / s; }
    printf("%d planes: %zu types, %ld named; sum over the types %ld\n", n + 1, types.size(), R, sum); fflush(stdout); ok &= sum == R && R > 0;
  }
  // parts 2 and 3
  std::vector<u128> list; FILE *f = fopen(argv[1], "rb"); if (!f) { fprintf(stderr, "no list\n"); return 2; }
  long bytes = fseek(f, 0, SEEK_END) ? -1 : ftell(f); if (bytes <= 0 || bytes % 16) { fprintf(stderr, "the list is empty, no file, or ends inside an entry\n"); return 2; }
  list.resize(bytes / 16); rewind(f); if (fread(list.data(), 16, list.size(), f) != list.size() || fclose(f)) { fprintf(stderr, "the list cannot be read\n"); return 2; }
  for (u128 k : list) if (k >> 126) { fprintf(stderr, "an entry has more than 126 signs\n"); return 2; }
  if (!spoil.empty() && (list.size() < 4000001 || (spoil != "drop" && spoil != "copy" && spoil != "sign" && spoil != "cells"))) { fprintf(stderr, "SPOIL is drop, copy, sign or cells and needs a list with 4,000,001 entries or more\n"); return 2; }
  if (spoil == "drop") list.erase(list.begin() + 4000000);
  if (spoil == "sign") list[4000000] ^= u128(1) << 77;
  if (spoil == "copy") { Map m = unpack(9, list[123456]); u128 k = 0; int p[9] = {4, 7, 1, 0, 8, 2, 6, 3, 5}, t[9] = {1, -1, -1, 1, 1, -1, 1, -1, 1}; for (int a = 0; a < 9; a++) for (int b = a + 1; b < 9; b++) for (int c = b + 1; c < 9; c++) for (int d = c + 1; d < 9; d++) k = k << 1 | unsigned(t[a] * t[b] * t[c] * t[d] * m.x[p[a]][p[b]][p[c]][p[d]] > 0); list[4000000] = k; }
  static std::array<u64, 8> kill[126][32]; int five[126][5], z = 0;                   // the patterns q that agree with a dependency (or with its opposite) on five planes
  for (int s = 0; s < 512; s++) if (__builtin_popcount(s) == 5) { int k = 0; for (int i = 0; i < 9; i++) if (s >> i & 1) five[z][k++] = i;
    for (int y = 0; y < 32; y++) { kill[z][y].fill(0); for (int q = 0; q < 512; q++) { int r = 0; for (int i = 0; i < 5; i++) r |= (q >> five[z][i] & 1) << i; if (r == y || r == (y ^ 31)) kill[z][y][q >> 6] |= 1ull << (q & 63); } } z++; }
  std::vector<u128> forms(list.size()); std::atomic<long> named(0), broken(0), wrong(0), symmetric(0); Shape S(9);
  parallel(threads, list.size(), 5000, [&](long from, long to) { long sum = 0;
    for (long i = from; i < to; i++) {
      Map m = unpack(9, list[i]); if (!relations(m)) { broken++; forms[i] = i; continue; }
      Form g = canonical(m, S); forms[i] = g.key; sum += factorial(9) / g.symmetries; symmetric += g.symmetries > 1;
      std::array<u64, 8> theirs, none; none.fill(0); int cells = shared_cells(list[i], theirs.data()); if (spoil == "cells" && i == 4000000) theirs[3] &= theirs[3] - 1;
      for (int k = 0; k < 126; k++) { const int *v = five[k]; int y = 0; for (int j = 0; j < 5; j++) { int w[4], h = 0; for (int l = 0; l < 5; l++) if (l != j) w[h++] = v[l]; if (m.x[w[0]][w[1]][w[2]][w[3]] * (j & 1 ? -1 : 1) > 0) y |= 1 << j; } for (int j = 0; j < 8; j++) none[j] |= kill[k][y][j]; }
      bool same = cells == 186; for (int j = 0; j < 8; j++) same &= theirs[j] == u64(~none[j]); wrong += !same;
    }
    named += sum; });
  std::sort(forms.begin(), forms.end()); long doubles = 0; for (size_t i = 1; i < forms.size(); i++) doubles += forms[i] == forms[i - 1];
  printf("list: %zu entries, %ld break a relation, %ld doubles, %ld with a symmetry; sum over the entries %ld, wanted %ld\n", list.size(), broken.load(), doubles, symmetric.load(), named.load(), R);
  printf("cells of the shared code: wrong for %ld entries\n", wrong.load());
  ok &= !broken && !doubles && named == R && R > 0 && !wrong; puts(ok ? "ALL RIGHT: every type of nine planes is in the list exactly once, and its cells are right" : "FAILED"); return !ok;
}
