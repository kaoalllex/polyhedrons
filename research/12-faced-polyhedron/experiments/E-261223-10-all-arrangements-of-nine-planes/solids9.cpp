// usage: solids9 text N LIST            every arrangement of a text list (one line of signs each), N = 7 or 8
//        solids9 LIST9 CONTROLS FROM TO  arrangements FROM..TO-1 of the binary list of planes9.cpp, after the built-in controls; one line of JSON
#include "search.hpp"
#include <chrono>
#include <string>
typedef unsigned __int128 u128;
template <int N> static void show(const Search<N> &X, const typename Search<N>::St &s, const typename Search<N>::Report &r, string &out) {
  char b[200]; snprintf(b, sizeof b, "{\"sides\": %d, \"discs\": %d, \"corners\": %d, \"bounded\": %d, \"pairs\": %d, \"vertices\": %d, \"genus\": %d, \"cells\": [", X.sigma, r.discs, r.corners, r.bounded, r.pairs, r.vertices, r.genus2 / 2); out += b;
  bool c = false; for (int i = 0; i < X.NC; i++) if (s.I.has(i)) { snprintf(b, sizeof b, "%s%d", c ? ", " : "", X.mask[i]); out += b; c = true; } out += "]}";
}
template <int N> static void text(const char *name) {
  static Search<N> X; FILE *f = fopen(name, "r"); char line[1000]; int i = 0, with = 0; while (fgets(line, sizeof line, f)) { OM A = read_om(N, line); string o; X.all(A, [&](const typename Search<N>::St &s) { show<N>(X, s, X.test(A, s.I), o); }); if (!o.empty()) { with++; printf("arrangement %d %s\n", i, o.c_str()); } i++; }
  printf("%d arrangements of %d planes, %d with solids, %ld nodes\n", i, N, with, X.nodes);
}
int main(int argc, char **a) {
  if (!strcmp(a[1], "text")) { if (atoi(a[2]) == 7) text<7>(a[3]); else text<8>(a[3]); return 0; }
  static Search<9> X; auto t0 = chrono::steady_clock::now(); long from = atol(a[3]), to = atol(a[4]); char line[1000]; int controls = 0, wrong = 0; long found = 0;
  auto stop = [](const char *what) { fprintf(stderr, "%s\n", what); exit(1); }; FILE *f = fopen(a[2], "r"); if (!f) stop("no controls"); while (fgets(line, sizeof line, f)) { char s[200]; unsigned long long open; int goal; long want, got = 0; if (sscanf(line, "%199s %llu %d %ld", s, &open, &goal, &want) != 4) stop("bad control"); OM A = read_om(9, s); X.open = open; X.goal = goal; X.all(A, [&](const Search<9>::St &t) { auto r = X.test(A, t.I); got += r.discs && r.corners && r.bounded; }); controls++; wrong += got != want; found += got; } fclose(f); if (wrong || !controls) stop("a control is wrong");
  X.open = 0; X.goal = X.GOAL; X.nodes = 0; f = fopen(a[1], "rb"); if (!f || fseek(f, from * 16, SEEK_SET)) stop("no list"); long n = 0; u64 sum = 0; string out; int k = 0;
  for (long i = from; i < to; i++) { u128 key; if (fread(&key, 16, 1, f) != 1) stop("the list ends too early"); n++; sum += mix(u64(key) ^ mix(u64(key >> 64))); char s[127]; for (int j = 0; j < 126; j++) s[j] = key >> (125 - j) & 1 ? '+' : '-'; s[126] = 0; OM A = read_om(9, s);
    X.all(A, [&](const Search<9>::St &t) { out += (k++ ? ", " : ""); out += "{\"arrangement\": " + to_string(i) + ", \"signs\": \"" + s + "\", \"solid\": "; show<9>(X, t, X.test(A, t.I), out); out += "}"; }); }
  printf("{\"first\": %ld, \"last\": %ld, \"arrangements\": %ld, \"sum\": \"%016llx\", \"nodes\": %ld, \"controls\": %d, \"controls_wrong\": %d, \"control_solutions\": %ld, \"seconds\": %.1f, \"solutions\": [%s]}\n", from, to, n, (unsigned long long)sum, X.nodes, controls, wrong, found, chrono::duration<double>(chrono::steady_clock::now() - t0).count(), out.c_str());
}
