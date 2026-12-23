// One more plane x repairs a near-solid.  Cut: below x some solid cells that x cuts are emptied.  Glue: above x some empty cells that x cuts are filled.  Nothing else changes.
// usage: rep MODE FILE FROM STEP SAMPLES SEED    MODE C2: x = -+(a + c) +- y (b + d), all places; MODE 1: SAMPLES random planes x.  FILE: lines "n planes | h | solid cells" of fa.cpp, masks of planes 0..n-1 (0..3 = a, b, c, d)
// output: the solids with n + 1 faces in the same format; environment MISS = m also prints how many pairs are left when at most m are missing
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std; typedef array<double,4> V4; typedef uint32_t M; typedef uint64_t u64;
static int n, N; static vector<V4> P; static V4 h; static vector<uint8_t> S0, st; static vector<uint32_t> ex; static uint32_t stamp = 0; static vector<int16_t> rid[18];
struct Seg { int p, q, rp0, rp1, rq0, rq1; }; struct Vert { int p, q, r; M m; }; static vector<M> cells, facet[18]; static vector<Seg> seg; static vector<Vert> ver;
static V4 cross(const V4 &a, const V4 &b, const V4 &c) { double w[6] = {a[0]*b[1]-a[1]*b[0], a[0]*b[2]-a[2]*b[0], a[0]*b[3]-a[3]*b[0], a[1]*b[2]-a[2]*b[1], a[1]*b[3]-a[3]*b[1], a[2]*b[3]-a[3]*b[2]};
  return {w[3]*c[3]-w[4]*c[2]+w[5]*c[1], -(w[1]*c[3]-w[2]*c[2]+w[5]*c[0]), w[0]*c[3]-w[2]*c[1]+w[4]*c[0], -(w[0]*c[2]-w[1]*c[1]+w[3]*c[0])}; }
static double dot(const V4 &a, const V4 &b) { return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]; }
struct Pt { int p, q, r; V4 v; M m; }; static vector<Pt> old;                         // corners of the n planes with the signs of the others (first lift)
static bool prepare() { old.clear(); for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) for (int r = q + 1; r < n; r++) { Pt o = {p, q, r, cross(P[p], P[q], P[r]), 0}; double l = 1e-12 * (fabs(o.v[0])+fabs(o.v[1])+fabs(o.v[2])+fabs(o.v[3])); for (int t = 0; t < n; t++) if (t != p && t != q && t != r) { double y = dot(P[t], o.v); if (fabs(y) <= l) return false; if (y > 0) o.m |= 1u << t; } old.push_back(o); } return true; }
// the arrangement of all N planes near the solid: corners with at least one solid or free cell around them are enough, but all are kept for simplicity
static bool build() { uint32_t s = ++stamp; cells.clear(); seg.clear(); ver.clear(); for (int p = 0; p < N; p++) facet[p].clear(); const V4 &x = P[n]; M full = (1u << N) - 1;
  auto put = [&](int p, int q, int r, M m) { M z = 1u<<p|1u<<q|1u<<r; for (int lift = 0; lift < 2; lift++) { M b = lift ? full & ~m & ~z : m; ver.push_back({p, q, r, b}); for (int o = 0; o < 8; o++) { M c = b | (o & 1 ? 1u<<p : 0) | (o & 2 ? 1u<<q : 0) | (o & 4 ? 1u<<r : 0); if (ex[c] != s) { ex[c] = s; cells.push_back(c); } } } };
  for (auto &o : old) { double y = dot(x, o.v); if (fabs(y) <= 1e-12 * (fabs(o.v[0])+fabs(o.v[1])+fabs(o.v[2])+fabs(o.v[3])) * (fabs(x[0])+fabs(x[1])+fabs(x[2])+fabs(x[3]))) return false; put(o.p, o.q, o.r, o.m | (y > 0 ? 1u << n : 0)); }
  for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) { V4 v = cross(P[p], P[q], x); M m = 0; double l = 1e-12 * (fabs(v[0])+fabs(v[1])+fabs(v[2])+fabs(v[3])); for (int t = 0; t < n; t++) if (t != p && t != q) { double y = dot(P[t], v); if (fabs(y) <= l) return false; if (y > 0) m |= 1u << t; } put(p, q, n, m); }
  return true; }
