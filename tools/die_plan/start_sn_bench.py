#!/usr/bin/env python3
"""Bench of the t_sn START body (start_sn_emit): the emitted netlist and ot_dp_landing_root in Icarus, every node and
block on its own clock arrival (table clock_TT), every wire at the middle of the capture window the table's cycle count
means, every synchronizer capturing in the early or the late cycle as the seed says.

  start_sn_bench.py TREE.tsv RANGE.tsv --work DIR [--seeds 0,1,2,all] [--fault NAME] [--settle 64]

The table's cycle count through a SYNC step is not a time: the two clocks may differ by several periods, and the step is
asynchronous.  Its wire is therefore a fixed SYNC_WIRE_PS here, and cycles are checked from each group's entry (the last
synchronizer above the block), below which every step is exact.
Per block, from the simulation (edge index on the block's own clock):
  CYCLE   first sampled START - launch edge of the group entry's output == the exact steps below the entry + extra_regs
  GROUP   (first sampled START - rel_start_cycle) is one number inside a start group, for every seed
  RESET   each node's clear is released at least 3 of its cycles before START reaches it
  WARM    after a second reset every output is 0 and the second start repeats the first
The wire delays are ideal (mid window): hold and setup of the real wire are the table's columns and die STA, not this.
Exit 0 only when all hold for every seed."""
import argparse
import json
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import start_sn_emit as E

T = 833333      # fs
SYNC_WIRE_PS = 300


def root_module():
    s = (HERE.parents[1] / "rtl/common/ot_dp_clk_landing_ca.sv").read_text()
    a = s.index("module ot_dp_landing_root")
    return s[a:s.index("endmodule", a) + 9] + "\n"


def mid(gap):
    """wire delay (ps) in the middle of (gap - T, gap), not below 0"""
    return (max(gap - T, 0) + gap) // 2 // 1000


