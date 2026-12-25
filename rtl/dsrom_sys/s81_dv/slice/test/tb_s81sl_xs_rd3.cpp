// drives the ot_s81sl_xs pair (tb_s81sl_xs_rd3_pair.sv) with an xs_program.py program: XIS issuer words, XG ring beats (random data
// per {gather, family, beat}).  argv[1] = program dir.  Exit 0 only if the ref ran clean (no fault), words came out and no edge differed.
#include "Vxs.h"
#include "verilated.h"
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <random>
#include <sstream>
#include <string>
#include <vector>
struct Ev { bool is; int src, fam, beat, gid; std::string w; };
int main(int argc, char** argv) {
  Verilated::commandArgs(argc, argv); std::ifstream f(std::string(argv[1]) + "/prog.txt"); std::multimap<long, Ev> ev; std::string l; long last = 0;
  while (std::getline(f, l)) { std::istringstream s(l); long it; std::string k; s >> it >> k; Ev e{}; if (k == "XIS") { e.is = true; s >> e.w; } else if (k == "XG") s >> e.src >> e.fam >> e.beat >> e.gid; else { last = std::max(last, it); continue; } ev.emplace(it, e); last = std::max(last, it); }
  Vxs* t = new Vxs; std::mt19937_64 junk(99); long n_is = 0, n_g = 0; int ref_fault = 0;
  auto edge = [&]() { t->clk = 0; t->eval(); t->clk = 1; t->eval(); };
  auto idle = [&]() { t->g_v = 0; t->g_fam = junk() & 7; t->g_idx = junk() & 0x1fffff; for (int w = 0; w < 96; w++) t->g_d[w] = (uint32_t)junk(); t->is_v = 0; for (int w = 0; w < 5; w++) t->is_d[w] = (uint32_t)junk(); };
  t->rst_n = 0; for (int i = 0; i < 20; i++) { idle(); edge(); } t->rst_n = 1; for (int i = 0; i < 80; i++) { idle(); edge(); }
  for (long it = 0; it < last + 12000; it++) {
    idle(); auto r = ev.equal_range(it);
    for (auto p = r.first; p != r.second; ++p) { const Ev& e = p->second;
      if (e.is) { n_is++; t->is_v = 1; for (int w = 0; w < 5; w++) t->is_d[w] = (uint32_t)strtoul(e.w.substr(e.w.size() - 8 * (w + 1), 8).c_str(), 0, 16); }
      else { n_g++; t->g_v |= 1 << e.src; t->g_fam = (t->g_fam & ~(1 << e.src)) | (e.fam << e.src); t->g_idx = (t->g_idx & ~(0x7f << (7 * e.src))) | (e.beat << (7 * e.src));
        std::mt19937_64 d(1000003ull * (e.gid + 1) + 1009ull * e.fam + e.beat); for (int w = 0; w < 32; w++) t->g_d[32 * e.src + w] = (uint32_t)d(); } }
    edge(); if (t->fault && !ref_fault) { ref_fault = 1; printf("REF_FAULT at %ld\n", it); }
  }
  unsigned words = t->words, mism = t->mism, edges = t->edges, dist = t->nz;
  printf("RD3 issuer_words %ld beats %ld edges %u words %u words_with_data %u ref_fault %d mism %u\n", n_is, n_g, edges, words, dist, ref_fault, mism);
  const char* v = (!words || !dist || ref_fault || !n_is || !n_g) ? "INVALID" : mism ? "FAIL" : "PASS"; printf("RD3_VERDICT %s\n", v); t->final(); delete t; return v[0] != 'P';
}
