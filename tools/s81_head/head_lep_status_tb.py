#!/usr/bin/env python3
"""head_lep_status_tb.py: bench of the HEAD East-split landing status collectors (HEAD-HL8 12-05).

    head_lep_status_tb.py PUB TOP OUT.sv [--base-pub DIR --base-top TOP] [--plan PLAN --base-plan PLAN] [--root lep0N_h:lepk_o0]

PUB = published wrappers of a plan, TOP = its bound s81_head_top.sv.  From the wrappers it copies, verbatim, every
ot_dp_landing_face / ot_dp_landing_collect instance in the cone of the root monitor status (default hub piece
cland_up_*_lepk_o0), following the die top's cland_mon_* nets into the ring and West pieces; nets with no status
instance behind them are the leaves (landing ring ok / bad).  OUT.sv = module tb_lepk_status_check(ck, done, errors):
  per leaf  the root ready rises exactly D(leaf) edges after that leaf (every other leaf long ready), never before
  random    (16 rise orders) root ready(t) == AND over leaves of leaf_ready(t - D(leaf)) under random monotone rise orders
  fault     a fault on one leaf reaches the root exactly D(leaf) edges later and holds
D(leaf) is the flop count of the copied path.  With --base-pub / --base-top and --plan / --base-plan the D of every leaf
must move vs the base by exactly the plan's change in clock.landing_status_input_stages on the pieces its path crosses
(generator exit 3 otherwise).  OT_LEPK_STATUS_MUT=<n> (define) ties the ready of leaf n inside the cone to 1: FAIL."""
import argparse
import json
import re
import sys
from pathlib import Path

PIECES = {"lep0N_h": ("hd_lep0N_h_part.sv", "hd_lep0N_h"), "lep0N": ("ot_s81hd_lep0N.sv", "hd_lep0N"),
          "lep0N_w": ("hd_lep0N_w_part.sv", "hd_lep0N_w")}
INST = re.compile(r"ot_dp_landing_(face|collect)\s*(?:#\(\.N\((\d+)\)\))?\s+(\w+)\s*\((.*?)\);", re.S)


def pins(body):
    return {k: v.strip() for k, v in re.findall(r"\.(\w+)\(\s*((?:\{[^}]*\})|[^()]*)\s*\)", body)}


def nets(v):
    return [x.strip() for x in v.strip("{} \n").split(",")]


def parse(text):
    """-> {output net: dict(kind, name, n, inputs [nets], kind_out 'ready'|'fault'|'face')}"""
    drv = {}
    for kind, n, name, body in INST.findall(text):
        p = pins(body)
        if kind == "face":
            drv[p["q"]] = dict(name=name, inputs=[p["d"]])
        else:
            drv[p["ready_o"]] = dict(name=name, inputs=nets(p["ready_i"]), reduce="&")
            drv[p["fault_o"]] = dict(name=name, inputs=nets(p["fault_i"]), reduce="|")
    return drv


def top_links(top):
    """{(instance, dn port): (instance, up port)} from the die top's cland_mon_<inst>__<bus>_ready|fault nets"""
    up, dn = {}, {}
    heads = list(re.finditer(r"^[ \t]+[A-Za-z_]\w*[ \t]+(?:#\(.*\)[ \t]*)?(\w+)[ \t]*\($", top, re.M))
    for i, m in enumerate(heads):
        inst = m.group(1)
        block = top[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(top)]
        for d, port, net in re.findall(r"\.cland_(up|dn)_((?:ready|fault)_\w+)\(\s*(cland_mon_\w+)\s*\)", block):
            if d == "up":
                up[net] = (inst, f"cland_up_{port}")
            else:
                dn[(inst, f"cland_dn_{port}")] = net
    return {k: up[v] for k, v in dn.items() if v in up}


