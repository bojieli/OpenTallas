// pg_uf (FLEET 12-07): is one supply net's geometry a single connected network?  Union-find over same-layer touching rectangles and
// via groups.  Input: int32 records x0 y0 x1 y1 layer kind group.  kind 0 = grid shape (special wire, via box; boxes
// of one via share group >= 0), kind 2 = block-terminal box (a grid shape), kind 1 = instance supply-pin box (boxes of one instance pin share group).
// Output (one line): grid=N components=C pins=P untouched=U bad=B.  Main = the largest component.  A pin is on the grid when one of
// its boxes touches MAIN.  bad = other components that carry a block terminal or are touched by any pin box; the rest are floating
// stubs (no pin, no terminal), electrically nothing.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
struct R { int32_t x0, y0, x1, y1, layer, kind, group; };
static std::vector<uint32_t> par;
static uint32_t find(uint32_t a) { while (par[a] != a) { par[a] = par[par[a]]; a = par[a]; } return a; }
static void unite(uint32_t a, uint32_t b) { a = find(a); b = find(b); if (a != b) par[a < b ? b : a] = a < b ? a : b; }
// connected: the two share area or an edge of positive length (a corner point alone is not a connection)
static bool touch(const R& a, const R& b) {
  int64_t dx = (int64_t)std::min(a.x1, b.x1) - std::max(a.x0, b.x0);
  int64_t dy = (int64_t)std::min(a.y1, b.y1) - std::max(a.y0, b.y0);
  return (dx > 0 && dy >= 0) || (dx >= 0 && dy > 0);
}
int main(int argc, char** argv) {
  if (argc < 2) return 2;
  FILE* f = std::fopen(argv[1], "rb");
  if (!f) return 2;
  std::vector<R> g, p;
  R buf[4096];
  size_t n;
  while ((n = std::fread(buf, sizeof(R), 4096, f)) > 0)
    for (size_t i = 0; i < n; i++) (buf[i].kind == 1 ? p : g).push_back(buf[i]);
  std::fclose(f);
  const int32_t BIN = argc > 2 ? std::atoi(argv[2]) : 1080;
  auto cell = [](int32_t layer, int32_t gx, int32_t gy) { return ((uint64_t)(uint16_t)layer << 48) | ((uint64_t)(uint32_t)(gx & 0xFFFFFF) << 24) | (uint32_t)(gy & 0xFFFFFF); };
  auto fl = [BIN](int32_t v) { return v >= 0 ? v / BIN : -((-v + BIN - 1) / BIN); };
  par.resize(g.size());
  for (uint32_t i = 0; i < g.size(); i++) par[i] = i;
  std::unordered_map<uint64_t, std::vector<uint32_t>> bins;
  bins.reserve(g.size() * 2);
  std::unordered_map<int32_t, uint32_t> vg;
  for (uint32_t i = 0; i < g.size(); i++) {
    const R& r = g[i];
    if (r.group >= 0) {
      auto it = vg.find(r.group);
      if (it == vg.end()) vg.emplace(r.group, i); else unite(it->second, i);
    }
    for (int32_t gx = fl(r.x0); gx <= fl(r.x1); gx++)
      for (int32_t gy = fl(r.y0); gy <= fl(r.y1); gy++) {
        auto& v = bins[cell(r.layer, gx, gy)];
        for (uint32_t j : v)
          if (find(i) != find(j) && touch(r, g[j])) unite(i, j);
        v.push_back(i);
      }
  }
  size_t comps = 0;
  std::unordered_map<uint32_t, size_t> size;
  for (uint32_t i = 0; i < g.size(); i++) { comps += find(i) == i; size[find(i)]++; }
  uint32_t mainc = 0;
  size_t most = 0;
  for (auto& kv : size) if (kv.second > most) { most = kv.second; mainc = kv.first; }
  std::unordered_map<uint32_t, char> bad;
  for (uint32_t i = 0; i < g.size(); i++) if (g[i].kind == 2 && find(i) != mainc) bad[find(i)] = 1;
  std::vector<char> hit(p.size(), 0);
  for (size_t k = 0; k < p.size(); k++) {
    const R& r = p[k];
    for (int32_t gx = fl(r.x0); gx <= fl(r.x1); gx++)
      for (int32_t gy = fl(r.y0); gy <= fl(r.y1); gy++) {
        auto it = bins.find(cell(r.layer, gx, gy));
        if (it == bins.end()) continue;
        for (uint32_t j : it->second)
          if (touch(r, g[j])) { if (find(j) == mainc) hit[k] = 1; else bad[find(j)] = 1; }
      }
  }
  // one instance pin (group) is on the grid when ANY of its boxes is: a macro's boxes of one pin are one conductor inside the macro,
  // and PSM judges the instance terminal the same way (measured 12-07: 141 M5 stripes of macro pins off the grid, PSM connected)
  std::unordered_map<int32_t, char> on;
  on.reserve(p.size());
  for (size_t k = 0; k < p.size(); k++) { char& o = on[p[k].group]; o = o || hit[k]; }
  size_t untouched = 0;
  for (size_t k = 0; k < p.size(); k++) {
    char& o = on[p[k].group];
    if (!o) {
      if (untouched++ < 8) std::fprintf(stderr, "untouched layer=%d %d %d %d %d\n", p[k].layer, p[k].x0, p[k].y0, p[k].x1, p[k].y1);
      o = 2;                                   // counted once per pin
    }
  }
  // BOX-PER-PIN (R22 B11): one reached box says nothing about the rest of the pin.  Boxes of one pin that touch on a layer are one
  // piece of metal; count the pieces of each pin that no grid shape of MAIN reaches.
  std::unordered_map<int32_t, std::vector<uint32_t>> of;
  of.reserve(p.size());
  for (uint32_t k = 0; k < p.size(); k++) of[p[k].group].push_back(k);
  size_t pieces = 0, unreached = 0, partial = 0, worst = 1000;
  for (auto& kv : of) {
    std::vector<uint32_t>& v = kv.second;
    std::sort(v.begin(), v.end(), [&](uint32_t a, uint32_t b) { return p[a].layer != p[b].layer ? p[a].layer < p[b].layer : p[a].x0 < p[b].x0; });
    std::vector<uint32_t> up(v.size());
    for (uint32_t i = 0; i < v.size(); i++) up[i] = i;
    auto top = [&](uint32_t a) { while (up[a] != a) { up[a] = up[up[a]]; a = up[a]; } return a; };
    for (uint32_t i = 0; i < v.size(); i++)
      for (uint32_t j = i + 1; j < v.size() && p[v[j]].layer == p[v[i]].layer && p[v[j]].x0 <= p[v[i]].x1; j++)
        if (touch(p[v[i]], p[v[j]])) up[top(j)] = top(i);
    std::unordered_map<uint32_t, char> got;
    for (uint32_t i = 0; i < v.size(); i++) got[top(i)] |= hit[v[i]];
    size_t miss = 0;
    for (auto& c : got) miss += !c.second;
    pieces += got.size();
    if (miss && miss < got.size()) {        // a pin with no reached piece at all is `untouched` above
      if (partial++ < 4) { const R& r = p[v[0]]; std::fprintf(stderr, "partial layer=%d %zu of %zu pieces unreached, pin at %d %d\n", r.layer, miss, got.size(), r.x0, r.y0); }
      unreached += miss;
      worst = std::min(worst, 1000 * (got.size() - miss) / got.size());
    }
  }
  std::printf("grid=%zu components=%zu pins=%zu untouched=%zu bad=%zu pieces=%zu partial_pins=%zu unreached_pieces=%zu worst_reached_permille=%zu\n",
              g.size(), comps, p.size(), untouched, bad.size(), pieces, partial, unreached, worst);
  return 0;
}
