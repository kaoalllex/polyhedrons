// All simple arrangements of 9 planes, each once: every one-plane extension of every arrangement of 8 planes, brought to a canonical form.
// Canonical form: planes in the order of colours that do not depend on names (all orders of planes with equal colours are tried), sides chosen so that
// chi(0,1,2,e) for e > 2 and chi(0,1,3,4), chi(0,2,3,4), chi(1,2,3,4) are +; the least sign string of all these orders, for the arrangement and its mirror image (the mirror image is a change of all signs and is undone by the choice of sides).
// usage: planes9 LIST8 OUT THREADS [FROM TO]    LIST8: output of ../E-261223-08-all-solids-with-eight-faces/arrangements.cpp; OUT: 16 bytes for each arrangement, the canonical signs as a number, sorted
#include "arrangements.hpp"
#include <atomic>
#include <chrono>
#include <mutex>
#include <thread>
typedef unsigned __int128 u128;
static const int N = 9;
static u64 colours(const Cells &C, u64 *p) {
  int m = C.count; static thread_local vector<array<int16_t, MAXN>> nb; nb.resize(m); u64 c[100], d[100];
  for (int i = 0; i < m; i++) { int k = 0; for (int e = 0; e < N; e++) { nb[i][e] = C.at(C.rep[i] ^ 1 << e); k += nb[i][e] >= 0; } c[i] = mix(k + 77); }
  for (int r = 0; r < 4; r++) {
    fill(p, p + N, 0);
    for (int i = 0; i < m; i++) for (int e = 0; e < N; e++) if (int j = nb[i][e]; j > i) p[e] += mix(c[i] + c[j] + mix(c[i] ^ c[j]) * 3 + 11);
    for (int i = 0; i < m; i++) { u64 h = 0; for (int e = 0; e < N; e++) if (int j = nb[i][e]; j >= 0) h += mix(c[j] * 5 + mix(p[e]) + 13); d[i] = mix(c[i] * 7 + h); }
    memcpy(c, d, sizeof c);
  }
  fill(p, p + N, 0); for (int i = 0; i < m; i++) for (int e = 0; e < N; e++) if (int j = nb[i][e]; j > i) p[e] += mix(c[i] + c[j] + mix(c[i] ^ c[j]) * 3 + 11);
  return 0;
}
static u128 string_of(const OM &A, const int *o) {                             // o: plane with new name i
  int f[N], g = 1; auto x = [&](int a, int b, int c, int d) { return A.chi[o[a]][o[b]][o[c]][o[d]]; };
  // sides f and global sign g: g f0 f1 f2 fe x(0,1,2,e) = +, g f_a f_b f3 f4 x(a,b,3,4) = + for the pairs of 0, 1, 2
  // products of the last three equations give f0 f1, f0 f2, f1 f2 up to the common factor t = g f3 f4: f0 f1 = t x01 and so on, so t = x01 x02 x12 (product of the three left sides is 1 = t^3 x01 x02 x12)
  int x01 = x(0, 1, 3, 4), x02 = x(0, 2, 3, 4), x12 = x(1, 2, 3, 4), t = x01 * x02 * x12; f[0] = 1; f[1] = t * x01; f[2] = t * x02;
  // g f0 f1 f2 f3 x0123 = +, g f0 f1 f2 f4 x0124 = +: product f3 f4 = x0123 x0124, so g = t f3 f4
  int z = f[0] * f[1] * f[2]; g = t * x(0, 1, 2, 3) * x(0, 1, 2, 4); for (int e = 3; e < N; e++) f[e] = g * z * x(0, 1, 2, e);
  u128 k = 0; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) for (int d = c + 1; d < N; d++) k = k << 1 | (g * f[a] * f[b] * f[c] * f[d] * x(a, b, c, d) > 0);
  return k;
}
static u128 canonical(const OM &A) {
  Cells C; C.make(A); u64 p[N]; colours(C, p); int o[N]; for (int i = 0; i < N; i++) o[i] = i; sort(o, o + N, [&](int a, int b) { return p[a] < p[b]; });
  u128 best = ~u128(0); vector<pair<int, int>> cls; for (int i = 0; i < N;) { int j = i; while (j < N && p[o[j]] == p[o[i]]) j++; cls.push_back({i, j}); i = j; }
  function<void(size_t)> go = [&](size_t k) { if (k == cls.size()) { best = min(best, string_of(A, o)); return; } auto [i, j] = cls[k]; if (j - i == 1) return go(k + 1); sort(o + i, o + j); do { int keep[N]; memcpy(keep, o, sizeof keep); go(k + 1); memcpy(o, keep, sizeof keep); } while (next_permutation(o + i, o + j)); };
  go(0); return best;
}
struct H { size_t operator()(u128 x) const { return mix(u64(x) ^ mix(u64(x >> 64))); } };
int main(int argc, char **a) {
  vector<OM> R; FILE *f = fopen(a[1], "r"); char line[1000]; while (fgets(line, 1000, f)) { OM A; A.n = 8; memset(A.chi, 0, sizeof A.chi); const char *s = line; for (int x = 0; x < 8; x++) for (int b = x + 1; b < 8; b++) for (int c = b + 1; c < 8; c++) for (int d = c + 1; d < 8; d++) A.set(x, b, c, d, *s++ == '+' ? 1 : -1); R.push_back(A); } fclose(f);
  int from = argc > 4 ? atoi(a[4]) : 0, to = argc > 5 ? atoi(a[5]) : R.size(); static unordered_set<u128, H> set[256]; static mutex mu[256]; atomic<int> next(from); atomic<long> all(0); auto t0 = chrono::steady_clock::now(); vector<thread> T;
  for (int t = 0; t < atoi(a[3]); t++) T.emplace_back([&] { OM B; for (int i; (i = next++) < to;) { Extender E(R[i]); B = R[i]; B.n = 9; long k = 0; E.run([&](const vector<int8_t> &v) { k++; for (size_t j = 0; j < E.tri.size(); j++) B.set(E.tri[j][0], E.tri[j][1], E.tri[j][2], 8, v[j]); u128 c = canonical(B); int h = H()(c) >> 56; lock_guard<mutex> g(mu[h]); set[h].insert(c); }); all += k; } });
  for (auto &t : T) t.join(); vector<u128> out; for (auto &s : set) out.insert(out.end(), s.begin(), s.end()); sort(out.begin(), out.end());
  printf("%ld extensions of %d arrangements, %zu different arrangements of nine planes, %.1f s\n", all.load(), to - from, out.size(), chrono::duration<double>(chrono::steady_clock::now() - t0).count());
  f = fopen(a[2], "wb"); fwrite(out.data(), sizeof(u128), out.size(), f); fclose(f);
}
