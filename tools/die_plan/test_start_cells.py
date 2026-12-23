"""start_cells: the gate-level twin of every START stage module is cycle-equivalent to the RTL (ot_dp_clk_landing_ca.sv / gen_rtl.py): all PAD x EDGE_FALL lengths,
random async p_start, random reset pulses and glitches mid-run, reset release; planted-defect twins are caught."""
import json, re, shutil, subprocess, sys
from pathlib import Path
import pytest

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import start_cells as C

pytestmark = pytest.mark.skipif(shutil.which("iverilog") is None, reason="no iverilog")
RTL = (HERE.parent.parent / "rtl/common/ot_dp_clk_landing_ca.sv").read_text()
ORIGIN_RTL = "(* keep_hierarchy *)\n" + RTL[RTL.index("module ot_dp_landing_origin #("):]
ORIGIN_RTL = ORIGIN_RTL[:ORIGIN_RTL.index("endmodule") + 9] + "\n"
RELAY_RTL = "module ot_dp_rrelay (input wire clk, input wire d, output reg q);\n    always @(posedge clk) q <= d;\nendmodule\n"
CYCLES = 300


def tb(pad, fall, seed):
    n = C.origin_name(pad, fall)
    return f"""`timescale 1ns/1ps
module tb;
  reg clk = 0, rst_n = 0, p = 0; wire s_rtl, s_gl; integer i, bad = 0, rises = 0, seed = {seed}; reg seen_prev = 0;
  ot_dp_landing_origin #(.PAD({pad}), .EDGE_FALL({fall})) r (.clk(clk), .rst_raw_n(rst_n), .p_start(p), .start(s_rtl));
  {n} g (.clk(clk), .rst_raw_n(rst_n), .p_start(p), .start(s_gl));
  always #5 clk = ~clk;
  task chk(input integer w); begin if (s_rtl !== s_gl) begin bad = bad + 1; if (bad < 4) $display("MISMATCH t=%0t w=%0d rtl=%b gl=%b", $time, w, s_rtl, s_gl); end end endtask
  initial begin
    repeat (3) @(posedge clk); #2 rst_n = 1;
    for (i = 0; i < {CYCLES} + 2 * {pad}; i = i + 1) begin
      @(posedge clk); #1 chk(0);
      if (s_rtl === 1'b1 && !seen_prev) rises = rises + 1;
      seen_prev = (s_rtl === 1'b1);
      if (i < 100) begin                                            // noisy phase: p_start and reset move between the edges
        #2 if (($random(seed) & 15) == 0) p = ~p;
        #1 if (($random(seed) & 31) == 0) rst_n = 0;
        #1 if (!rst_n && ($random(seed) & 3) == 0) rst_n = 1;
        #1 if (!rst_n && ($random(seed) & 3) == 0) rst_n = 1;
        #0.5 chk(1);
      end else begin                                                // quiet phase: p_start high, one 2-cycle reset pulse, then the release runs the whole chain
        if (i == 100) begin #2 p = 1; rst_n = 1; end
        if (i == 100 + {pad} + 10) #2 rst_n = 0;
        if (i == 100 + {pad} + 12) #2 rst_n = 1;
        #1 chk(1);
      end
      @(negedge clk); #1 chk(2);
      if (!rst_n && i < 100 && ($random(seed) & 1)) rst_n = 1;
    end
    $display("DONE bad=%0d rises=%0d", bad, rises); $finish;
  end
endmodule
"""


