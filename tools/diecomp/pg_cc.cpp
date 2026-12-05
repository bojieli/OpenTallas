// Die PG connectivity on pg_dump.py records (connectivity only: no IR / EM).  Die metal (wires + vias) is joined by
// same-net touch on a layer; macro pin rects never bridge two die components.  A die component is FED when a bump site
// of its net lies on one of its M9 shapes; a pin rect is fed when it touches die metal of a fed component.
//   pg_cc DIR [--trace INST PIN]
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <map>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
struct R { int32_t x0, y0, x1, y1; uint32_t node; uint8_t layer, kind, net, pad; };
static std::vector<uint32_t> par;
static uint32_t find(uint32_t a) { while (par[a] != a) { par[a] = par[par[a]]; a = par[a]; } return a; }
static void unite(uint32_t a, uint32_t b) { a = find(a); b = find(b); if (a != b) par[b] = a; }
static bool touch(const R &a, const R &b) { return a.x0 <= b.x1 && b.x0 <= a.x1 && a.y0 <= b.y1 && b.y0 <= a.y1; }
static bool overlap(const R &a, const R &b) { return a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1; }
int main(int argc, char **argv) {
  if (argc < 2) return 2;
  std::string dir = argv[1], tinst, tpin;
  if (argc == 5 && !strcmp(argv[2], "--trace")) { tinst = argv[3]; tpin = argv[4]; }
  std::vector<std::string> nets; { std::ifstream f(dir + "/nets.txt"); std::string s; while (f >> s) nets.push_back(s); }
  std::vector<R> r; { FILE *f = fopen((dir + "/geom.bin").c_str(), "rb"); if (!f) return 2; std::vector<R> buf(1 << 20); size_t n;
    while ((n = fread(buf.data(), sizeof(R), buf.size(), f)) > 0) r.insert(r.end(), buf.begin(), buf.begin() + n);
    fclose(f); }
  uint32_t nn = 0; for (auto &q : r) nn = std::max(nn, q.node + 1);
  par.resize(nn); for (uint32_t i = 0; i < nn; i++) par[i] = i;
  const int BIN = 2000;
  std::vector<std::pair<uint32_t, uint32_t>> pinhit;           // (pin node, die node)
  std::vector<std::pair<uint32_t, uint32_t>> bumphit;          // (bump node, die node)
  std::vector<std::pair<uint32_t, uint32_t>> edges;            // for --trace
  long shorts = 0; std::string firstshort;
  for (int layer = 1; layer <= 9; layer++) {
    std::unordered_map<uint64_t, std::vector<uint32_t>> g;
    auto key = [](int i, int j) { return ((uint64_t)(uint32_t)i << 32) | (uint32_t)j; };
    for (uint32_t k = 0; k < r.size(); k++) {                  // die metal
      const R &q = r[k]; if (q.layer != layer || q.kind > 1) continue;
      for (int i = q.x0 / BIN; i <= q.x1 / BIN; i++)
        for (int j = q.y0 / BIN; j <= q.y1 / BIN; j++) {
          auto &v = g[key(i, j)];
          for (uint32_t m : v) {
            const R &s = r[m]; if (!touch(q, s)) continue;
            if (s.net != q.net) { if (overlap(q, s) && i == std::max(q.x0, s.x0) / BIN && j == std::max(q.y0, s.y0) / BIN) { shorts++; if (firstshort.empty()) { char b[200]; snprintf(b, sizeof b, "M%d %s/%s at %d %d", layer, nets[q.net].c_str(), nets[s.net].c_str(), std::max(q.x0, s.x0), std::max(q.y0, s.y0)); firstshort = b; } } continue; }
            if (!tinst.empty()) { if (i == std::max(q.x0, s.x0) / BIN && j == std::max(q.y0, s.y0) / BIN) edges.push_back({q.node, s.node}); }
            unite(q.node, s.node);
          }
          v.push_back(k);
        }
    }
    for (uint32_t k = 0; k < r.size(); k++) {                  // pins and bumps probe the die metal
      const R &q = r[k]; if (q.layer != layer || q.kind < 2) continue;
      for (int i = q.x0 / BIN; i <= q.x1 / BIN; i++)
        for (int j = q.y0 / BIN; j <= q.y1 / BIN; j++) {
          auto it = g.find(key(i, j)); if (it == g.end()) continue;
          for (uint32_t m : it->second) {
            const R &s = r[m]; if (s.net != q.net) continue;
            if (q.kind == 2 ? overlap(q, s) : touch(q, s)) (q.kind == 2 ? pinhit : bumphit).push_back({q.node, s.node});
          }
        }
    }
  }
  std::vector<uint8_t> fed(nn, 0), pf(nn, 0), isdie(nn, 0);     // pf: 1 contacted, 2 fed
  for (auto &h : bumphit) fed[find(h.second)] = 1;
  for (auto &h : pinhit) pf[h.first] = std::max<uint8_t>(pf[h.first], fed[find(h.second)] ? 2 : 1);
  std::vector<int> bumpon(nn, 0); for (auto &h : bumphit) bumpon[h.first] = 1;
  std::unordered_map<uint32_t, std::pair<long, int>> comp;      // root -> (shapes, net)
  std::vector<long> bumps(nets.size(), 0), bumps_on(nets.size(), 0);
  for (auto &q : r) { if (q.kind <= 1) { auto &c = comp[find(q.node)]; c.first++; c.second = q.net; } if (q.kind == 3) { bumps[q.net]++; bumps_on[q.net] += bumpon[q.node]; } }
  for (size_t n = 0; n < nets.size(); n++) {
    long nc = 0, nf = 0, shp = 0, un = 0, big = 0;
    for (auto &c : comp) if (c.second.second == (int)n) { nc++; big = std::max(big, c.second.first); if (fed[c.first]) { nf++; shp += c.second.first; } else un += c.second.first; }
    printf("NET %s die_components %ld fed %ld largest_shapes %ld shapes_fed %ld shapes_unfed %ld bump_sites %ld on_metal %ld\n", nets[n].c_str(), nc, nf, big, shp, un, bumps[n], bumps_on[n]);
  }
  printf("SHORTS different-net same-layer die overlaps %ld %s\n", shorts, firstshort.c_str());
  std::map<std::string, std::vector<long>> m;                   // master/pin/layer -> rects, contacted, fed
  std::map<std::string, std::pair<long, long>> inst;            // inst/pin -> rects, fed
  uint32_t tnode = UINT32_MAX;
  { std::ifstream f(dir + "/pins.tsv"); std::string line; while (std::getline(f, line)) { std::istringstream s(line); uint32_t nd; std::string i, mst, pin, net, ly; s >> nd >> i >> mst >> pin >> net >> ly;
      auto &v = m[net + " " + mst + "/" + pin + " " + ly]; v.resize(3); v[0]++; v[1] += pf[nd] > 0; v[2] += pf[nd] == 2;
      auto &u = inst[net + " " + i + "/" + pin]; u.first++; u.second += pf[nd] == 2;
      if (i == tinst && pin == tpin && pf[nd] == 2 && tnode == UINT32_MAX) tnode = nd; } }
  for (auto &e : m) printf("PINS %s rects %ld contacted %ld fed %ld\n", e.first.c_str(), e.second[0], e.second[1], e.second[2]);
  for (size_t n = 0; n < nets.size(); n++) { long t = 0, z = 0; std::string ex; for (auto &e : inst) if (e.first.compare(0, nets[n].size() + 1, nets[n] + " ") == 0) { t++; if (!e.second.second) { z++; if (ex.size() < 200) ex += e.first.substr(nets[n].size() + 1) + " "; } }
    printf("INSTPINS %s instance_pins %ld with_no_fed_rect %ld %s\n", nets[n].c_str(), t, z, ex.c_str()); }
  if (!tinst.empty()) {
    if (tnode == UINT32_MAX) { printf("TRACE %s/%s: no fed pin rect\n", tinst.c_str(), tpin.c_str()); return 0; }
    for (auto &h : pinhit) if (h.first == tnode) edges.push_back({h.first, h.second});
    for (auto &h : bumphit) edges.push_back({h.first, h.second});
    std::vector<uint32_t> head(nn, UINT32_MAX), nxt, to;
    for (auto &e : edges) { to.push_back(e.second); nxt.push_back(head[e.first]); head[e.first] = to.size() - 1; to.push_back(e.first); nxt.push_back(head[e.second]); head[e.second] = to.size() - 1; }
    std::vector<uint32_t> prev(nn, UINT32_MAX), queue{tnode}; prev[tnode] = tnode; uint32_t end = UINT32_MAX;
    std::vector<uint8_t> isbump(nn, 0), ispin(nn, 0); for (auto &q : r) { if (q.kind == 3) isbump[q.node] = 1; if (q.kind == 2) ispin[q.node] = 1; }
    for (size_t h = 0; h < queue.size() && end == UINT32_MAX; h++) { uint32_t a = queue[h]; for (uint32_t e = head[a]; e != UINT32_MAX; e = nxt[e]) { uint32_t b = to[e]; if (prev[b] != UINT32_MAX || ispin[b]) continue; prev[b] = a; if (isbump[b]) { end = b; break; } queue.push_back(b); } }
    if (end == UINT32_MAX) { printf("TRACE no path\n"); return 1; }
    std::vector<uint32_t> path; for (uint32_t a = end;; a = prev[a]) { path.push_back(a); if (a == tnode) break; }
    std::unordered_map<uint32_t, std::vector<const R *>> sh; for (auto a : path) sh[a]; for (auto &q : r) { auto it = sh.find(q.node); if (it != sh.end()) it->second.push_back(&q); }
    const char *K[] = {"wire", "via", "pin", "bump"};
    printf("TRACE %s/%s -> bump, %zu nodes (pin first)\n", tinst.c_str(), tpin.c_str(), path.size());
    for (size_t i = path.size(); i-- > 0;) { printf("  %zu", path.size() - 1 - i); for (const R *q : sh[path[i]]) printf("  %s M%d [%.3f %.3f %.3f %.3f]", K[q->kind], q->layer, q->x0 / 1000., q->y0 / 1000., q->x1 / 1000., q->y1 / 1000.); printf("\n"); }
  }
  return 0;
}
