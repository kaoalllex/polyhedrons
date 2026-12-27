// How many maps have n faces, genus g, three faces at every corner and all pairs of faces adjacent?  In the dual picture: closed orientable surfaces from 2 (n - 2 + 2 g) triangles with n vertices,
// every two vertices joined, no three vertices in two triangles (three planes have one common point only), several edges between two vertices allowed.
// A walk by edge flips, at temperature TEMP (env, .35) also through surfaces that break some of the conditions; every SPACE-th surface with all conditions is a sample; samples are compared by a canonical code
// that does not depend on names or mirror images.
// mapcount N G SECONDS SEED [SPACE]      prints distinct classes, equal pairs and the estimate s * s / (2 * equal pairs);  env CODES: file for the codes
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <unordered_map>
#include <vector>
using namespace std; typedef uint64_t u64;
static u64 mix(u64 x) { x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL; x ^= x >> 27; x *= 0x94d049bb133111ebULL; return x ^ x >> 31; }
static int n, g, T; static vector<int> o, tw; static int mult[16][16], tri[16 * 16 * 16], miss, dup, bad;      // o: first vertex of a dart, tw: the opposite dart; darts 3 t + i of the triangle t
static int nx(int d) { return d / 3 * 3 + (d + 1) % 3; } static int pv(int d) { return d / 3 * 3 + (d + 2) % 3; }
static void edge(int a, int b, int s) { if (a == b) { bad += s; return; } if (a > b) swap(a, b); if (s > 0) { if (!mult[a][b]++) miss--; } else if (!--mult[a][b]) miss++; }
static void triangle(int t, int s) { int a = o[3 * t], b = o[3 * t + 1], c = o[3 * t + 2]; if (a > b) swap(a, b); if (b > c) swap(b, c); if (a > b) swap(a, b); if (a == b || b == c) { bad += s; return; } int &k = tri[(a * 16 + b) * 16 + c]; if (s > 0) { if (k++) dup++; } else if (--k) dup--; }
// the edge of d and its twin is turned in the quadrilateral of its two triangles
static bool flip(int d) { const int e = tw[d]; if (d / 3 == e / 3) return false; const int a = o[d], b = o[nx(d)], c = o[pv(d)], x = o[pv(e)], bc = nx(d), ca = pv(d), ax = nx(e), xb = pv(e), t1 = d / 3, t2 = e / 3;
  int out[4] = {tw[bc], tw[ca], tw[ax], tw[xb]}, in[4] = {bc, ca, ax, xb}; triangle(t1, -1); triangle(t2, -1); edge(a, b, -1);
  // new triangles (c, x, b) and (x, c, a):  darts of t1: c x, x b, b c;  of t2: x c, c a, a x
  const int n1 = 3 * t1, n2 = 3 * t2, now[4] = {n1 + 2, n2 + 1, n2 + 2, n1 + 1}; auto to = [&](int q) { for (int i = 0; i < 4; i++) if (q == in[i]) return now[i]; return q; }; int z[4]; for (int i = 0; i < 4; i++) z[i] = to(out[i]);
  o[n1] = c; o[n1 + 1] = x; o[n1 + 2] = b; o[n2] = x; o[n2 + 1] = c; o[n2 + 2] = a; tw[n1] = n2; tw[n2] = n1; for (int i = 0; i < 4; i++) tw[now[i]] = z[i], tw[z[i]] = now[i]; edge(c, x, 1); triangle(t1, 1); triangle(t2, 1); return true; }
static u64 code() { static vector<int> id, list; static vector<int> best, cur; best.clear(); id.resize(3 * T); for (int mir = 0; mir < 2; mir++) for (int r = 0; r < 3 * T; r++) { fill(id.begin(), id.end(), -1); list.clear(); cur.clear(); auto add = [&](int d) { for (int i = 0; i < 3; i++) id[d] = list.size(), list.push_back(d), d = mir ? pv(d) : nx(d); }; add(r); int state = best.empty() ? 1 : 0; bool worse = false;      // state 1: already smaller than the best
      for (size_t i = 0; i < list.size(); i++) { const int e = tw[list[i]]; if (id[e] < 0) add(e); cur.push_back(id[e]); if (!state) { if (cur[i] > best[i]) { worse = true; break; } if (cur[i] < best[i]) state = 1; } } if (!worse && state) best = cur; }
  u64 h = 77; for (int x : best) h = mix(h * 1000003 + x + 1); return h; }
