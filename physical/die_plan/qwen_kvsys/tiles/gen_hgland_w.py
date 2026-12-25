#!/usr/bin/env python3
"""KV-GRID stage 2: WEST landing-strip tile kv3_hgland_w (option B: own landing start origin).

    python3 -I gen_hgland_w.py --pins-from EA_PINS_JSON --views LAND_VIEW_DIR --bind-cells bind_cells.sv --out DIR

Contents = the flat kv3_hgi_part ft6_i landing group, statement for statement (bind lines u_cland_reader_start_ft6_i_0..4,
u_cland_ft6_i, u_cland_collect_rst_n_t15, u_ft_ft6_o_0), plus the landing START origin the east strip owns in the flat type
(u_cland_origin + raw reset relays) duplicated here (same p_start / straps / relay depth), fed by the new type port
cland_tstart_in_w.  Reset roots rr_t10 / rst_rl_204 (die reset spine) are replaced by relays from the tile release rel_i.
ft6 rank budget: landing -> W strip 1 rank (u_ft_ft6_o_0) -> 4 column ranks -> E strip 2 ranks = the flat 7 stations.
"""
import argparse
import json
import re
from pathlib import Path

H = 1520.64
MASTER = "kv_cland_w1057_ew_94a44"
MW, MH = 43.632, 217.728


