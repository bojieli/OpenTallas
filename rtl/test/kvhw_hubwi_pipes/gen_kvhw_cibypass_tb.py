#!/usr/bin/env python3
"""FUND-KVHUB 12-03: lockstep bench of the optional hr_cdc_ci core bypass (kv_hubwi_parent_stations.core_bypass).
A mini parent holds the REAL core wrapper RTL (bind/kv_host_wi/wrappers_s/qkd_hr_cdc_ci) wired the way the host parent wires
it (read-return write enable a flop that only ever loads 0, pop = !empty, e_rdv / outst observers).  The generator rewrites
it in both forms (dead: core kept; soft: core gone) and every observable is compared each cycle under random traffic and
mid-run resets.  usage: gen_kvhw_cibypass_tb.py ROOT OUT [MUT_SAMECLK | MUT_DEPTH | MUT_RXWR]"""
import re
import sys
from pathlib import Path

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
mut = sys.argv[3] if len(sys.argv) > 3 else ""
sys.path.insert(0, str(ROOT / "tools/die_plan"))
import kv_hubwi_parent_stations as ps  # noqa: E402

WRAP = (ROOT / "physical/die_plan/qwen_kvsys/bind/kv_host_wi/wrappers_s/qkd_hr_cdc_ci/qkd_hr_cdc_ci.sv").read_text()
MINI = r"""module mini (ck, rst_n, i_rv, ox_wr, ox_d, ox_rd, ox_full, ox_empty, ox_q, obs);
  input wire ck, rst_n, i_rv, ox_wr, ox_rd;
  input wire [288:0] ox_d;
  output wire ox_full, ox_empty;
  output wire [288:0] ox_q;
  output wire [264:0] obs;
  wire rx_empty, rx_pop, rx_ovf;
  wire [255:0] rx_head;
  reg irv_q, e_rdv;
  reg [5:0] outst;
  assign rx_pop = !rx_empty;
  always @(posedge ck or negedge rst_n)
    if (!rst_n) irv_q <= 1'h0;
    else irv_q <= 1'h0;
  always @(posedge ck or negedge rst_n)
    if (!rst_n) begin e_rdv <= 1'b0; outst <= 6'd0; end
    else begin e_rdv <= rx_pop; outst <= outst - {5'd0, rx_pop}; end
  assign obs = {e_rdv, outst, rx_empty, rx_ovf, rx_pop ? rx_head : 256'd0};
  qkd_hr_cdc_ci host__qkd_hr_cdc_ci (
    .ck(ck),
    .u_ox__rd(ox_rd),
    .u_ox__rdata(ox_q),
    .u_ox__rempty(ox_empty),
    .u_ox__rrst_n(rst_n),
    .u_ox__wdata(ox_d),
    .u_ox__wfull(ox_full),
    .u_ox__wr(ox_wr),
    .u_ox__wrst_n(rst_n),
    .u_rx__ovf(rx_ovf),
    .u_rx__rd(rx_pop),
    .u_rx__rdata(rx_head),
    .u_rx__rempty(rx_empty),
    .u_rx__rrst_n(rst_n),
    .u_rx__wdata(ox_d[255:0]),
    .u_rx__wr(irv_q),
    .u_rx__wrst_n(rst_n)
  );
endmodule
"""
load = {"qkd_hr_cdc_ci": WRAP}.__getitem__
item = {"inst": "host__qkd_hr_cdc_ci", "dead": ["u_rx__"]}
dead, _ = ps.core_bypass(MINI, load, [item])
soft, _ = ps.core_bypass(MINI, load, [dict(item, soft=["u_ox__"])])
ref = MINI
dead = dead.replace("module mini ", "module mini_dead ")
soft = soft.replace("module mini ", "module mini_soft ")


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


if mut == "MUT_SAMECLK":       # the soft FIFO is not the core's FIFO: two-flop synchroniser form
    soft = once(soft, ".SAMECLK(1)", ".SAMECLK(0)")
elif mut == "MUT_DEPTH":       # half the depth
    soft = once(soft, ".AW(32'b00000000000000000000000000000100)", ".AW(32'b00000000000000000000000000000011)")
elif mut == "MUT_RXWR":        # the premise of 'dead' is false (read returns written): every form must differ
    ref, dead, soft = [once(t, "    else irv_q <= 1'h0;", "    else irv_q <= i_rv;") for t in (ref, dead, soft)]
elif mut:
    sys.exit("unknown mutant")

TB = r"""`timescale 1ns/1ps
module tb_kvhw_cibypass;
  reg ck = 0; always #5 ck = ~ck;
  reg rst_n = 0, i_rv = 0, ox_wr = 0, ox_rd = 0;
  reg [288:0] ox_d = 0;
  wire f0, f1, f2, e0, e1, e2;
  wire [288:0] q0, q1, q2;
  wire [264:0] o0, o1, o2;
  mini      u0 (.ck(ck), .rst_n(rst_n), .i_rv(i_rv), .ox_wr(ox_wr), .ox_d(ox_d), .ox_rd(ox_rd), .ox_full(f0), .ox_empty(e0), .ox_q(q0), .obs(o0));
  mini_dead u1 (.ck(ck), .rst_n(rst_n), .i_rv(i_rv), .ox_wr(ox_wr), .ox_d(ox_d), .ox_rd(ox_rd), .ox_full(f1), .ox_empty(e1), .ox_q(q1), .obs(o1));
  mini_soft u2 (.ck(ck), .rst_n(rst_n), .i_rv(i_rv), .ox_wr(ox_wr), .ox_d(ox_d), .ox_rd(ox_rd), .ox_full(f2), .ox_empty(e2), .ox_q(q2), .obs(o2));
  integer cyc, errors = 0, pushes = 0, pops = 0, fulls = 0, resets = 0, pw = 50, pr = 50;
  task cmp(input string w); begin
    if (f1 !== f0 || e1 !== e0 || o1 !== o0 || (!e0 && q1 !== q0)) begin errors++; if (errors < 8) $display("DEAD differs %s @%0d", w, cyc); end
    if (f2 !== f0 || e2 !== e0 || o2 !== o0 || (!e0 && q2 !== q0)) begin errors++; if (errors < 8) $display("SOFT differs %s @%0d", w, cyc); end
  end endtask
  initial begin
    for (cyc = 0; cyc < 60000; cyc++) begin
      @(negedge ck);
      if (cyc % 300 == 0) begin pw = $urandom_range(5, 100); pr = $urandom_range(0, 100); end
      rst_n = !(cyc < 4 || (cyc % 7000) < 3);
      if (cyc % 7000 == 0) resets++;
      i_rv = $urandom_range(0, 1);
      ox_wr = $urandom_range(0, 99) < pw;
      ox_rd = $urandom_range(0, 99) < pr;
      ox_d = {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom};
      #1 cmp("before edge");
      if (rst_n && ox_wr && !f0) pushes++;
      if (rst_n && ox_rd && !e0) pops++;
      if (f0) fulls++;
      @(posedge ck); #1 cmp("after edge");
    end
    if (pushes < 1000 || pops < 1000 || fulls < 100) begin errors++; $display("NOCOVER"); end
    if (errors == 0) $display("PASS pushes %0d pops %0d full_cycles %0d resets %0d", pushes, pops, fulls, resets);
    else $display("FAIL errors %0d", errors);
    $finish;
  end
endmodule
"""
OUT.mkdir(parents=True, exist_ok=True)
wrapper = WRAP
(OUT / "tb.sv").write_text(TB + ref + dead + soft + wrapper)
