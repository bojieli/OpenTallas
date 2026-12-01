#!/usr/bin/env python3
"""S81-LEAFBCAST 11-30: the same-edge reset relay (type key reset_relay_full, gen_phys.reset_relay_full) is cycle-exact
with the half-cycle ot_dp_rrelay_nl it replaces.  The kit edit is applied to the emitted cell text; a relay tree (a 6-stage
chain with a branch, root and leaf ot_dp_rrelay) is simulated in both forms side by side on random release/assert
patterns and compared at every rising edge (the only edge any consumer samples).  A mutant with one extra stage must FAIL.

  python3 -m pytest tools/die_plan/test_reset_relay_full_equiv.py   (needs iverilog)
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402
import gen_phys  # noqa: E402

TREE = """
module tree_{s} (input wire clk, input wire d, output wire a, output wire b);
  wire s0, s1, s2, s3, s4, s5, b0;
  {root} u_root (.clk(clk), .d(d), .q(s0));
  {nl} u1 (.clk(clk), .d(s0), .q(s1));
  {nl} u2 (.clk(clk), .d(s1), .q(s2));
  {nl} u3 (.clk(clk), .d(s2), .q(s3));
  {nl} u4 (.clk(clk), .d(s3), .q(s4));
  {nl} u5 (.clk(clk), .d(s4), .q(s5));
  {root} u_a (.clk(clk), .d(s5), .q(a));
  {nl} v1 (.clk(clk), .d(s2), .q(b0));
  {root} u_b (.clk(clk), .d({bsrc}), .q(b));
  {extra}
endmodule
"""

TB = """
`timescale 1ns/1ns
module tb;
  reg clk = 0, d = 0;
  wire a0, b0, a1, b1;
  integer i, err = 0, cmp = 0, ones = 0;
  tree_h h (.clk(clk), .d(d), .a(a0), .b(b0));
  tree_f f (.clk(clk), .d(d), .a(a1), .b(b1));
  always #5 clk = ~clk;
  initial begin
    for (i = 0; i < 4000; i = i + 1) begin
      @(negedge clk) #2 if ($urandom % 5 == 0) d = ~d;
      @(posedge clk);                       // sample before the NBA updates
      if (i > 20) begin
        cmp = cmp + 1; if (a0 === 1'b1) ones = ones + 1;
        if (a0 !== a1 || b0 !== b1) err = err + 1;
      end
    end
    $display("CMP %0d ERR %0d ONES %0d", cmp, err, ones);
    $finish;
  end
endmodule
"""


def cells(tmp_path, full):
    text = bind.wavefront_cells_text(lockup="negedge")
    if full:
        d = tmp_path / "rtl"
        d.mkdir(exist_ok=True)
        (d / "bind_cells.sv").write_text(text)
        gen_phys.reset_relay_full(d)
        text = (d / "bind_cells.sv").read_text()
    return text


def module(text, name):
    m = re.search(rf"module {name} \(.*?endmodule\n", text, re.S)
    assert m, name
    return m.group(0)


def run(tmp_path, mutant=False):
    half, full = cells(tmp_path, False), cells(tmp_path, True)
    assert "negedge" in module(half, "ot_dp_rrelay_nl") and "negedge" not in module(full, "ot_dp_rrelay_nl")
    src = [module(half, "ot_dp_rrelay"), module(half, "ot_dp_rrelay_nl"),
           module(full, "ot_dp_rrelay_nl").replace("ot_dp_rrelay_nl", "ot_dp_rrelay_nl_full"),
           TREE.format(s="h", root="ot_dp_rrelay", nl="ot_dp_rrelay_nl", bsrc="b0", extra=""),
           TREE.format(s="f", root="ot_dp_rrelay", nl="ot_dp_rrelay_nl_full", bsrc="bx" if mutant else "b0",
                       extra="wire bx; ot_dp_rrelay um (.clk(clk), .d(b0), .q(bx));" if mutant else ""), TB]
    (tmp_path / "tb.sv").write_text("\n".join(src))
    subprocess.run(["iverilog", "-g2012", "-o", "sim", "tb.sv"], cwd=tmp_path, check=True)
    out = subprocess.run(["vvp", "sim"], cwd=tmp_path, check=True, capture_output=True, text=True).stdout
    m = re.search(r"CMP (\d+) ERR (\d+) ONES (\d+)", out)
    return tuple(int(x) for x in m.groups())


@pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog not installed")
def test_full_relay_cycle_exact(tmp_path):
    cmp, err, ones = run(tmp_path)
    assert cmp > 3000 and 0 < ones < cmp and err == 0


@pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog not installed")
def test_extra_stage_mutant_is_seen(tmp_path):
    assert run(tmp_path, mutant=True)[1] > 0