static void lists() { uint32_t s = stamp; for (M c : cells) for (int p = 0; p < N; p++) if (!(c >> p & 1) && ex[c | 1u << p] == s) { rid[p][c] = facet[p].size(); facet[p].push_back(c); }
  static uint32_t tk[1 << 16], ts[1 << 16], ss = 0; ss++; auto id = [&](int p, M y) { return ex[y] == s && ex[y | 1u << p] == s ? rid[p][y] : -1; };
  for (auto &v : ver) { int t[3] = {v.p, v.q, v.r}; for (int k = 0; k < 3; k++) { int p = t[(k + 1) % 3], q = t[(k + 2) % 3], r = t[k]; if (p > q) swap(p, q); for (int o = 0; o < 2; o++) { M m = v.m | (o ? 1u << r : 0); u64 key = u64(m) << 10 | p << 5 | q; uint32_t kk = key * 0x9E3779B97F4A7C15ULL >> 48, tag = m << 8 ^ p * 17 + q; tag = uint32_t(key ^ key >> 32); while (ts[kk] == ss && tk[kk] != tag) kk = (kk + 1) & 65535; if (ts[kk] == ss) continue; ts[kk] = ss; tk[kk] = tag;
        seg.push_back({p, q, id(p, m), id(p, m | 1u<<q), id(q, m), id(q, m | 1u<<p)}); } } } }
struct En { int miss, comp, hole, bad; }; static vector<pair<int,int>> missing;
static En energy() { static vector<int> uf[18]; static vector<uint8_t> on[18]; static uint8_t have[18][18]; memset(have, 0, sizeof have); int cnt[18], uni[18], ine[18], inv[18]; 
  for (int p = 0; p < N; p++) { cnt[p] = uni[p] = ine[p] = inv[p] = 0; const auto &f = facet[p]; uf[p].resize(f.size()); on[p].resize(f.size()); for (size_t i = 0; i < f.size(); i++) { on[p][i] = st[f[i] | 1u << p] && !st[f[i]]; uf[p][i] = i; cnt[p] += on[p][i]; } }
  auto find = [&](int p, int x) { while (uf[p][x] != x) x = uf[p][x] = uf[p][uf[p][x]]; return x; };
  for (auto &t : seg) { bool p0 = t.rp0 >= 0 && on[t.p][t.rp0], p1 = t.rp1 >= 0 && on[t.p][t.rp1], q0 = t.rq0 >= 0 && on[t.q][t.rq0], q1 = t.rq1 >= 0 && on[t.q][t.rq1];
    if (p0 && p1) { ine[t.p]++; int x = find(t.p, t.rp0), y = find(t.p, t.rp1); if (x != y) { uf[t.p][x] = y; uni[t.p]++; } } if (q0 && q1) { ine[t.q]++; int x = find(t.q, t.rq0), y = find(t.q, t.rq1); if (x != y) { uf[t.q][x] = y; uni[t.q]++; } } if (p0 + p1 + q0 + q1 == 2 && p0 != p1) have[t.p][t.q] = 1; }
  En r = {0, 0, 0, 0}; for (auto &v : ver) { M A = 1u<<v.p, B = 1u<<v.q, C = 1u<<v.r, m = v.m; int f0=st[m], f1=st[m|A], f2=st[m|B], f4=st[m|C], f3=st[m|A|B], f5=st[m|A|C], f6=st[m|B|C], f7=st[m|A|B|C]; if (f3 && f5 && f6 && !f1 && !f2 && !f4) r.bad++; if (f1 && !f0 && !f2 && !f4 && f7 && !f6 && f3 && f5) inv[v.p]++; if (f2 && !f0 && !f1 && !f4 && f7 && !f5 && f3 && f6) inv[v.q]++; if (f4 && !f0 && !f1 && !f2 && f7 && !f3 && f5 && f6) inv[v.r]++; }
  missing.clear(); for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) if (!have[p][q]) { r.miss++; missing.push_back({p, q}); } for (int p = 0; p < N; p++) { int c = cnt[p] - uni[p], chi = cnt[p] - ine[p] + inv[p]; r.comp += c ? c - 1 : 1; r.hole += c - chi; } return r; }