def cone(pub, top, root_inst, root_bus):
    """-> (flops {key: dict}, leaves [keys], root ready key, root fault key); key = (inst, net)"""
    drv = {i: parse((Path(pub) / f).read_text(errors="replace")) for i, (f, _t) in PIECES.items() if (Path(pub) / f).is_file()}
    links = top_links(Path(top).read_text(errors="replace"))
    flops, leaves = {}, []

    def walk(inst, net):
        key = (inst, net)
        if key in flops or key in leaves:
            return key
        d = drv.get(inst, {}).get(net)
        if d is None:
            src = links.get((inst, net))
            if src and src[0] in drv:                      # a die-top wire: same signal, other piece
                flops[key] = dict(wire=walk(*src))
            else:
                leaves.append(key)
            return key
        flops[key] = None
        flops[key] = dict(inputs=[walk(inst, x) for x in d["inputs"] if not re.fullmatch(r"\d+'b[01]+", x)],
                          reduce=d.get("reduce", "&"), name=d["name"])
        return key
    r = walk(root_inst, f"cland_up_ready_{root_bus}")
    f = walk(root_inst, f"cland_up_fault_{root_bus}")
    if "inputs" not in (flops.get(r) or {}):
        raise SystemExit(f"root {root_inst} cland_up_ready_{root_bus} is not a status flop in {pub}")
    return flops, leaves, r, f


def depths(flops, leaves, root):
    """{leaf: set of flop counts to root}"""
    out = {}

    def go(k, n, seen):
        if k in seen:
            raise SystemExit(f"status loop at {k}")
        d = flops.get(k)
        if d is None:
            out.setdefault(k, set()).add(n)
        elif "wire" in d:
            go(d["wire"], n, seen | {k})
        else:
            for x in d["inputs"]:
                go(x, n + 1, seen | {k})
    go(root, 0, frozenset())
    bad = {k: v for k, v in out.items() if len(v) != 1}
    if bad:
        raise SystemExit(f"leaf with reconvergent status paths of different depth: {bad}")
    return {k: v.pop() for k, v in out.items()}


def stage_count(plan, inst):
    t = plan["partition_types"].get(PIECES[inst][1], {}).get("clock", {})
    return {r: len(v) for r, v in (t.get("landing_status_input_stages") or {}).get("agg", {}).items()}


def expected_delta(plan, base, flops, root):
    """{leaf: plan stage change on the path}: a path crosses stage list agg.<ring> of a piece when its net is that ring's
    ok (landing ok leaf) or face flop of that input"""
    out = {}

    def go(k, add, seen):
        d = flops.get(k)
        inst, net = k
        m = re.fullmatch(r"cland_ok_(\w+)|cland_sin_r_agg_(\w+)_\d+", net)
        if d is None:
            ring = re.fullmatch(r"cland_ok_(\w+)", net)
            if ring:
                add += stage_count(plan, inst).get(ring.group(1), 0) - stage_count(base, inst).get(ring.group(1), 0)
            out[k] = add
        elif "wire" in d:
            go(d["wire"], add, seen)
        else:
            face = re.fullmatch(r"cland_dn_fq_ready_(\w+)", net)
            if face:                                           # the face flop of a same-region status input
                ring = face.group(1)
                add += stage_count(plan, inst).get(ring, 0) - stage_count(base, inst).get(ring, 0)
            for x in d["inputs"]:
                go(x, add, seen)
    go(root, 0, set())
    return out


def ident(k):
    return re.sub(r"\W", "_", f"{k[0]}__{k[1]}")