def build(tree, rng, work, seed, fault, settle):
    M = E.load(tree, rng, dict(settle=settle))
    D = M["all_rows"]
    E.inject(M, fault)
    text, doc = E.render(M, E.sha(tree), E.sha(rng))
    N, B, ids, ports = M["nodes"], M["blocks"], M["ids"], M["ports"]
    rnd = random.Random(seed)
    syncs = [n for n, r in M["all_rows"].items() if n in N and D[n]["step"] == "SYNC"]
    late = {n: 1 if seed == "all" else 0 if seed == "0" else rnd.randint(0, 1) for n in syncs}
    Cmin = min(int(r["clock_TT"]) for r in D.values())
    off = lambda r: (int(r["clock_TT"]) - Cmin) * 1000
    ed = lambda r: T // 2 if r["edge"] == "fall" else 0
    delay, neg = {}, []
    for n in N:
        r = D[n]
        if n == M["root"]:
            continue
        p = D[r["parent"]]
        if r["step"] == "SYNC":
            delay[ids[n]] = SYNC_WIRE_PS
            continue
        gap = (1 + int(r["extra_cycles"])) * T + off(r) + ed(r) - off(p) - ed(p)
        if gap <= 0:
            neg.append(n)
        delay[ids[n]] = max(mid(gap), 0)
    bdelay = {}
    for b, v in B.items():
        r, p = v["row"], D[v["parent"]]
        gap = (1 + int(r["extra_cycles"])) * T + off(r) - off(p) - ed(p)
        if gap <= 0:
            neg.append(r["node"])
        bdelay[b] = max(mid(gap), 0)
    work.mkdir(parents=True, exist_ok=True)
    (work / "dut.sv").write_text("`timescale 1ps/1fs\n" + text + root_module())
    # clock offsets per port: one tap per site
    pc = {}
    for n in N:
        pc.setdefault(ports[n], off(D[n]))
    depth = max(v["cycle"] + v["extra"] + v["syncs"] for v in B.values())
    hold = depth + 60
    rel1 = hold * T + T // 3
    run = settle + depth + 60
    again = rel1 + run * T
    rel2 = again + hold * T
    end = rel2 + run * T
    tb = ["`timescale 1ps/1fs", "module tb;", "  reg rst_raw_n = 0;"]
    for p in sorted(pc):
        tb.append(f"  reg {p} = 0; initial begin #({pc[p]}/1000.0); forever begin {p} = 1; #416.667; {p} = 0; #416.666; end end")
    conn = [".rst_raw_n(rst_raw_n)"] + [f".{p}({p})" for p in sorted(pc)]
    for b in sorted(B):
        tb.append(f"  wire {B[b]['net']};")
        conn.append(f".{B[b]['net']}({B[b]['net']})")
    tb.append(f"  ot_die_start_stages dut ({', '.join(conn)});")
    for i, d in delay.items():
        tb.append(f"  defparam dut.u_dly_{i}.SIM_PS = {d}; defparam dut.u_rdly_{i}.SIM_PS = {d};")
    for b, d in bdelay.items():
        tb.append(f"  defparam dut.u_pst_{E.sv(b)}.SIM_PS = {d};")
    for n, v in late.items():
        tb.append(f"  defparam dut.u_st_{ids[n]}.LATE = {v};")
    # edge index of a time on a clock with offset C (fs): k = (t - C) / T
    tb.append(f"  integer phase = 1;")
    for b in sorted(B):
        net, c = B[b]["net"], off(B[b]["row"])
        tb.append(f"  reg seen_{E.sv(b)} = 0; initial begin #({c}/1000.0); forever begin\n"
                  f"    if ({net} === 1'b1 && !seen_{E.sv(b)}) begin seen_{E.sv(b)} = 1; "
                  f"$display(\"B %0d {b} %0.3f\", phase, $realtime); end #833.333; end end")
    ents = sorted({entry(D, M, B[b]) for b in B})
    for n in ents:
        tb.append(f"  always @(posedge dut.q_{ids[n]}) $display(\"E %0d {ids[n]} %0.3f\", phase, $realtime);")
    ri = ids[M["root"]]
    tb.append(f"  always @(posedge dut.q_{ri}) $display(\"R %0d %0.3f\", phase, $realtime);")
    for n in N:
        if n != M["root"]:
            i = ids[n]
            tb.append(f"  always @(posedge dut.rr_{i}) $display(\"W %0d {i} %0.3f\", phase, $realtime);")
            tb.append(f"  always @(posedge dut.d_{i}) $display(\"D %0d {i} %0.3f\", phase, $realtime);")
    clear = " ".join(f"seen_{E.sv(b)} = 0;" for b in sorted(B))
    zero = " + ".join(f"({B[b]['net']} !== 1'b0)" for b in sorted(B))
    tb += ["  initial begin",
           f"    #({rel1}/1000.0); rst_raw_n = 1;",
           f"    #({again - rel1}/1000.0); rst_raw_n = 0;",
           f"    #({rel2 - again - 2 * T}/1000.0); $display(\"Z %0d\", {zero}); {clear} phase = 2;",
           f"    #({2 * T}/1000.0); rst_raw_n = 1;",
           f"    #({end - rel2}/1000.0); $finish;",
           "  end", "endmodule"]
    (work / "tb.sv").write_text("\n".join(tb) + "\n")
    return M, D, late, off, neg


def entry(D, M, v):
    """the last SYNC node above a block (by the TABLE)"""
    n = v["row"]["parent"]
    while D[n]["step"] != "SYNC":
        n = D[n]["parent"]
        if n == M["root"]:
            raise SystemExit(f"block row {v['row']['node']}: no synchronizer above it")
    return n