static long tried = 0, evals = 0; static int bestmiss = 99;
// all ideals of free cells; cut: free = solid cells with x -, that x cuts; glue: empty cells with x +
template <class F> static void repairs(bool glue, long limit, F found) { uint32_t s = stamp; M X = 1u << n; vector<M> fr; static vector<int16_t> no; if (no.empty()) no.assign(size_t(1) << 18, -1);
  for (M c : cells) { bool lower = !(c & X); if (lower == glue) continue; if (ex[c ^ X] != s) continue; if (bool(S0[c & ~X]) == glue) continue; if (glue && false) continue; fr.push_back(c); } if (fr.size() > 4000) return;
  // closure of one cell: cut goes down, glue goes up
  vector<vector<M>> D(fr.size()); vector<char> ok(fr.size(), 1); for (size_t i = 0; i < fr.size(); i++) { vector<M> q = {fr[i]}; for (size_t j = 0; j < q.size() && ok[i]; j++) for (int p = 0; p < n; p++) { if (bool(q[j] >> p & 1) == glue) continue; M d = q[j] ^ 1u << p; if (ex[d] != s || bool(st[d]) == glue) continue; if (ex[d ^ X] != s) { ok[i] = 0; break; } if (find(q.begin(), q.end(), d) == q.end()) q.push_back(d); if (q.size() > 60) { ok[i] = 0; break; } } D[i] = q; }
  vector<int> use; for (size_t i = 0; i < fr.size(); i++) if (ok[i]) use.push_back(i); if (use.empty() || use.size() > 64) { if (use.size() > 64) use.resize(64); else return; } int m = use.size(); for (int i = 0; i < m; i++) no[fr[use[i]]] = i;
  vector<u64> cl(m), nb(m); vector<M> lines(m, 0); for (int i = 0; i < m; i++) { cl[i] = 0; bool inside = true; for (M d : D[use[i]]) if (no[d] >= 0) cl[i] |= 1ULL << no[d]; else inside = false; if (!inside) cl[i] = 0; nb[i] = 0; for (int p = 0; p < n; p++) { M d = fr[use[i]] ^ 1u << p; if (ex[d] == s && ex[d ^ X] == s) { lines[i] |= 1u << p; if (no[d] >= 0) nb[i] |= 1ULL << no[d]; } } }
  unordered_set<u64> seen; vector<u64> q; for (int i = 0; i < m; i++) if (cl[i] && seen.insert(cl[i]).second) q.push_back(cl[i]);
  for (size_t j = 0; j < q.size() && (long)q.size() < limit; j++) { u64 Q = q[j]; tried++;
    M cover = 0; u64 ring = 0; for (u64 z = Q; z; z &= z - 1) { int i = __builtin_ctzll(z); ring |= nb[i]; for (M l = lines[i]; l; l &= l - 1) { int p = __builtin_ctz(l); M d = fr[use[i]] ^ 1u << p; if (no[d] < 0 || !(Q >> no[d] & 1)) cover |= 1u << p; } }
    if (cover == X - 1) { evals++; for (u64 z = Q; z; z &= z - 1) st[fr[use[__builtin_ctzll(z)]]] = glue; En e = energy(); if (!e.comp && !e.hole && !e.bad) { bestmiss = min(bestmiss, e.miss); found(e); } for (u64 z = Q; z; z &= z - 1) st[fr[use[__builtin_ctzll(z)]]] = !glue; }
    for (u64 z = ring & ~Q; z; z &= z - 1) { int i = __builtin_ctzll(z); if (!cl[i]) continue; u64 R = Q | cl[i]; if (seen.insert(R).second) q.push_back(R); } }
  for (int i = 0; i < m; i++) no[fr[use[i]]] = -1; }
