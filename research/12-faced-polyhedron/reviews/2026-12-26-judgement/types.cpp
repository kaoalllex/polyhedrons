// Counts of types with exact names (canon.hpp) instead of fingerprints.
// types count FILE      sets of planes in FILE (core coordinates, half-turn 0 2, 1 3, 4 5, ..., x last): types with and without their half-turn, compared with the fingerprints; any number of planes
// types closure FRAMES OUT      11 planes: ../2026-12-26-hub/closure.cpp again; every arrangement met goes to OUT as "number solids from by signs" (number 0: no solid)
#include "../2026-12-25-blocks/blocks.hpp"
#include "canon.hpp"
static const int N = PLANES; static Search<N> X; static Cells ce; static int im(int i) { return (N & 1) && i == N - 1 ? i : i ^ 1; }
// the three-term relations: no two planes a, b with all three products of one sign
static bool arrangement(const OM &A) { for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) { vector<int> r; for (int i = 0; i < N; i++) if (i != a && i != b) r.push_back(i); auto &L = A.chi[a][b]; const int m = r.size(); for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) for (int k = j + 1; k < m; k++) for (int l = k + 1; l < m; l++) { int x = L[r[i]][r[j]] * L[r[k]][r[l]], y = -L[r[i]][r[k]] * L[r[j]][r[l]], z = L[r[i]][r[l]] * L[r[j]][r[k]]; if (x == y && y == z) return false; } } return true; }
static int solids(const OM &M) { array<int, N> g; for (int i = 0; i < N; i++) g[i] = im(i); int n = 0; X.gens = {g}; X.limit = 0; X.nodes = 0; X.cut = X.halt = false; X.all(M, [&](const Search<N>::St &st) { auto r = X.test(M, st.I); n += r.discs && r.corners && r.bounded; }); return n; }
static int count(const char *f) {
  ifstream in(f); string line, last; map<string, ::set<u64>> A; map<string, int> B; map<u64, ::set<string>> H; int n = 0; vector<int> turn = {2, 3, 0, 1}; for (int i = 4; i < N; i++) turn.push_back(im(i));
  while (getline(in, line)) { string p = line.substr(0, line.find('|')); if (p == last) continue; last = p; Line l; OM M; if (!readline(line, l) || !make(l.P, N, M)) continue; n++; string x = canon(M); ce.make(M); u64 h = fingerprint(ce); A[x].insert(h); H[h].insert(x); B[canon(M, turn)]++; }
  int split = 0, joined = 0, twice = 0; for (auto &[x, h] : A) split += h.size() > 1; for (auto &[h, x] : H) joined += x.size() > 1; for (auto &[x, c] : B) twice += c > 1;
  printf("%d sets of planes: %zu types with their half-turn (%d of them met more than once), %zu types; fingerprints that split a type %d, that join two %d\n", n, B.size(), twice, A.size(), split, joined); return 0; }
static int closure(const char *frames, const char *file) {
  struct T { OM M; }; static vector<T> L; ifstream in(frames); FILE *out = fopen(file, "w"); string line; map<string, int> name; map<u64, ::set<string>> prints; const char *nm = "EeCcAaBbDdF"; const int full = (N - 1) * (N - 2) * (N - 3) / 6 + (N - 1) * (N - 2) / 2 + N;
  auto put = [&](const OM &M, int id, int s, size_t from, string by) { string z; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int l = k + 1; l < N; l++) z += M.chi[i][j][k][l] > 0 ? '+' : '-'; fprintf(out, "%d %d %zu %s %s\n", id, s, from, by.c_str(), z.c_str()); };
  while (getline(in, line)) { stringstream ss(line); int t; ss >> t; vector<V> K; string w; while (ss >> w) { V v; sscanf(w.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]); K.push_back(v); } T q; if (!make(K, N, q.M)) return 1; string h = canon(q.M); name[h] = L.size(); ce.make(q.M); prints[fingerprint(ce)].insert(h); put(q.M, L.size() + 1, solids(q.M), 0, "-"); L.push_back(q); }
  const size_t known = L.size(); long differ = 0, others = 0; ::set<string> near;
  for (size_t t = 0; t < L.size(); t++) for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int l = k + 1; l < N; l++) {
    array<int, 4> q = {i, j, k, l}, r0 = {im(i), im(j), im(k), im(l)}, r = r0; sort(r.begin(), r.end()); if (r < q) continue; OM M = L[t].M; int s = M.chi[i][j][k][l], u = M.chi[r0[0]][r0[1]][r0[2]][r0[3]]; M.set(i, j, k, l, -s); if (r != q) M.set(r0[0], r0[1], r0[2], r0[3], -u);
    ce.make(M); bool ok = arrangement(M); differ += ok != (ce.count == full); if (!ok) continue; string h = canon(M), by = {nm[i], nm[j], nm[k], nm[l]}; prints[fingerprint(ce)].insert(h); if (t < known && !(name.count(h) && name[h] >= 0 && name[h] < int(known))) near.insert(h); if (name.count(h)) continue;
    int n = solids(M); if (n) { name[h] = L.size(); L.push_back({M}); } else name[h] = -1, others++; put(M, n ? L.size() : 0, n, t + 1, by); }
  int joined = 0; for (auto &[h, s] : prints) joined += s.size() > 1; fclose(out);
  printf("types with a solid %zu, %zu of them known; types without a solid %ld; types next to the known ones %zu; fingerprints that join two types %d; the two tests for an arrangement differ %ld times\n", L.size(), known, others, near.size(), joined, differ); return 0; }
int main(int c, char **a) { if (c > 2 && string(a[1]) == "count") return count(a[2]); if (c > 3 && string(a[1]) == "closure" && N == 11) return closure(a[2], a[3]); return 1; }