def judge(out, M, D, late, off, neg):
    ed = lambda r: T // 2 if r["edge"] == "fall" else 0
    B, N, ids = M["blocks"], M["nodes"], M["ids"]
    got, ent, w, d, zero = {}, {}, {}, {}, None
    for line in out.splitlines():
        f = line.split()
        if not f:
            continue
        if f[0] == "B":
            got.setdefault(int(f[1]), {})[f[2]] = float(f[3])
        elif f[0] == "E":
            ent.setdefault((int(f[1]), f[2]), float(f[3]))
        elif f[0] == "W":
            w.setdefault((int(f[1]), f[2]), float(f[3]))
        elif f[0] == "D":
            d.setdefault((int(f[1]), f[2]), float(f[3]))
        elif f[0] == "Z":
            zero = int(f[1])
    bad = {}
    add = lambda k, v: bad.setdefault(k, []).append(v)
    for n in neg:
        add("NEGATIVE WIRE", n)
    if zero != 0:
        add("WARM outputs not 0 in reset", zero)
    rows_ = {}
    for ph in (1, 2):
        k, rel_ = {}, {}
        for b, v in B.items():
            if b not in got.get(ph, {}):
                add("CYCLE block never started", (ph, b))
                continue
            k[b] = round((got[ph][b] * 1000 - off(v["row"])) / T)
            e = entry(D, M, v)
            if (ph, ids[e]) not in ent:
                add("CYCLE entry never started", (ph, e))
                continue
            # edge index of the entry's clock at which its output went high (the launch edge of the first exact step)
            ke = round((ent[ph, ids[e]] * 1000 - off(D[e]) - ed(D[e])) / T)
            exp, p = M["want_extra"][b] + 1 + int(v["row"]["extra_cycles"]), v["row"]["parent"]
            while p != e:
                exp += 1 + int(D[p]["extra_cycles"])
                p = D[p]["parent"]
            rel_[b] = k[b] - ke
            if rel_[b] != exp:
                add("CYCLE", (ph, b, rel_[b], exp))
        g = {}
        for b in k:
            g.setdefault(B[b]["group"], set()).add(k[b] - B[b]["rel"])
        for gr, s in g.items():
            if len(s) != 1:
                add("GROUP", (ph, gr, sorted(s)))
        rows_[ph] = rel_
        for n in N:
            i = ids[n]
            if n != M["root"] and (ph, i) in d:
                if (ph, i) not in w and ph == 1:
                    add("RESET never released", n)
                elif (ph, i) in w and d[ph, i] - w[ph, i] < 3 * 833.333:
                    add("RESET late", (ph, n, round((d[ph, i] - w[ph, i]) / 833.333, 1)))
    if 1 in rows_ and 2 in rows_ and rows_[1] != rows_[2]:
        add("WARM second start differs", sum(rows_[1][b] != rows_[2].get(b) for b in rows_[1]))
    return bad


def run(tree, rng, work, seed, fault=None, settle=64):
    work = Path(work) / f"{fault or 'clean'}_{seed}"
    M, D, late, off, neg = build(tree, rng, work, seed, fault, settle)
    M["want_extra"] = {r["block"]: int(r["extra_regs"]) for r in E.rows(rng)}
    subprocess.run(["iverilog", "-g2012", "-o", "sim", "dut.sv", "tb.sv"], cwd=work, check=True)
    out = subprocess.run(["vvp", "sim"], cwd=work, check=True, capture_output=True, text=True).stdout
    return judge(out, M, D, late, off, neg), sum(late.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tree"), ap.add_argument("range")
    ap.add_argument("--work", required=True), ap.add_argument("--seeds", default="0,1,2,all")
    ap.add_argument("--fault", choices=E.FAULTS), ap.add_argument("--settle", type=int, default=64)
    a = ap.parse_args()
    red = False
    for s in a.seeds.split(","):
        bad, nlate = run(a.tree, a.range, a.work, s, a.fault, a.settle)
        red |= bool(bad)
        print(f"seed {s} late_syncs {nlate}", "PASS" if not bad else
              "FAIL " + "; ".join(f"{k} {len(v)} {v[:3]}" for k, v in bad.items()), flush=True)
    print("START_SN_BENCH", "FAIL" if red else "PASS", a.fault or "")
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())