int main(int c, char **a) { n = atoi(a[1]); g = atoi(a[2]); const double sec = atof(a[3]); mt19937_64 R(atol(a[4])); const long SPACE = c > 5 ? atol(a[5]) : 200; T = 2 * (n - 2 + 2 * g); uniform_real_distribution<double> U; auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  // start: a polygon with 4 g sides glued to a surface (one vertex), triangulated; then vertices are put into triangles
  { vector<int> side(4 * g), partner(4 * g); int S = 4 * g; o.clear(); tw.clear(); auto newtri = [&] { for (int i = 0; i < 3; i++) o.push_back(0), tw.push_back(-1); return int(o.size()) / 3 - 1; }; vector<int> outer(S); int prev = -1; for (int i = 1; i + 1 < S; i++) { int t = newtri(); if (prev < 0) outer[0] = 3 * t; else tw[3 * t] = prev, tw[prev] = 3 * t; outer[i] = 3 * t + 1; if (i + 2 == S) outer[S - 1] = 3 * t + 2; prev = 3 * t + 2; }
    for (int h = 0; h < g; h++) for (int i = 0; i < 2; i++) tw[outer[4 * h + i]] = outer[4 * h + i + 2], tw[outer[4 * h + i + 2]] = outer[4 * h + i];
    for (int v = 1; v < n; v++) { int t = R() % (o.size() / 3), d0 = 3 * t, A = o[d0], B = o[d0 + 1], C = o[d0 + 2], e1 = tw[d0 + 1], e2 = tw[d0 + 2]; int t1 = newtri(), t2 = newtri(); o[3 * t1] = B; o[3 * t1 + 1] = C; o[3 * t1 + 2] = v; o[3 * t2] = C; o[3 * t2 + 1] = A; o[3 * t2 + 2] = v; o[d0 + 2] = v; auto fix = [&](int e) { return e == d0 + 1 ? 3 * t1 : e == d0 + 2 ? 3 * t2 : e; }; e1 = fix(e1); e2 = fix(e2); tw[3 * t1] = e1; tw[e1] = 3 * t1; tw[3 * t2] = e2; tw[e2] = 3 * t2; auto glue = [&](int x, int y) { tw[x] = y; tw[y] = x; }; glue(d0 + 1, 3 * t1 + 2); glue(3 * t1 + 1, 3 * t2 + 2); glue(3 * t2 + 1, d0 + 2); } }
  if ((int)o.size() != 3 * T) { printf("wrong start %zu %d\n", o.size(), 3 * T); return 1; } miss = n * (n - 1) / 2; for (int d = 0; d < 3 * T; d++) { if (tw[tw[d]] != d) { puts("bad start"); return 1; } if (d < tw[d]) edge(o[d], o[nx(d)], 1); } for (int t = 0; t < T; t++) triangle(t, 1);
  auto energy = [&] { return miss + dup + 2 * bad; }; const double TE = getenv("TEMP") ? atof(getenv("TEMP")) : .35; long steps = 0, good = 0, samples = 0, coll = 0; unordered_map<u64, int> seen; double first = -1;
  while (now() < sec) for (int k = 0; k < 1000; k++) { steps++; const int d = R() % (3 * T), e0 = energy(); if (!flip(d)) continue; const int e1 = energy(); if (e1 > e0 && U(R) > exp((e0 - e1) / TE)) { flip(3 * (d / 3)); if (energy() != e0) { puts("flip back failed"); return 1; } }
      if (energy()) continue; if (first < 0) first = now(); if (++good % SPACE) continue; samples++; coll += seen[code()]++; }
  if (getenv("CODES")) { FILE *f = fopen(getenv("CODES"), "w"); for (auto &[h, k] : seen) fprintf(f, "%016llx\n", (unsigned long long)h); fclose(f); } printf("share of steps with all conditions %.2g; ", double(good) / steps);
  long two = 0; for (auto &[h, k] : seen) two += k == 1; printf("%d faces, genus %d, %d corners: %.0f s, first after %.1f s, %ld samples, %zu classes, %ld seen once, %ld equal pairs, estimate %.3g\n", n, g, T, now(), first, samples, seen.size(), two, coll, coll ? double(samples) * samples / 2 / coll : INFINITY); }
