"""Three S81 files outside the slice carry the option of the as-built tree.  Same method and fixtures as
test_s81_asbuilt_options.py: with its switch a file gives the as-built netlist, without it the netlist of main before.
dsdv_idx_l20s and ot_pl_land are off by default; ot_s81_kp4_dout is ON by default, as in the as-built copy, and
OT_S81_KP4_CMEM_NOCQ gives the netlist of main before.

  dsdv_idx_l20s.sv   OT_BKSEL_RB1         reset copies for the b1 bits of dsdv_bk_selids (bk_sel t2)
  ot_pl_land.sv      OT_S81_LPL_MIDVLD    tag words exported from the middle chunk (needs OT_S81_LPL_CHUNK)
  ot_s81_kp4_dout.sv OT_S81_KP4_CMEM_NOCQ removes the read-data register at the mask SRAM (default on)
"""
import shutil
import subprocess

import pytest

from test_s81_asbuilt_options import P, ROOT, YOSYS, equal, needs_yosys, netlist

L20S, LAND, DOUT = P + "dsdv_idx_l20s.sv", "rtl/common/landed_parent/ot_pl_land.sv", "rtl/dsrom_sys/s81_link/ot_s81_kp4_dout.sv"
CH = ["SYNTHESIS", "OT_S81_LPL_CHUNK"]
W514 = [("W", 514), ("D", 4)]
# name: file, top, defines both sides get, parameters, defines only the as-built copy needs, defines only this tree needs
CASES = {
    "selids": (L20S, "dsdv_bk_selids", ["SYNTHESIS"], [], ["OT_BKSEL_RB1"], ["OT_BKSEL_RB1"]),
    "land_w": (LAND, "ot_pl_land_w", CH, W514, ["OT_S81_LPL_MIDVLD"], ["OT_S81_LPL_MIDVLD"]),
    "dout": (DOUT, "ot_s81_kp4_dout", ["SYNTHESIS"], [], [], []),
}
# defines that give the form without the option, for a case that is on by default
OFF = {"dout": ["OT_S81_KP4_CMEM_NOCQ"]}


@needs_yosys
@pytest.mark.parametrize("n", CASES)
def test_switch_gives_the_asbuilt_netlist(tmp_path, n):
    f, top, d, par, old, new = CASES[n]
    a = netlist(tmp_path, "a", "asbuilt", [f], top, d + old, par)
    assert equal(a, netlist(tmp_path, "b", "new", [f], top, d + new, par))
    assert not equal(a, netlist(tmp_path, "r", "new", [f], top, d + OFF.get(n, []), par))       # red control: the switch matters


@needs_yosys
@pytest.mark.parametrize("n", [*CASES, "land_r", "land_w_plain"])
def test_default_gives_the_netlist_of_main_before(tmp_path, n):
    if n == "land_r":
        f, top, d, par = LAND, "ot_pl_land_r", CH, W514
    elif n == "land_w_plain":
        f, top, d, par = LAND, "ot_pl_land_w", ["SYNTHESIS"], W514
    else:
        f, top, d, par = CASES[n][:4]
    assert equal(netlist(tmp_path, "a", "before", [f], top, d, par), netlist(tmp_path, "b", "new", [f], top, d + OFF.get(n, []), par))


# ------------------------------------------------- behaviour of the added read register: q is unchanged, cycle for cycle
TB = """`timescale 1ns/1ps
module tb; reg clk = 0, rst_n = 0; always #5 clk = ~clk;
  reg [543:0] d_q, cw; reg [7:0] apply; reg o_unc, fs; reg [4:0] o_ne; integer i, n = 0, bad = 0, seen = 0;
  wire [2:0] v, f, u; wire [511:0] q0, q1, q2; wire [4:0] e0, e1, e2; wire [7:0] s0, s1, s2;
  ot_s81_kp4_dout c (clk, rst_n, d_q, cw, apply, o_unc, o_ne, fs, v[2], q2, f[2], u[2], e2, s2);   // default build
  ot_s81_kp4_dout #(.CQ(0)) a (clk, rst_n, d_q, cw, apply, o_unc, o_ne, fs, v[0], q0, f[0], u[0], e0, s0);
  ot_s81_kp4_dout #(.CQ(1)) b (clk, rst_n, d_q, cw, apply, o_unc, o_ne, fs, v[1], q1, f[1], u[1], e1, s1);
  always @(posedge clk) begin
    n <= n + 1; if (n == 20) rst_n <= 1;
    for (i = 0; i < 17; i = i + 1) begin d_q[32*i +: 32] <= $urandom; cw[32*i +: 32] <= $urandom; end
    apply <= (n % 5 == 0) ? 8'hff : $urandom; o_unc <= ($urandom % 9) == 0; o_ne <= $urandom; fs <= (n % 17) == 3;
    if (n > 80) begin
      if (v[0] === 1'b1) seen = seen + 1;
      if (v[0] !== v[1] || (v[0] === 1'b1 && {q0, f[0], u[0], e0, s0} !== {q1, f[1], u[1], e1, s1})) bad = bad + 1;
      if (v[0] !== v[2] || (v[0] === 1'b1 && {q0, f[0], u[0], e0, s0} !== {q2, f[2], u[2], e2, s2})) bad = bad + 1;
    end
    if (n == 3000) begin $display("seen %0d bad %0d default_cq %0d", seen, bad, c.CQ); $finish; end
  end
endmodule
module ot_sram_1r1w_32x546_m1 (input clk, input r_ce_in, input [4:0] r_addr_in, output reg [545:0] rd_out,
  input w_ce_in, input [4:0] w_addr_in, input [545:0] wd_in, input [545:0] w_mask_in, input [1:0] rr_en, input [9:0] rr_addr,
  input [1:0] cr_en, input [19:0] cr_sel);
  reg [545:0] m [0:31];
  always @(posedge clk) begin if (r_ce_in) rd_out <= m[r_addr_in]; if (w_ce_in) m[w_addr_in] <= wd_in; end
endmodule
"""


@pytest.mark.skipif(not shutil.which("iverilog"), reason="no iverilog")
def test_cmem_register_adds_no_cycle(tmp_path):
    """3000 cycles of random data: CQ = 1 gives the outputs of CQ = 0 on the same cycles; the mutant that reads the mask one word late does not."""
    (tmp_path / "tb.v").write_text(TB)
    res = {}
    for tag, d in (("ok", []), ("nocq", ["-DOT_S81_KP4_CMEM_NOCQ"]), ("mut", ["-DCQMUT_NOEARLY"])):
        out = tmp_path / tag
        subprocess.run(["iverilog", "-g2012", "-I", str(ROOT / "rtl/dsrom_sys/s81_link"), *d, "-s", "tb", "-o", str(out), str(tmp_path / "tb.v"), str(ROOT / DOUT),
                        str(ROOT / "rtl/dsrom_sys/s81_link/ot_s81_kp4_common.sv")], check=True)
        t = subprocess.run(["vvp", str(out)], capture_output=True, text=True, check=True).stdout.split()
        res[tag] = tuple(int(t[t.index(k) + 1]) for k in ("seen", "bad", "default_cq"))
    for tag, cq in (("ok", 1), ("nocq", 0)):
        assert res[tag][0] > 1000 and res[tag][1] == 0 and res[tag][2] == cq, (tag, res[tag])
    assert res["mut"][1] > 0