int main(int argc, char **av) { string mode = av[1]; FILE *f = fopen(av[2], "r"); int from = atoi(av[3]), step = atoi(av[4]); long samples = atol(av[5]); mt19937_64 rng(atol(av[6])); uniform_real_distribution<double> U(0, 1); int show = getenv("MISS") ? atoi(getenv("MISS")) : 0; long limit = getenv("LIMIT") ? atol(getenv("LIMIT")) : 3000; double maxsec = getenv("SEC") ? atof(getenv("SEC")) : 1e9;
  static char line[1 << 17]; int k = -1; long places = 0, solids = 0, near = 0; auto t0 = chrono::steady_clock::now(); auto el = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }; long hist[40] = {0};
  while (fgets(line, sizeof line, f) && el() < maxsec) { if (++k % step != from) continue; char *p = line; n = strtol(p, &p, 10); N = n + 1; P.assign(N, V4{0,0,0,0}); for (int i = 0; i < n; i++) for (int c = 0; c < 4; c++) { while (*p == ' ' || *p == ',') p++; P[i][c] = strtod(p, &p); }
    p = strchr(p, '|') + 1; for (int c = 0; c < 4; c++) { while (*p == ' ' || *p == ',') p++; h[c] = strtod(p, &p); } p = strchr(p, '|') + 1; if (ex.size() != size_t(1) << N) { ex.assign(size_t(1) << N, 0); st.assign(size_t(1) << N, 0); for (int i = 0; i < N; i++) rid[i].assign(size_t(1) << N, -1); } S0.assign(size_t(1) << n, 0); for (;;) { char *q; long c = strtol(p, &q, 10); if (q == p) break; S0[c] = 1; p = q; }
    if (!prepare()) continue; near++; vector<V4> xs; if (mode == "C2") { vector<double> t; for (auto &o : old) { double y = (o.v[0] + o.v[2]) / (o.v[1] + o.v[3]); if (y > 0 && isfinite(y)) t.push_back(y); } sort(t.begin(), t.end()); vector<double> u; for (double y : t) if (u.empty() || y > u.back() * (1 + 1e-9)) u.push_back(y); for (size_t i = 0; i + 1 < u.size(); i++) { double y = sqrt(u[i] * u[i + 1]); xs.push_back({-1, y, -1, y}); xs.push_back({1, -y, 1, -y}); } }
    else { vector<V4> C; for (auto &o : old) { V4 v = o.v; M m = o.m; if (dot(v, h) < 0) { for (double &z : v) z = -z; m = ((1u << n) - 1) & ~m & ~(1u<<o.p|1u<<o.q|1u<<o.r); } bool any = false; for (int b = 0; b < 8; b++) any |= S0[m | (b & 1 ? 1u<<o.p : 0) | (b & 2 ? 1u<<o.q : 0) | (b & 4 ? 1u<<o.r : 0)]; if (any) { double w = dot(v, h); for (double &z : v) z /= w; C.push_back(v); } }
      for (long s = 0; s < samples; s++) { V4 q[3]; for (auto &y : q) { const V4 &a = C[rng() % C.size()], &b = C[rng() % C.size()]; double t = U(rng) * .5; for (int c = 0; c < 4; c++) y[c] = a[c] * (1 - t) + b[c] * t; } V4 x = cross(q[0], q[1], q[2]); double l = sqrt(dot(x, x)); if (l < 1e-13) continue; for (double &z : x) z /= l; xs.push_back(x); for (double &z : x) z = -z; xs.push_back(x); } }
    int found = 0, best = 99; for (auto &x : xs) { if (el() > maxsec) break; places++; P[n] = x; if (!build()) continue; lists(); M X = 1u << n; for (M c : cells) st[c] = S0[c & ~X];
      for (int glue = 0; glue < 2; glue++) repairs(glue, limit, [&](const En &e) { best = min(best, e.miss); hist[min(39, e.miss)]++; if (e.miss > show) return; if (!e.miss) { found++; solids++; } printf("%d", N); for (auto &q : P) printf(" %.17g,%.17g,%.17g,%.17g", q[0], q[1], q[2], q[3]); printf(" | %.17g,%.17g,%.17g,%.17g |", h[0], h[1], h[2], h[3]); for (M c : cells) if (st[c]) printf(" %u", c); if (show) { printf(" | %s %d missing:", glue ? "glue" : "cut", e.miss); for (auto &m : missing) printf(" %d-%d", m.first, m.second); } printf("\n"); fflush(stdout); }); }
    if (getenv("VERB")) fprintf(stderr, "near-solid %d: %zu places, best miss %d, %d solids\n", k, xs.size(), best, found); }
  fprintf(stderr, "near-solids %ld, places %ld (%.0f/s), slices tried %ld, tested %ld, solids %ld, %.1f s; valid repairs by missing pairs 0..9:", near, places, places / el(), tried, evals, solids, el()); for (int i = 0; i < 10; i++) fprintf(stderr, " %ld", hist[i]); fprintf(stderr, "\n"); }
