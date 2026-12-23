#!/usr/bin/env python3
"""start_cells.py : REAL ASAP7 cells for the die START stages (replaces the NOT-REAL anchors of start_clk_anchor.py).

Interface-preserving gate-level modules: every RTL stage module of start_stages.sv gets a structural twin with the SAME ports, so the provider text
only renames the module (ot_dp_landing_origin -> ot_dp_landing_origin_gl_p<PAD>_f<EDGE_FALL>, ot_dp_rrelay -> ot_dp_rrelay_gl):

  origin  (ot_dp_landing_origin #(PAD, EDGE_FALL): sf (negedge, no reset) -> s0 -> s1 -> s2 -> PAD flops, synchronous reset rst_raw_n)
          DFFHQNx1 inverts, so every flop stores its TRUE value x_k and drives QN = ~x_k;  D_k = NOR2(QN_{k-1}, rst_h) = x_{k-1} & !rst_h  with
          rst_h = INV(rst_raw_n) (one inverter per stage).  First flop: D = NOR2(~p_start, rst_h): ~p_start is the QN of sf (EDGE_FALL: sf is a
          DFFLQNx1, no reset, D = p_start) or one INVx1 on p_start.  Output start = INV(QN_last).  Cells per stage: flops, flops NOR2xp33 (the
          EDGE_FALL flop has none), 1 INV reset, 1 INV out, 1 INV in (rise form only).
  rrelay  (ot_dp_rrelay, tools/die_plan/gen_rtl.py: q <= d, no reset): DFFHQNx1 + INVx1 (q = ~QN).
  negq    (the provider's falling-edge output flop: always @(negedge clk) if (!rst) q <= 0 else q <= d, one per START output with launch "fall", inline in
          start_stages.sv): DFFLQNx1 + NOR2xp33 (D = NOR(INV(d), rst_h)) + 2 INVx1 (rst, d) + 1 INVx1 out.
  root    (ot_dp_landing_root #(SETTLE)): a counter, not generated here (yosys + abc); listed as UNMAPPED in the report.

Cell footprints in sites (0.054 x 0.27 um, LEF asap7sc7p5t_28_R_1x): DFFHQNx1 / DFFLQNx1 20, NOR2xp33 4, INVx1 3, BUFx4 7.
asap7_sim_models(): zero-delay behavioural models of the four cells for the equivalence bench (test_start_cells.py), not a timing model.
"""
import argparse
import json
import re
import sys
from pathlib import Path

DFF, NOR, INV, BUF = 20, 4, 3, 7          # sites
ORIGIN_MODULE, RELAY_MODULE = "ot_dp_landing_origin", "ot_dp_rrelay"


def origin_name(pad, fall):
    return f"{ORIGIN_MODULE}_gl_p{int(pad)}_f{int(bool(fall))}"


RELAY_GL = f"{RELAY_MODULE}_gl"
NEGQ_GL = "ot_dp_negq_gl"


def sim_models():
    return """// zero-delay behavioural models of the ASAP7 cells the START stages use (bench only)
module DFFHQNx1_ASAP7_75t_R (input CLK, input D, output reg QN); always @(posedge CLK) QN <= ~D; endmodule
module DFFLQNx1_ASAP7_75t_R (input CLK, input D, output reg QN); always @(negedge CLK) QN <= ~D; endmodule
module NOR2xp33_ASAP7_75t_R (input A, input B, output Y); assign Y = ~(A | B); endmodule
module INVx1_ASAP7_75t_R (input A, output Y); assign Y = ~A; endmodule
"""


def origin_gl(pad, fall):
    """-> (verilog text, {cell: count}) of the structural twin of ot_dp_landing_origin #(PAD=pad, EDGE_FALL=fall)"""
    if pad < 0:
        raise ValueError("PAD < 0")
    n = origin_name(pad, fall)
    L = [f"module {n} (input wire clk, input wire rst_raw_n, input wire p_start, output wire start);",
         "    wire rst_h;", "    INVx1_ASAP7_75t_R u_rsth (.A(rst_raw_n), .Y(rst_h));"]
    cnt = {"INVx1": 1}
    if fall:
        L += ["    wire qn_sf;", "    DFFLQNx1_ASAP7_75t_R u_sf (.CLK(clk), .D(p_start), .QN(qn_sf));"]
        prev = "qn_sf"; cnt["DFFLQNx1"] = 1
    else:
        L += ["    wire p_n;", "    INVx1_ASAP7_75t_R u_in (.A(p_start), .Y(p_n));"]
        prev = "p_n"; cnt["INVx1"] += 1
    names = ["s0", "s1", "s2"] + [f"pd{k}" for k in range(pad)]
    for k, nm in enumerate(names):
        L += [f"    wire d_{nm}, qn_{nm};",
              f"    NOR2xp33_ASAP7_75t_R u_n_{nm} (.A({prev}), .B(rst_h), .Y(d_{nm}));",
              f"    DFFHQNx1_ASAP7_75t_R u_{nm} (.CLK(clk), .D(d_{nm}), .QN(qn_{nm}));"]
        prev = f"qn_{nm}"
    L += [f"    INVx1_ASAP7_75t_R u_out (.A({prev}), .Y(start));", "endmodule", ""]
    cnt["INVx1"] += 1
    cnt["NOR2xp33"] = len(names); cnt["DFFHQNx1"] = len(names)
    return "\n".join(L), cnt


def relay_gl():
    return (f"module {RELAY_GL} (input wire clk, input wire d, output wire q);\n    wire qn;\n"
            "    DFFHQNx1_ASAP7_75t_R u_f (.CLK(clk), .D(d), .QN(qn));\n    INVx1_ASAP7_75t_R u_o (.A(qn), .Y(q));\nendmodule\n",
            {"DFFHQNx1": 1, "INVx1": 1})


