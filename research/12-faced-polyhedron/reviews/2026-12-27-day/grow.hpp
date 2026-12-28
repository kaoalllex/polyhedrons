// Real planes, the complete search on them (fast.hpp) and the face map of the best solid.  score: least number of missing pair orbits; env LOW: a cell inside at most so many planes is empty (as in all known solids)
#pragma once
#include "maps.hpp"
#include "fast.hpp"
#include <chrono>
#include <fstream>
#include <random>
#include <set>
#include <tuple>
#include <sstream>
#include <string>
static const int N = PLANES, K = N / 2; static Search<N> X; typedef array<double, 4> V; typedef array<V, 3> Pl;      // Pl: entries of order 1, e and t; 1 >> e >> t >> e * e
static V turn(const V &p) { return {-p[0], -p[1], p[2], p[3]}; }
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
// the map of a solid on the planes that X holds at the moment (cells on one lift): an edge is a run of segments with an odd number of solid quarters
static bool mapof(const vector<char> &in, omw::M &A) { A.L.assign(N, {}); memset(A.m, 0, sizeof A.m); static int nxt[N][N][N]; memset(nxt, -1, sizeof nxt); const int H2 = 2 * (N - 2); auto third = [&](int c, int p, int q) { for (int j = 0; j < 3; j++) if (X.cplane[c][j] != p && X.cplane[c][j] != q) return X.cplane[c][j]; return -1; };
  for (int l = 0; l < X.L; l++) { const int p = X.pa[l], q = X.qa[l]; bool odd[2 * N]; int some = -1; for (int s = 0; s < H2; s++) { int k = 0; for (int j = 0; j < 4; j++) k += in[X.mask[X.quarter[l][s][j]]] == 2; odd[s] = k & 1; if (!odd[s]) some = s; } if (some < 0) return false; int start = -1; for (int i = 1; i <= H2; i++) { const int s = (some + i) % H2, b = (s + H2 - 1) % H2; if (odd[s] && start < 0) start = X.circle[l][b]; if (!odd[s] && start >= 0) { const int c = third(start, p, q), d = third(X.circle[l][b], p, q); if (c < 0 || d < 0 || c == d) return false; nxt[p][q][c] = nxt[q][p][c] = d; nxt[p][q][d] = nxt[q][p][d] = c; A.m[p][q]++; A.m[q][p]++; start = -1; } } }
  for (int p = 0; p < N; p++) { int q0 = -1, c0 = -1, tot = 0; for (int q = 0; q < N; q++) if (q != p) { tot += A.m[p][q]; if (q0 < 0) for (int c = 0; c < N; c++) if (c != p && c != q && nxt[p][q][c] >= 0) { q0 = q; c0 = c; break; } } if (q0 < 0) return false; int q = q0, c = c0; do { A.L[p].push_back(q); const int d = nxt[p][q][c]; if (d < 0) return false; c = q; q = d; if ((int)A.L[p].size() > tot) return false; } while (q != q0 || c != c0); if ((int)A.L[p].size() != tot) return false; }
  vector<char> done(N, 0); vector<int> st = {0}; done[0] = 1; while (!st.empty()) { const int p = st.back(); st.pop_back(); const auto &l = A.L[p]; const int k = l.size(); for (int i = 0; i < k; i++) { const int q = l[i], c = l[(i + k - 1) % k], d = l[(i + 1) % k]; if (omw::findedge(A, q, p, d, c) >= 0) { if (!done[q]) done[q] = 1, st.push_back(q); } else { if (done[q] || omw::findedge(A, q, p, c, d) < 0) return false; reverse(A.L[q].begin(), A.L[q].end()); done[q] = 1; st.push_back(q); } } } return true; }