def emit(pub, top, root_inst, root_bus):
    flops, leaves, rr, rf = cone(pub, top, root_inst, root_bus)
    dr, df = depths(flops, leaves, rr), depths(flops, leaves, rf)
    rl = [k for k in leaves if k in dr]
    fl = []
    for k in rl:                                               # the fault leaf that travels beside each ready leaf
        pair = (k[0], k[1].replace("cland_ok_", "cland_bad_").replace("ready", "fault"))
        if df.get(pair) != dr[k]:
            raise SystemExit(f"ready leaf {k} depth {dr[k]} has no fault partner of the same depth ({pair}: {df.get(pair)})")
        fl.append(pair)
    n = len(rl)
    L = ["// generated by tools/s81_head/head_lep_status_tb.py -- do not edit",
         "module tb_lepk_status_dut(input wire ck, input wire rstn, input wire [%d:0] ok, input wire [%d:0] bad," % (n - 1, n - 1),
         "                          output wire root_ready, output wire root_fault);"]
    for i, k in enumerate(rl):
        L += [f"  wire {ident(k)};", f"`ifdef OT_LEPK_STATUS_MUT",
              f"  assign {ident(k)} = (`OT_LEPK_STATUS_MUT == {i}) ? 1'b1 : ok[{i}];", "`else", f"  assign {ident(k)} = ok[{i}];", "`endif",
              f"  wire {ident(fl[i])} = bad[{i}];"]
    L += [f"  wire {ident(k)};" for k in flops]
    done = set()
    for k, d in flops.items():
        if "wire" in d:
            L.append(f"  assign {ident(k)} = {ident(d['wire'])};")
        elif (k[0], d["name"]) not in done:
            done.add((k[0], d["name"]))
            pair = [(kk, dd) for kk, dd in flops.items() if dd and dd.get("name") == d["name"] and kk[0] == k[0]]
            if d["name"].startswith("u_cland_face"):
                L.append(f"  ot_dp_landing_face {k[0]}__{d['name']} (.clk(ck), .d({ident(d['inputs'][0])}), .q({ident(k)}));")
            else:
                r = next(((kk, dd) for kk, dd in pair if dd["reduce"] == "&"), None)
                f = next(((kk, dd) for kk, dd in pair if dd["reduce"] == "|"), None)
                if not (r and f):
                    raise SystemExit(f"collector {k[0]}/{d['name']} not in both the ready and the fault cone")
                L.append("  ot_dp_landing_collect #(.N(%d)) %s__%s (.clk(ck), .rst_n(rstn), .ready_i({%s}), .fault_i({%s}), "
                         ".ready_o(%s), .fault_o(%s));" % (len(r[1]["inputs"]), k[0], d["name"], ", ".join(map(ident, r[1]["inputs"])),
                                                           ", ".join(map(ident, f[1]["inputs"])), ident(r[0]), ident(f[0])))
    L += [f"  assign root_ready = {ident(rr)};", f"  assign root_fault = {ident(rf)};", "endmodule", ""]
    D = [dr[k] for k in rl]
    dmax = max(D)
    L += ["module tb_lepk_status_check(input wire ck, output reg done, output integer errors);",
          f"  localparam integer N = {n}, DMAX = {dmax};", "  integer D [0:N-1];",
          "  reg rstn; reg [N-1:0] ok, bad; wire rr, rf;",
          "  tb_lepk_status_dut u_dut(.ck(ck), .rstn(rstn), .ok(ok), .bad(bad), .root_ready(rr), .root_fault(rf));",
          "  reg [N-1:0] hist [0:DMAX+1]; integer i, j, t, seed, trial; reg want;",
          "  task step; begin @(negedge ck); end endtask",
          "  task boot(input [N-1:0] v); begin rstn = 0; ok = v; bad = 0; repeat (DMAX + 4) step(); rstn = 1; end endtask",
          "  initial begin", "    done = 0; errors = 0; seed = 7;"]
    L += [f"    D[{i}] = {d};  // {k[0]}.{k[1]}" for i, (k, d) in enumerate(zip(rl, D))]
    L += ["    for (i = 0; i < N; i = i + 1) begin", "      boot({N{1'b1}} ^ ({{(N-1){1'b0}}, 1'b1} << i)); repeat (3 * DMAX) step();",
          "      if (rr !== 1'b0) begin errors = errors + 1; $display(\"STATUS FAIL ready without leaf %0d\", i); end",
          "      ok[i] = 1; t = 0; while (rr !== 1'b1 && t < 4 * DMAX) begin step(); t = t + 1; end",
          "      if (t != D[i]) begin errors = errors + 1; $display(\"STATUS FAIL leaf %0d ready depth %0d want %0d\", i, t, D[i]); end",
          "      bad[i] = 1; t = 0; while (rf !== 1'b1 && t < 4 * DMAX) begin step(); t = t + 1; end",
          "      if (t != D[i]) begin errors = errors + 1; $display(\"STATUS FAIL leaf %0d fault depth %0d want %0d\", i, t, D[i]); end",
          "      repeat (DMAX) step(); if (rf !== 1'b1) begin errors = errors + 1; $display(\"STATUS FAIL fault %0d dropped\", i); end",
          "    end",
          "    for (trial = 0; trial < 16; trial = trial + 1) begin",
          "      boot(0); for (j = 0; j <= DMAX + 1; j = j + 1) hist[j] = 0;",
          "      for (t = 0; t < 40 * DMAX; t = t + 1) begin",
          "        for (i = 0; i < N; i = i + 1) if (!ok[i] && ($urandom(seed) % 16) == 0) ok[i] = 1; else seed = seed + 1;",
          "        hist[0] = ok; step();",
          "        for (j = DMAX + 1; j > 0; j = j - 1) hist[j] = hist[j-1];",
          "        want = 1; for (i = 0; i < N; i = i + 1) want = want & hist[D[i]][i];",
          "        if (t > DMAX + 1 && rr !== want) begin errors = errors + 1; if (errors < 20) $display(\"STATUS FAIL trial %0d t %0d ready %b want %b\", trial, t, rr, want); end",
          "      end",
          "      if (rr !== 1'b1 || rf !== 1'b0) begin errors = errors + 1; $display(\"STATUS FAIL trial %0d end ready %b fault %b\", trial, rr, rf); end",
          "    end",
          "    $display(\"LEPK_STATUS leaves=%0d dmax=%0d errors=%0d %s\", N, DMAX, errors, errors == 0 ? \"PASS\" : \"FAIL\");",
          "    done = 1;", "  end", "endmodule", "",
          "`ifdef OT_LEPK_STATUS_MAIN", "module tb_lepk_status_main;", "  reg ck = 0; always #1 ck = ~ck;",
          "  wire done; integer errors;", "  tb_lepk_status_check u(.ck(ck), .done(done), .errors(errors));",
          "  initial begin wait (done === 1'b1); $finish; end", "endmodule", "`endif", ""]
    return "\n".join(L), {k: d for k, d in zip(rl, D)}, flops, rr


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pub"); ap.add_argument("top"); ap.add_argument("out")
    ap.add_argument("--base-pub"); ap.add_argument("--base-top"); ap.add_argument("--plan"); ap.add_argument("--base-plan")
    ap.add_argument("--root", default="lep0N_h:lepk_o0")
    a = ap.parse_args(argv)
    ri, rb = a.root.split(":")
    sv, D, flops, rr = emit(a.pub, a.top, ri, rb)
    Path(a.out).write_text(sv)
    for k, d in D.items():
        print(f"STATUS_LEAF {k[0]}.{k[1]} depth {d}")
    if a.base_pub:
        _s, B, _f, _r = emit(a.base_pub, a.base_top or a.top, ri, rb)
        plan, base = json.loads(Path(a.plan).read_text()), json.loads(Path(a.base_plan).read_text())
        want = expected_delta(plan, base, flops, rr)
        bad = [(k, D[k], B.get(k), want.get(k)) for k in D if k not in B or D[k] - B[k] != want.get(k)] + \
              [(k, None, B[k], None) for k in B if k not in D]
        for k, d, b, w in bad:
            print(f"STATUS_DEPTH FAIL {k[0]}.{k[1]} depth {b} -> {d}, plan stage change {w}")
        print(f"STATUS_DEPTH leaves {len(D)} base {len(B)} mismatches {len(bad)}")
        return 3 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