def tk(y):
    return round(0.024 + round((y - 0.024) / 0.048) * 0.048, 3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pins-from", required=True, type=Path)
    ap.add_argument("--views", required=True, type=Path)
    ap.add_argument("--bind-cells", required=True, type=Path)
    ap.add_argument("--macro-x", type=float, default=4.32)
    ap.add_argument("--macro-y", type=float, default=1166.4)
    ap.add_argument("--width", type=float, default=103.68)
    ap.add_argument("--rtl-common", required=True, type=Path)
    ap.add_argument("--ctl-y", type=float, default=20.0, help="control pins on the W face start this far above the macro origin y")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--relay-neg", action="store_true", help="last reader-start stage (rst_n/rst_xn drivers) on the falling edge, one extra rising stage before it (macro-visible cycle unchanged)")
    a = ap.parse_args()
    W, mx, my = a.width, a.macro_x, a.macro_y
    name = "kv3_hgland_w"
    o = a.out
    (o / "rtl").mkdir(parents=True, exist_ok=True)
    (o / "tb").mkdir(exist_ok=True)
    (o / "kit_rtl" / "kv3_hgland").mkdir(parents=True, exist_ok=True)
    col = {int(q["name"].split("[")[1][:-1]): q["y"] for q in json.loads(a.pins_from.read_text())["pins"] if q["name"].startswith("b_ft6_i[")}
    assert len(col) == 1057
    mp = json.loads((a.views / "pins.json").read_text())["pins"]
    dp = sorted((int(re.search(r"\[(\d+)\]", p["name"]).group(1)), p["y"]) for p in mp if p["name"].startswith("d["))
    assert len(dp) == 1057
    pins, usedf = [], {"W": set(), "E": set()}

    def put(n, x, y, layer="M4"):
        f = "W" if x == 0.0 else "E"
        k = round((y - 0.024) / 0.048)
        assert k not in usedf[f], (n, y)
        usedf[f].add(k)
        pins.append(dict(name=n, layer=layer, x=x, y=round(0.024 + k * 0.048, 3)))

    for b, y in dp:
        put(f"ft6_i_i[{b}]", 0.0, my + y)
    for b in range(1057):
        put(f"b_ft6_o[{b}]", W, col[b])
    free = (k for k in range(round((my + a.ctl_y - 0.024) / 0.048), 100000) if not ({k - 1, k, k + 1} & usedf["W"]))
    ctl = ["rel_i", "fclk_in_ft6_i", "cland_fstart_in_ft6_i", "cland_tstart_in_w", "strap_ca_efall", "strap_ca_pad"] + \
          [f"strap_ca_k_ft6_i[{i}]" for i in range(6)] + ["cland_up_ready_w", "cland_up_fault_w"]
    for n in ctl:
        k = next(free)
        usedf["W"].add(k)
        pins.append(dict(name=n, layer="M4", x=0.0, y=round(0.024 + k * 0.048, 3)))
    pins.append(dict(name="clk", layer="M5", x=tk(40.0), y=tk(1330.0)))
    assert len({p["name"] for p in pins}) == len(pins)
    (o / "pins.json").write_text(json.dumps(dict(schema="opentallas.die_plan.core_pins.v1", core=name, pins=pins)) + "\n")
    decl = {"clk": ["input", 0, 0], "rel_i": ["input", 0, 0], "fclk_in_ft6_i": ["input", 0, 0],
            "cland_fstart_in_ft6_i": ["input", 0, 0], "cland_tstart_in_w": ["input", 0, 0], "strap_ca_efall": ["input", 0, 0],
            "strap_ca_pad": ["input", 0, 0], "strap_ca_k_ft6_i": ["input", 5, 0], "ft6_i_i": ["input", 1056, 0],
            "b_ft6_o": ["output", 1056, 0], "cland_up_ready_w": ["output", 0, 0], "cland_up_fault_w": ["output", 0, 0]}
    pcls = {}
    for p in pins:
        base = p["name"].split("[")[0]
        pcls[p["name"]] = "clk" if base == "clk" else ("in" if decl[base][0] == "input" else "out")
    # the tile: flat statements verbatim, reset roots localised
    if a.relay_neg:
        RS4 = ("    wire cland_reader_start_ft6_i_3b;\n"
               "    (* keep = \"true\" *) ot_dp_landing_relay u_cland_reader_start_ft6_i_3b (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_3), .q(cland_reader_start_ft6_i_3b));\n"
               "    (* keep = \"true\" *) ot_dp_landing_relay_rep_neg #(.N(35)) u_cland_reader_start_ft6_i_4 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_3b), .q(cland_reader_start_ft6_i_4), .qx(cland_reader_start_ft6_i_4_x));")
    else:
        RS4 = '    (* keep = "true" *) ot_dp_landing_relay_rep #(.N(35)) u_cland_reader_start_ft6_i_4 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_3), .q(cland_reader_start_ft6_i_4), .qx(cland_reader_start_ft6_i_4_x));'

    rtl = f"""// GENERATED by gen_hgland_w.py (KV-GRID stage 2): west landing strip, ft6_i landing + own START origin.  Do not edit.
`timescale 1ns/1ps
`default_nettype none
module {name} (
    input  wire clk, rel_i,
    input  wire fclk_in_ft6_i, cland_fstart_in_ft6_i, cland_tstart_in_w, strap_ca_efall, strap_ca_pad,
    input  wire [5:0] strap_ca_k_ft6_i,
    input  wire [1056:0] ft6_i_i,
    output wire [1056:0] b_ft6_o,
    output wire cland_up_ready_w, cland_up_fault_w
);
    // local reset roots (flat: die reset spine rr_t10 / rst_rl_204 / rst_n): relays from the tile release
    (* keep = "true" *) reg rr_a, rr_t10, rst_rl_204, rst_n;
    always @(posedge clk) begin rr_a <= rel_i; rr_t10 <= rr_a; rst_rl_204 <= rr_a; rst_n <= rr_t10; end
    wire cland_raw_o_0, cland_raw_o_1, cland_raw_o_2, cland_start, cland_start_d;
    (* keep = "true" *) ot_dp_rrelay u_cland_raw_o_0 (.clk(clk), .d(rr_a), .q(cland_raw_o_0));
    (* keep = "true" *) ot_dp_rrelay u_cland_raw_o_1 (.clk(clk), .d(cland_raw_o_0), .q(cland_raw_o_1));
    (* keep = "true" *) ot_dp_rrelay u_cland_raw_o_2 (.clk(clk), .d(cland_raw_o_1), .q(cland_raw_o_2));
    ot_dp_landing_origin_s #(.PADW(1)) u_cland_origin (
        .clk(clk), .rst_raw_n(cland_raw_o_2), .p_start(cland_tstart_in_w), .strap_efall(strap_ca_efall), .strap_pad(strap_ca_pad), .start(cland_start), .start_d(cland_start_d));
    wire cland_reader_start_ft6_i_0, cland_reader_start_ft6_i_1, cland_reader_start_ft6_i_2, cland_reader_start_ft6_i_3, cland_reader_start_ft6_i_4;
    wire [34:0] cland_reader_start_ft6_i_4_x;
    (* keep = "true" *) ot_dp_landing_relay u_cland_reader_start_ft6_i_0 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_start), .q(cland_reader_start_ft6_i_0));
    (* keep = "true" *) ot_dp_landing_relay u_cland_reader_start_ft6_i_1 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_0), .q(cland_reader_start_ft6_i_1));
    (* keep = "true" *) ot_dp_landing_relay u_cland_reader_start_ft6_i_2 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_1), .q(cland_reader_start_ft6_i_2));
    (* keep = "true" *) ot_dp_landing_relay u_cland_reader_start_ft6_i_3 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_2), .q(cland_reader_start_ft6_i_3));
{RS4}
    wire landing_ready_ft6_i, landing_fault_ft6_i;
    wire [1056:0] cland_ft6_i;
    {MASTER} u_cland_ft6_i (
        .fclk(fclk_in_ft6_i), .t_rst_n(cland_fstart_in_ft6_i), .clk(clk), .rst_n(cland_reader_start_ft6_i_4), .strap_k(strap_ca_k_ft6_i), .rst_xn(cland_reader_start_ft6_i_4_x), .d(ft6_i_i), .q(cland_ft6_i),
        .ready(landing_ready_ft6_i), .fault(landing_fault_ft6_i));
    wire cland_reset_rst_n_t15;
    ot_dp_rrelay u_cland_reset_rst_n_t15 (.clk(clk), .d(rst_rl_204), .q(cland_reset_rst_n_t15));
    ot_dp_landing_collect #(.N(1)) u_cland_collect_rst_n_t15 (
        .clk(clk), .rst_n(cland_reset_rst_n_t15), .ready_i({{landing_ready_ft6_i}}),
        .fault_i({{landing_fault_ft6_i}}), .ready_o(cland_up_ready_w), .fault_o(cland_up_fault_w));
    // fclk_out_cland_up_w = the type-level planned tap clk_tNN_w (forwarded-clock export), assigned in the composition
    ot_dp_st #(.W(1056)) u_ft_ft6_o_0 (.clk(clk), .rst_n(rst_n), .d(cland_ft6_i[1055:0]), .ea(cland_ft6_i[1056]), .q(b_ft6_o[1055:0]), .eq(b_ft6_o[1056]));
endmodule
`default_nettype wire
"""
    (o / "rtl" / f"{name}.sv").write_text(rtl)
    cells = a.bind_cells.read_text()
    sub = [re.search(rf"^(?:\(\*[^\n]*\*\)\s*\n)?module {m}\b.*?^endmodule", cells, re.M | re.S).group(0) for m in ("ot_dp_st", "ot_dp_rrelay")]
    land = (a.rtl_common / "ot_dp_clk_landing_ca.sv").read_text()
    land2 = (a.rtl_common / "ot_dp_clk_landing.sv").read_text()
    for m, src in (("ot_dp_landing_origin_s", land), ("ot_dp_landing_relay", land), ("ot_dp_landing_relay_rep", land), ("ot_dp_landing_collect", land2)):
        sub.append(re.search(rf"^(?:\(\*[^\n]*\*\)\s*\n)?module {m}\b.*?^endmodule", src, re.M | re.S).group(0))
    if a.relay_neg:
        sub.append("""(* keep_hierarchy *)
module ot_dp_landing_relay_neg (input wire clk, input wire rst_raw_n, input wire d, output reg q);
    always @(negedge clk) begin
        if (!rst_raw_n) q <= 1'b0;
        else q <= d;
    end
endmodule
(* keep_hierarchy *)
module ot_dp_landing_relay_rep_neg #(parameter integer N = 1) (input wire clk, input wire rst_raw_n, input wire d, output wire q, output wire [N-1:0] qx);
    (* keep = "true" *) ot_dp_landing_relay_neg u_q (.clk(clk), .rst_raw_n(rst_raw_n), .d(d), .q(q));
    for (genvar j = 0; j < N; j++) begin : g_x
        (* keep = "true" *) ot_dp_landing_relay_neg u_r (.clk(clk), .rst_raw_n(rst_raw_n), .d(d), .q(qx[j]));
    end
endmodule""")
    (o / "rtl" / "hgland_cells.sv").write_text("`timescale 1ns/1ps\n// verbatim from the R5f bind_cells.sv and rtl/common (landing origin / relay / collect)\n" + "\n".join(sub) + "\n")
    (o / f"{name}_core.json").write_text(json.dumps(dict(
        schema="opentallas.kv.core_rtl.v1", module=name, type="kv3_hgland", inst="w", port_decl=decl, pin_class=pcls,
        report=dict(straps=[], added=[], gap_bits=[], clock_nets=None),
        files=[str(o / "rtl" / f"{name}.sv"), str(o / "rtl" / "hgland_cells.sv")]), indent=1) + "\n")
    tf = {"buses": ["ft6_i_i", "fclk_in_ft6_i", "cland_fstart_in_ft6_i", "strap_ca_k_ft6_i", "cland_up_ready_w", "cland_up_fault_w", "cland_tstart_in_w", "strap_ca_efall", "strap_ca_pad"],
          "ruling": "KV-GRID landing-strip tile contract (COORD 2026-12-04)",
          "reason": "these ports wire straight to pins of the signed hard landing macro or its status flops; the macro registers its own inputs; timed through the signed child ETM"}
    (o / "recipes_tile.json").write_text(json.dumps({"_default": {"util": 0.55, "sigmax": "M7", "face_flops": False}, name: {"timed_face": tf}}, indent=1) + "\n")
    (o / "kit_rtl/kv3_hgland/kit_rtl.json").write_text('{"hard_macros": {}}\n')
    (o / "hard_children.json").write_text(json.dumps(dict(
        module=name, outline_um=[W, H], children={MASTER: str(a.views)},
        blocks=[dict(inst="u_cland_ft6_i", master=MASTER, x=mx, y=round(my + 0.012, 3), orient="R0")]), indent=1) + "\n")
    (o / "plan_tile.json").write_text(json.dumps(dict(
        die=dict(period_ps=833), clock=dict(insertion_ps=250.0, insertion_tol_ps=40.0),
        partition_types=dict(kv3_hgland=dict(hard_cores=[dict(inst="w", module=name, outline_um=[W, H], pins_file="pins.json")]))), indent=1) + "\n")
    print(json.dumps(dict(pins=len(pins), width=W, fanout_um=round(W - mx - MW, 3), macro=[mx, my, mx + MW, my + MH])))


if __name__ == "__main__":
    main()