// layers >= 0: all cells stay as in X.hint except those around the places where the planes changed (cells that the hint does not know and all cells at their corners, then so many layers more) and around the lines in focus
static int layers = -1; static vector<int> focus, gone;      // gone: the lines of the missing pairs of the last solid
static vector<pair<int, bool>> axis;      // cells on the axis of the half-turn that are known: set of planes, solid or not (empty: nothing is known)
static vector<array<int, 4>> closed;      // the four cells around a segment that must not be an edge
static vector<char> sol; static string cells; static bool proven;      // the last result of score, as a hint for the next search; its solid cells if no pair is missing; was the search complete
// least number of missing pair orbits if it is <= top; top + 1: more than top; -1: undecided
static int score(const Signs<N> &E, long lim, int top) { proven = true; static const array<int, N> g = [] { array<int, N> g; for (int i = 0; i < N; i++) g[i] = (N & 1) && i == N - 1 ? i : i ^ 1; return g; }(); typedef Search<N> Y;
  X.symmetry(g); X.geometry(E); if (X.idx[0] >= 0) return top + 1; X.tables(); int best = top + 1; static vector<int> force0, force1; force0.clear(); force1.clear();
  static vector<char> open; if (layers >= 0) { open.assign(X.NC, 0); static vector<int> q; q.clear(); auto put = [&](int c) { if (c >= 0 && !open[c]) open[c] = 1, q.push_back(c); };
    for (int c = 0; c < X.NC; c++) if (!X.hint[X.mask[c]]) { put(c); int w[N], k = 0; for (uint32_t x = X.walls[c]; x; x &= x - 1) w[k++] = x & -x; for (int i = 0; i < k; i++) { put(X.idx[X.mask[c] ^ w[i]]); for (int j = i + 1; j < k; j++) { put(X.idx[X.mask[c] ^ w[i] ^ w[j]]); for (int m = j + 1; m < k; m++) put(X.idx[X.mask[c] ^ w[i] ^ w[j] ^ w[m]]); } } }
    for (int l : focus) for (int s = 0; s < 2 * X.H; s++) for (int j = 0; j < 4; j++) put(X.quarter[l][s][j]); for (int r = 0; r < layers; r++) { const size_t e = q.size(); for (size_t i = 0; i < e; i++) for (int p = 0; p < N; p++) put(X.nb[q[i]][p]); }
    for (int c = 0; c < X.NC; c += 2) open[c] = open[c + 1] = open[c] | open[c + 1]; for (int c = 0; c < X.NC; c++) if (const int d = X.partner[c]; d > c) open[c] = open[d] = open[c] | open[d]; for (int c = 0; c < X.NC; c++) if (!open[c]) (X.hint[X.mask[c]] == 2 ? force1 : force0).push_back(c); }
  static const int LOW = getenv("LOW") ? atoi(getenv("LOW")) : N & 1 ? (N - 3) / 2 : N / 2 - 1; for (int c = 0; c < X.NC; c++) if (X.npos[c] <= LOW) force0.push_back(c);      // a cell inside so few planes is empty in every known solid
  // The kept face is a disc that the half-turn maps to itself, so it contains the point of its plane on the axis: of the two lifts of this wall exactly one has a solid cell on the inner side of the plane.
  // The cells on the axis are the sets of planes that the half-turn keeps.
  vector<array<int, 2>> centre; if (N & 1) { const int f = 1 << (N - 1); for (int k = 0; k < 1 << K; k++) { int q = 0; for (int i = 0; i < K; i++) if (k >> i & 1) q |= 3 << (2 * i); if (X.idx[q] >= 0 && X.idx[q | f] >= 0 && __builtin_popcount(q | f) > LOW) centre.push_back({X.idx[q | f], X.idx[q]}); } if (centre.empty()) return top + 1; } else centre.push_back({-1, -1});
  if (!axis.empty()) { centre.assign(1, {-1, -1}); for (auto [m, in] : axis) { const int c = X.idx[m]; if (c < 0) { fprintf(stderr, "axis\n"); exit(1); } if (in) { if (layers >= 0 && !open[c] && X.hint[m] != 2) return top + 1; force1.push_back(c); } else for (int d : {c, c ^ 1}) { if (layers >= 0 && !open[d] && X.hint[X.mask[d]] == 2) return top + 1; force0.push_back(d); } } }
  // the root without the choice is propagated once; one search for each choice, and the budget falls with every better solid; the first search and every one after a better solid may take lim nodes
  X.setbudget(top); bool cut = false; static Y::St base, st; if (!X.root(base, force0, force1)) return top + 1; int had = top;
  auto found = [&](const Y::St &st) { if (st.miss >= best) return; for (auto &q : closed) { int k = 0; for (int m : q) { const int c = X.idx[m]; k += c >= 0 && (st.I.has(c) || st.I.has(c ^ 1)); } if (k & 1) return; } if (!X.quick(st.I)) return; if constexpr (N <= 11) { static OM A; E.to(A); if (!X.bounded(A, st.I)) return; } best = st.miss; gone.clear(); for (int l = 0; l < X.L; l++) if (st.gone >> l & 1) gone.push_back(l); sol.assign(1 << N, 0); for (int c = 0; c < X.NC; c++) sol[X.mask[c]] = st.I.has(c) ? 2 : 1; X.hint = sol;
      if (!best) { cells.clear(); for (int c = 0; c < X.NC; c++) if (st.I.has(c)) cells += " " + to_string(X.mask[c]); X.halt = true; } else X.setbudget(best - 1), X.limit = X.nodes + lim; };
  for (auto [in, out] : centre) { if (in >= 0 && (base.O.has(in) || base.I.has(out))) continue; if (base.miss > X.budget) break; st = base; X.limit = lim; X.nodes = 1; X.cut = X.halt = false; X.ni = X.no = 0; X.dead = false; X.planes = X.budget < had ? (1u << N) - 1 : 0;      // a smaller budget can strike more regions
    if (in >= 0) { if (!st.I.has(in)) X.solid(st, in); if (!st.O.has(out)) X.empty(st, out); } X.go(st, found); cut |= X.cut; if (!best) break; }
  if (cut && best) { proven = false; return best > top ? -1 : best; }
  return best; }