def negq_gl():
    return (f"module {NEGQ_GL} (input wire clk, input wire rst_raw_n, input wire d, output wire q);\n    wire rst_h, d_n, dd, qn;\n"
            "    INVx1_ASAP7_75t_R u_r (.A(rst_raw_n), .Y(rst_h));\n    INVx1_ASAP7_75t_R u_d (.A(d), .Y(d_n));\n"
            "    NOR2xp33_ASAP7_75t_R u_n (.A(d_n), .B(rst_h), .Y(dd));\n    DFFLQNx1_ASAP7_75t_R u_f (.CLK(clk), .D(dd), .QN(qn));\n"
            "    INVx1_ASAP7_75t_R u_o (.A(qn), .Y(q));\nendmodule\n", {"DFFLQNx1": 1, "NOR2xp33": 1, "INVx1": 3})


def sites(cnt):
    return sum(cnt.get(k, 0) * w for k, w in (("DFFHQNx1", DFF), ("DFFLQNx1", DFF), ("NOR2xp33", NOR), ("INVx1", INV), ("BUFx4", BUF)))


def library(doc):
    """start_stages.json -> (verilog of every twin module that occurs, report dict)"""
    if doc.get("schema") != "ot_start_stages/1":
        raise ValueError(f"schema {doc.get('schema')!r}")
    combos, unmapped, relays, negs = {}, [], 0, 0
    for s in doc["stages"]:
        if s.get("module") == ORIGIN_MODULE:
            combos.setdefault((int(s["pad"]), bool(s["edge_fall"])), []).append(s)
            nflops = 3 + int(s["pad"]) + int(bool(s["edge_fall"])) + len(s.get("neg_outputs") or ())      # + one falling-edge output flop per neg output
            if nflops != int(s["flops"]):
                raise ValueError(f"stage {s['id']}: manifest says {s['flops']} flops, PAD {s['pad']} EDGE_FALL {s['edge_fall']} neg outputs {len(s.get('neg_outputs') or ())} has {nflops}")
            negs += len(s.get("neg_outputs") or ())
        else:
            unmapped.append(s["id"])
        relays += len(s.get("reset_relays", ()))
    text, rep = [sim_header()], dict(modules={}, unmapped_stages=unmapped, relay_flops=relays)
    for (pad, fall), ss in sorted(combos.items()):
        t, c = origin_gl(pad, fall)
        text.append(t); rep["modules"][origin_name(pad, fall)] = dict(stages=len(ss), cells=c, sites=sites(c))
    if relays:
        t, c = relay_gl(); text.append(t); rep["modules"][RELAY_GL] = dict(stages=relays, cells=c, sites=sites(c))
    if negs:
        t, c = negq_gl(); text.append(t); rep["modules"][NEGQ_GL] = dict(stages=negs, cells=c, sites=sites(c))
    rep["negq_flops"] = negs
    rep["stages_mapped"] = sum(v["stages"] for k, v in rep["modules"].items() if k not in (RELAY_GL, NEGQ_GL))
    rep["cells_total"] = sum(sum(v["cells"].values()) * v["stages"] for v in rep["modules"].values())
    return "\n".join(text), rep


def sim_header():
    return "// start_cells.py: structural twins of the START stage modules (ASAP7 cells); cell models: start_cells.sim_models()\n"


def retarget(provider_sv):
    """start_stages.sv with every origin / relay instance renamed to its twin (same ports, same nets, parameters read from the instance); the root counter stays RTL"""
    out, n1 = re.subn(rf"\b{ORIGIN_MODULE}\s*#\(\s*\.PAD\((\d+)\)\s*,\s*\.EDGE_FALL\((\d+)\)\s*\)\s*(u_st_\w+)",
                      lambda m: f"{origin_name(int(m.group(1)), int(m.group(2)))} {m.group(3)}", provider_sv)
    out, n2 = re.subn(rf"\b{RELAY_MODULE}\b(\s+u_rrly_)", RELAY_GL + r"\1", out)
    out, n3 = re.subn(r"    \(\* keep = \"true\" \*\) reg (negq_\w+);\n    always @\(negedge (\w+)\) if \(!(\w+)\) \1 <= 1'b0; else \1 <= (\w+);",
                      lambda m: f"    wire {m.group(1)};\n    {NEGQ_GL} u_{m.group(1)} (.clk({m.group(2)}), .rst_raw_n({m.group(3)}), .d({m.group(4)}), .q({m.group(1)}));", out)
    return out, n1, n2, n3


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("stages"); ap.add_argument("--provider-sv"); ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    doc = json.loads(Path(a.stages).read_text())
    text, rep = library(doc)
    o = Path(a.out); o.mkdir(parents=True, exist_ok=True)
    (o / "start_cells_gl.v").write_text(text); (o / "asap7_sim_models.v").write_text(sim_models())
    if a.provider_sv:
        txt, n1, n2, n3 = retarget(Path(a.provider_sv).read_text())
        if (n1, n2, n3) != (rep["stages_mapped"], rep["relay_flops"], rep["negq_flops"]):
            print("START_CELLS FAIL provider text has", n1, "origins,", n2, "relays,", n3, "falling output flops; manifest", rep["stages_mapped"], rep["relay_flops"], rep["negq_flops"]); return 1
        (o / "start_stages_gl.sv").write_text(txt)
    (o / "start_cells_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    print("START_CELLS", json.dumps({k: rep[k] for k in ("stages_mapped", "relay_flops", "negq_flops", "cells_total")}), "unmapped", len(rep["unmapped_stages"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
