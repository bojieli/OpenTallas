#!/usr/bin/env python3
"""Judge CB16 bench logs.  check.py OUT LOG [LOG ...]  -> one verdict line per node per log, details in LOG.json.

Validity gate: every count-aligned ring whose writer is inside the carve is ready before the first source beat, never drops
ready and never faults; every node tile is out of reset before the first beat; each node's two source tiles emitted one
partial per source beat.  A run failing the gate is INVALID (no verdict).
Node PASS: n_a_q[512] and n_b_q[512] equal on every edge, mis_q = 0, n_y[513] = 0, exactly one n_y beat per source beat,
every n_y word = FP32 add (tools/hdc_golden.add) of the two SOURCE partials of that beat in order n_a + n_b."""
import json, sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import hdc_golden as G  # noqa: E402

PFX = "tb_cb16_phase.dut."


def words(h):
    v = int(h, 16)
    return np.array([(v >> (32 * i)) & 0xFFFFFFFF for i in range(16)], dtype=np.uint32)


def judge(O, logp):
    cfg = json.load(open(O / "prep.json"))
    T, hi, arr, reg = cfg["T"], cfg["hi"], cfg["arrival_ps"], cfg["region_of"]

    def edge(inst, t):          # falling-edge log time -> rising-edge index of the instance's region clock
        a = arr[reg[inst.split(".")[0]]]
        q, r = divmod(t - hi - a, T)
        assert r == 0, (inst, t)
        return q

    def wall(inst, e):          # wall-aligned count: edge index + count origin removed, plus frame offset
        return e + cfg["frame_offset"][inst.split(".")[0]]

    ev = defaultdict(lambda: defaultdict(list))
    ring = defaultdict(dict)
    src, done, cfgline = [], False, ""
    for ln in open(logp):
        f = ln.split()
        if not f:
            continue
        k = f[0]
        if k == "CFG":
            cfgline = ln.strip()
        elif k == "SRC":
            src.append(int(f[1]))
        elif k == "TB_DONE":
            done = True
        elif k.startswith("RING_"):
            name = f[1].split(PFX)[1].rsplit(".u_cb16_mon", 1)[0]
            if k == "RING_END":
                ring[name]["end"] = " ".join(f[2:])
            else:
                ring[name].setdefault(k, int(f[2]))
        elif k in ("RST", "RSTDROP", "GO", "PART", "LEGA", "LEGB", "NY", "MIS", "NYF", "END"):
            inst = f[1].split(PFX)[1].split(".u_node")[0].replace(".u_u_t_", ".u_t_")
            ev[inst][k].append(f[2:])
    first_src = src[0] if src else None
    bad = []
    if not done:
        bad.append("run did not reach TB_DONE")
    if not src:
        bad.append("no source beat")
    rings = {}
    for r in cfg["internal_rings"]:
        x = ring.get(r)
        if x is None:
            bad.append(f"ring {r}: not observed")
            continue
        rings[r] = x
        if "RING_UP" not in x or x["RING_UP"] >= first_src:
            bad.append(f"ring {r}: not ready before the first beat ({x})")
        if "RING_DOWN" in x or "RING_FAULT" in x or x.get("end") != "ready=1 fault=0 rst_n=1":
            bad.append(f"ring {r}: dropped / faulted ({x})")
    # hop table: wall-aligned count (edge index + frame offset of the launching region) relative to the source launch
    probes = {}
    for ln in open(logp):
        if ln.startswith("PROBE "):
            _, name, part, t = ln.split()
            q, r = divmod(int(t) - arr[reg[part]], T)
            probes[name] = (q + cfg["frame_offset"][part], r)
    res = {}
    nb = len(src)
    for node, legs in sorted(cfg["nodes"].items()):
        e = ev[node]
        r = dict(node=node, a_src=legs["a"], b_src=legs["b"])
        inv = []
        if not e["RST"] or int(e["RST"][0][0]) >= first_src or e["RSTDROP"]:
            inv.append("node tile reset not released before the first beat")
        parts = {}
        for leg in "ab":
            p = ev[legs[leg]]["PART"]
            parts[leg] = [words(x[2]) for x in p]
            if len(p) != nb:
                inv.append(f"source tile {legs[leg]} emitted {len(p)} partials for {nb} beats")
        seq = {k: [edge(node, int(x[0])) for x in e[k]] for k in ("LEGA", "LEGB", "NY")}
        r["first_leg_a_edge"] = seq["LEGA"][:1]
        r["first_leg_b_edge"] = seq["LEGB"][:1]
        r["leg_edges_a"], r["leg_edges_b"] = seq["LEGA"], seq["LEGB"]
        r["go_edge"] = {s.split(".")[1]: [edge(s, int(ev[s]["GO"][0][0]))] if ev[s]["GO"] else [] for s in legs.values()}
        r["part_edge"] = {s.split(".")[1]: [edge(s, int(ev[s]["PART"][0][0]))] if ev[s]["PART"] else [] for s in legs.values()}
        r["mis_q"] = int(bool(e["MIS"]))
        r["n_y_513"] = int(bool(e["NYF"]))
        r["mis_edge"] = [edge(node, int(e["MIS"][0][0]))] if e["MIS"] else []
        r["ny_beats"] = len(seq["NY"])
        good, first_bad = 0, None
        if not inv:
            for i, x in enumerate(e["NY"]):
                got = words(x[3])
                if i < nb:
                    g = G.bits(G.add(G.from_bits(parts["a"][i]), G.from_bits(parts["b"][i])))
                    if np.array_equal(got, g):
                        good += 1
                        continue
                if first_bad is None:
                    first_bad = i
        r["golden_beats_ok"], r["source_beats"], r["first_bad_beat"] = good, nb, first_bad
        if bad or inv:
            r["verdict"] = "INVALID"
            r["why"] = (inv + bad)[:4]
        else:
            ok = (seq["LEGA"] == seq["LEGB"] and len(seq["LEGA"]) == nb and not e["MIS"] and not e["NYF"]
                  and len(seq["NY"]) == nb and good == nb)
            r["verdict"] = "PASS" if ok else "FAIL"
        res[node] = r
    out = dict(log=str(logp), cfg=cfgline, source_beats=nb, gate_problems=bad, internal_rings=len(cfg["internal_rings"]),
               rings_ok=sum(1 for x in rings.values() if x.get("end") == "ready=1 fault=0 rst_n=1"),
               other_rings_not_ready=sorted(r for r, x in ring.items()
                                            if r not in rings and x.get("end", "").split()[:1] != ["ready=1"]), nodes=res,
               hops_from_source={k: v[0] - probes["src"][0] for k, v in probes.items()} if "src" in probes else {},
               hop_off_edge={k: v[1] for k, v in probes.items() if v[1] != 0})
    json.dump(out, open(str(logp) + ".json", "w"), indent=1)
    print(f"== {Path(logp).name}: {cfgline} | beats {nb} | rings ok {out['rings_ok']}/{out['internal_rings']} "
          f"| gate {'OK' if not bad else 'FAILED: ' + bad[0]}")
    print("  hops (stage counts from tap.hw, wall-aligned):", out["hops_from_source"], "off-edge", out["hop_off_edge"])
    for n, r in res.items():
        print(f"  {n:22s} {r['verdict']:7s} first_a {r['first_leg_a_edge']} first_b {r['first_leg_b_edge']} mis_q {r['mis_q']} "
              f"n_y513 {r['n_y_513']} n_y {r['ny_beats']} golden {r['golden_beats_ok']}/{r['source_beats']}"
              + (f"  why: {r['why'][0]}" if r["verdict"] == "INVALID" else ""))


if __name__ == "__main__":
    for lg in sys.argv[2:]:
        judge(Path(sys.argv[1]), Path(lg))