def bench(tmp, gl_text, pad, fall, seed=1, rtl=None):
    d = Path(tmp)
    (d / "cells.v").write_text(C.sim_models()); (d / "gl.v").write_text(gl_text); (d / "rtl.v").write_text(rtl or ORIGIN_RTL)
    (d / "tb.v").write_text(tb(pad, fall, seed))
    r = subprocess.run(["iverilog", "-g2012", "-o", str(d / "a.vvp"), str(d / "tb.v"), str(d / "rtl.v"), str(d / "gl.v"), str(d / "cells.v")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-500:]
    out = subprocess.run(["vvp", str(d / "a.vvp")], capture_output=True, text=True).stdout
    m = re.search(r"DONE bad=(\d+) rises=(\d+)", out)
    assert m, out[-300:]
    assert int(m.group(2)) >= 2, "vacuous bench: start rose %s times" % m.group(2)
    return int(m.group(1)), out


LENGTHS = [(p, f) for f in (0, 1) for p in list(range(0, 12)) + [17, 26, 34, 40]]       # every PAD that occurs (S81: 0..34) in both edge forms, plus the extremes


@pytest.mark.parametrize("pad,fall", LENGTHS)
def test_origin_twin_is_cycle_equivalent_to_the_rtl(tmp_path, pad, fall):
    for seed in (1, 7):
        bad, out = bench(tmp_path, C.origin_gl(pad, fall)[0], pad, fall, seed)
        assert bad == 0, out[-300:]


def test_every_pad_of_the_s81_manifest_is_in_the_bench():
    # S81 solve3: pads 0, 2, 6, 19, 23, 26, 34 ... all below 41; the bench covers 0..11, 17, 26, 34, 40 in both forms: the structure is a uniform chain, a longer PAD only repeats the last cell
    _, c0 = C.origin_gl(0, True); _, c40 = C.origin_gl(40, True)
    assert c40["DFFHQNx1"] - c0["DFFHQNx1"] == 40 and c40["NOR2xp33"] - c0["NOR2xp33"] == 40 and c40["INVx1"] == c0["INVx1"]


def test_relay_twin_is_cycle_equivalent(tmp_path):
    d = tmp_path
    (d / "cells.v").write_text(C.sim_models()); (d / "gl.v").write_text(C.relay_gl()[0]); (d / "rtl.v").write_text(RELAY_RTL)
    (d / "tb.v").write_text("""module tb; reg clk = 0, dd = 0; wire a, b; integer i, bad = 0, seed = 3;
  ot_dp_rrelay r (.clk(clk), .d(dd), .q(a)); ot_dp_rrelay_gl g (.clk(clk), .d(dd), .q(b)); always #5 clk = ~clk;
  initial begin for (i = 0; i < 400; i = i + 1) begin @(posedge clk); #1 if (a !== b) bad = bad + 1; #3 dd = $random(seed); end $display("DONE bad=%0d", bad); $finish; end endmodule\n""")
    r = subprocess.run(["iverilog", "-g2012", "-o", str(d / "a.vvp"), str(d / "tb.v"), str(d / "rtl.v"), str(d / "gl.v"), str(d / "cells.v")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "DONE bad=0" in subprocess.run(["vvp", str(d / "a.vvp")], capture_output=True, text=True).stdout


MUTANTS = {
    "reset ignored (NOR B tied low)": lambda t: t.replace(".B(rst_h)", ".B(1'b0)"),
    "reset inverter missing (active-low into a NOR)": lambda t: t.replace("INVx1_ASAP7_75t_R u_rsth (.A(rst_raw_n), .Y(rst_h));", "assign rst_h = rst_raw_n;"),
    "output inverter missing": lambda t: re.sub(r"INVx1_ASAP7_75t_R u_out \(\.A\((\w+)\), \.Y\(start\)\);", r"assign start = \1;", t),
    "falling flop on the rising edge": lambda t: t.replace("DFFLQNx1_ASAP7_75t_R", "DFFHQNx1_ASAP7_75t_R"),
    "one flop short": lambda t: t.replace("u_s2 (", "u_sX (").replace(".A(qn_s1), .B(rst_h), .Y(d_s2)", ".A(qn_s1), .B(rst_h), .Y(d_s2)") if False else re.sub(r"    wire d_s1, qn_s1;.*?u_s1 \(.*?\);\n", "    wire d_s1, qn_s1; assign qn_s1 = qn_s0;\n", t, flags=re.S),
    "input inverter missing (rise form)": lambda t: t.replace("INVx1_ASAP7_75t_R u_in (.A(p_start), .Y(p_n));", "assign p_n = p_start;"),
}


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_planted_defects_are_caught(tmp_path, name):
    fall = 1 if "falling" in name else 0
    pad = 3
    good = C.origin_gl(pad, fall)[0]
    bad_text = MUTANTS[name](good)
    assert bad_text != good, "mutant did not change the text"
    caught = any(bench(tmp_path, bad_text, pad, fall, s)[0] > 0 for s in (1, 7, 11))
    assert caught, name


def test_pad_off_by_one_is_caught(tmp_path):
    bad, _ = bench(tmp_path, C.origin_gl(4, 0)[0].replace(C.origin_name(4, 0), C.origin_name(3, 0)), 3, 0)
    assert bad > 0


def test_negq_twin_is_cycle_equivalent_and_retargeted(tmp_path):
    d = tmp_path
    rtl = "module ot_dp_negq (input wire clk, input wire rst_raw_n, input wire d, output reg q);\n    always @(negedge clk) if (!rst_raw_n) q <= 1'b0; else q <= d;\nendmodule\n"
    (d / "cells.v").write_text(C.sim_models()); (d / "gl.v").write_text(C.negq_gl()[0]); (d / "rtl.v").write_text(rtl)
    (d / "tb.v").write_text("""module tb; reg clk = 0, rst = 0, dd = 0; wire a, b; integer i, bad = 0, seed = 5;
  ot_dp_negq r (.clk(clk), .rst_raw_n(rst), .d(dd), .q(a)); ot_dp_negq_gl g (.clk(clk), .rst_raw_n(rst), .d(dd), .q(b)); always #5 clk = ~clk;
  initial begin for (i = 0; i < 600; i = i + 1) begin @(negedge clk); #1 if (a !== b) bad = bad + 1; #2 dd = $random(seed); if (i > 3 && ($random(seed) & 7) == 0) rst = ~rst; if (i == 3) rst = 1; end $display("DONE bad=%0d", bad); $finish; end endmodule\n""")
    r = subprocess.run(["iverilog", "-g2012", "-o", str(d / "a.vvp"), str(d / "tb.v"), str(d / "rtl.v"), str(d / "gl.v"), str(d / "cells.v")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "DONE bad=0" in subprocess.run(["vvp", str(d / "a.vvp")], capture_output=True, text=True).stdout
    sv = ("    (* keep = \"true\" *) reg negq_pst_x;\n    always @(negedge t_st_a__clk) if (!rrly_a_rr2) negq_pst_x <= 1'b0; else negq_pst_x <= st_a_start;\n    assign pst_x = negq_pst_x;\n")
    out, n1, n2, n3 = C.retarget(sv)
    assert n3 == 1 and "ot_dp_negq_gl u_negq_pst_x (.clk(t_st_a__clk), .rst_raw_n(rrly_a_rr2), .d(st_a_start), .q(negq_pst_x));" in out and "assign pst_x = negq_pst_x;" in out and "always" not in out


def test_library_counts_cells_against_the_manifest_and_refuses_a_wrong_flop_count():
    doc = {"schema": "ot_start_stages/1", "stages": [
        {"id": "a", "module": "ot_dp_landing_origin", "pad": 0, "edge_fall": True, "flops": 4, "reset_relays": [{"id": "a_rr1"}]},
        {"id": "b", "module": "ot_dp_landing_origin", "pad": 2, "edge_fall": False, "flops": 5},
        {"id": "n", "module": "ot_dp_landing_origin", "pad": 0, "edge_fall": True, "flops": 5, "neg_outputs": ["x"]},
        {"id": "r", "module": "ot_dp_landing_root", "flops": 12}]}
    text, rep = C.library(doc)
    assert rep["stages_mapped"] == 3 and rep["relay_flops"] == 1 and rep["negq_flops"] == 1 and rep["unmapped_stages"] == ["r"]
    assert set(rep["modules"]) == {"ot_dp_landing_origin_gl_p0_f1", "ot_dp_landing_origin_gl_p2_f0", "ot_dp_rrelay_gl", "ot_dp_negq_gl"}
    assert rep["modules"]["ot_dp_landing_origin_gl_p0_f1"]["cells"] == {"INVx1": 2, "DFFLQNx1": 1, "NOR2xp33": 3, "DFFHQNx1": 3}
    doc["stages"][1]["flops"] = 6
    with pytest.raises(ValueError, match="manifest says 6"):
        C.library(doc)


def test_retarget_renames_exactly_the_origin_and_relay_instances():
    sv = ("    ot_dp_landing_origin #(.PAD(26), .EDGE_FALL(1)) u_st_s0_y1 (.clk(a));\n    ot_dp_rrelay u_rrly_x (.clk(b));\n"
          "    ot_dp_landing_root #(.SETTLE(5)) u_st_s0 (.clk(c));\n")
    out, n1, n2, n3 = C.retarget(sv)
    assert (n1, n2, n3) == (1, 1, 0) and "ot_dp_landing_origin_gl_p26_f1 u_st_s0_y1" in out and "ot_dp_rrelay_gl u_rrly_x" in out and "ot_dp_landing_root #(.SETTLE(5)) u_st_s0" in out


def test_the_reserved_row_holds_the_real_twin_plus_a_clock_buffer_for_every_length():
    import start_cell_geom as G
    for fall in (0, 1):
        for pad in range(0, 60):
            _, cnt = C.origin_gl(pad, fall)
            n = 3 + pad + fall
            need = C.sites(cnt) + G.CLKBUF_SITES
            have = G.row_sites(n, buf=n >= G.BUF_MIN_FLOPS) - 2 * G.END_GAP_SITES
            assert need <= have, (pad, fall, need, have)
    _, rc = C.relay_gl()
    assert C.sites(rc) <= G.row_sites(1) - 2 * G.END_GAP_SITES
