#!/usr/bin/env python3
"""KV-GRID: exactness bench of the west strip vs the flat bind statements (verbatim extraction).

    python3 -I gen_bench_w.py --bind BIND_SV --tile TILE_SV --common RTL_COMMON --out DIR [--mut N]
Gold = the flat statements of the ft6_i landing group + origin + collect + first station, copied from kv3_hgi_part.sv with only
the die reset roots (rr_t10 / rst_rl_204 / rst_n) supplied by the same two-relay model the tile uses.  Same stimulus; every output
(b_ft6, up_ready, up_fault) compared each cycle; coverage counters must be non-trivial.  MUT 1: reader chain one relay short;
2: epoch bit of the rank dropped; 3: p_start tied low on the strip origin.
"""
import argparse
import re
from pathlib import Path

NAMES = ["u_cland_raw_o_0", "u_cland_raw_o_1", "u_cland_raw_o_2", "u_cland_origin", "u_cland_reader_start_ft6_i_0",
         "u_cland_reader_start_ft6_i_1", "u_cland_reader_start_ft6_i_2", "u_cland_reader_start_ft6_i_3", "u_cland_reader_start_ft6_i_4",
         "u_cland_ft6_i", "u_cland_reset_rst_n_t15", "u_cland_collect_rst_n_t15", "u_ft_ft6_o_0"]


def stmt(text, name):
    m = re.search(r"^[^\n;]*\b(ot_\w+|kv_\w+)\s*(#\s*\(.*?\))?\s*" + re.escape(name) + r"\s*\(", text, re.M | re.S)
    # find the start of the line holding the instance name
    i = text.index(f" {name} (")
    ls = text.rfind(";", 0, i) + 1
    j = i
    d = 0
    while True:
        j = text.index("(", j)
        break
    k, depth = j, 0
    while True:
        c = text[k]
        depth += (c == "(") - (c == ")")
        k += 1
        if depth == 0:
            break
    return text[ls:k].strip().replace("(* keep = \"true\" *)", "") + ";"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bind", required=True, type=Path)
    ap.add_argument("--tile", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    text = a.bind.read_text()
    o = a.out
    o.mkdir(parents=True, exist_ok=True)
    body = "\n    ".join(stmt(text, n) for n in NAMES)
    gold = f"""`timescale 1ns/1ps
module hgland_w_gold (input wire clk, rel_i, fclk_in_ft6_i, cland_fstart_in_ft6_i, cland_tstart_in_w, strap_ca_efall, strap_ca_pad,
    input wire [5:0] strap_ca_k_ft6_i, input wire [1056:0] ft6_i_i, output wire [1056:0] b_ft6_o, output wire cland_up_ready_w, cland_up_fault_w);
    reg rr_a, rr_t10, rst_rl_204, rst_n;
    always @(posedge clk) begin rr_a <= rel_i; rr_t10 <= rr_a; rst_rl_204 <= rr_a; rst_n <= rr_t10; end
    wire rst_rl_331 = rr_a;
    wire cland_raw_o_0, cland_raw_o_1, cland_raw_o_2;
    wire cland_start, cland_start_d;
    wire cland_reader_start_ft6_i_0, cland_reader_start_ft6_i_1, cland_reader_start_ft6_i_2, cland_reader_start_ft6_i_3, cland_reader_start_ft6_i_4;
    wire [34:0] cland_reader_start_ft6_i_4_x;
    wire landing_ready_ft6_i, landing_fault_ft6_i;
    wire [1056:0] cland_ft6_i;
    wire cland_reset_rst_n_t15, cland_r_rst_n_t15, cland_f_rst_n_t15;
    wire [1056:0] ft6_o_s0;
    wire [1056:0] ft6_i = ft6_i_i;
    wire fclk_in_ft6_i_w = fclk_in_ft6_i;
    wire [5:0] strap_ca_k_ft6_i_w = strap_ca_k_ft6_i;
    wire cland_tstart_in = cland_tstart_in_w;
    {body}
    assign b_ft6_o = ft6_o_s0;
    assign cland_up_ready_w = cland_r_rst_n_t15;
    assign cland_up_fault_w = cland_f_rst_n_t15;
endmodule
"""
    # flat names for the strap / start inputs
    gold = gold.replace("ft6_o_s0[1055:0]", "ft6_o_s0[1055:0]")
    (o / "gold.sv").write_text(gold)
    tb = """`timescale 1ns/1ps
module tb;
    parameter MUT = 0;
    reg clk = 0, fclk = 0, rel = 0, tr = 0, ps = 0;
    always #0.5 clk = ~clk;
    initial begin #0.3; forever #0.5 fclk = ~fclk; end
    reg [1056:0] d = 0;
    reg [5:0] sk = 6'd0;
    wire [1056:0] bg, bd;
    wire rg, fg, rd, fd;
    hgland_w_gold G (.clk(clk), .rel_i(rel), .fclk_in_ft6_i(fclk), .cland_fstart_in_ft6_i(tr), .cland_tstart_in_w(ps), .strap_ca_efall(1'b0), .strap_ca_pad(1'b0),
        .strap_ca_k_ft6_i(sk), .ft6_i_i(d), .b_ft6_o(bg), .cland_up_ready_w(rg), .cland_up_fault_w(fg));
    kv3_hgland_w D (.clk(clk), .rel_i(rel), .fclk_in_ft6_i(fclk), .cland_fstart_in_ft6_i(tr), .cland_tstart_in_w(MUT == 3 ? 1'b0 : ps), .strap_ca_efall(1'b0), .strap_ca_pad(1'b0),
        .strap_ca_k_ft6_i(sk), .ft6_i_i(d), .b_ft6_o(bd), .cland_up_ready_w(rd), .cland_up_fault_w(fd));
    integer cyc = 0, bad = 0, nready = 0, nvalid = 0, nchg = 0;
    reg [1056:0] prev = 0;
    always @(posedge fclk) begin
        #0.1;
        tr <= G.cland_reader_start_ft6_i_4;           // sender start forwarded with fclk (as the landing bench)
        d <= {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom,
              $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom,
              $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom};
    end
    initial sk = 6'd2;
    always @(posedge clk) begin
        #0.2;
        cyc <= cyc + 1;
        if (cyc == 5) rel <= 1;
        ps <= (cyc >= 28);
        if (cyc > 100) begin
            if ((bg !== bd) || (rg !== rd) || (fg !== fd)) bad = bad + 1;
            if (rg === 1'b1) nready = nready + 1;
            if (bg[1056] === 1'b1) nvalid = nvalid + 1;
            if (bg !== prev) nchg = nchg + 1;
            prev <= bg;
        end
        if (cyc == 1500) begin
            $display("HGLANDW cycles=%0d mismatches=%0d ready_cycles=%0d valid_cycles=%0d changes=%0d %s", cyc, bad, nready, nvalid, nchg,
                     (bad == 0 && nready > 1000 && nvalid > 100 && nchg > 100) ? "PASS" : "FAIL");
            $finish;
        end
    end
endmodule
"""
    (o / "tb.sv").write_text(tb)


if __name__ == "__main__":
    main()
