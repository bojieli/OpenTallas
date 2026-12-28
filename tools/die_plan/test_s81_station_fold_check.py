"""Controls for s81_station_fold_check.py: the sound netlist passes, two planted errors and an unread register go red."""
import subprocess, sys
from pathlib import Path

TOOL = Path(__file__).with_name("s81_station_fold_check.py")
RTL = """module top (input wire clk, input wire rst_n, input wire [2:0] d, output wire [2:0] q);
    wire r0, r1; wire a, b;
    ot_dp_rrelay u_rst_0 (.clk(clk), .d(rst_n), .q(r0));
    ot_dp_rrelay u_rst_1 (.clk(clk), .d(r0), .q(r1));
    ot_dp_st #(.W(2)) u_s0 (.clk(clk), .rst_n(r1), .d(d[1:0]), .ea(d[2]), .q(q[1:0]), .eq(a));
    ot_dp_st #(.W(2)) u_s1 (.clk(clk), .rst_n(r1), .d(q[1:0]), .ea(a), .q(), .eq(b));
endmodule
"""
ST = "\\$paramod\\ot_dp_st\\W=s32'" + format(2, "032b")
FF = "  DFFHQNx1_ASAP7_75t_R \\q[%d]$_DFF_P_  (\n    .CLK(clk)\n  );\n"
NET = ("module " + ST + " (clk, rst_n, d, ea, q, eq);\n" + FF % 0 + FF % 1
       + "  DFFASRHQNx1_ASAP7_75t_R \\eq$_DFF_PN0_  (\n    .CLK(clk)\n  );\nendmodule\n"
       + "module ot_dp_rrelay(clk, d, q);\n" + FF % 0 + "endmodule\n"
       + "module top(clk, rst_n, d, q);\n"
       + "  ot_dp_rrelay u_rst_0 (\n    .clk(clk)\n  );\n  ot_dp_rrelay u_rst_1 (\n    .clk(clk)\n  );\n"
       + "  " + ST + "  u_s0 (\n    .clk(clk)\n  );\n  " + ST + "  u_s1 (\n    .clk(clk)\n  );\nendmodule\n")


def run(tmp_path, rtl, net):
    (tmp_path / "b.sv").write_text(rtl)
    (tmp_path / "n.v").write_text(net)
    r = subprocess.run([sys.executable, "-I", str(TOOL), str(tmp_path / "b.sv"), str(tmp_path / "n.v")], capture_output=True, text=True)
    return r.returncode, r.stdout


def test_sound_netlist_passes(tmp_path):
    rc, out = run(tmp_path, RTL, NET)
    assert rc == 0 and "STFOLD PASS instances 4 flops 8" in out, out


def test_planted_folded_flop_fails(tmp_path):
    rc, out = run(tmp_path, RTL, NET.replace(FF % 1, "", 1))
    assert rc == 1 and "has 2 flops, expected 3" in out, out


def test_planted_missing_relay_fails(tmp_path):
    rc, out = run(tmp_path, RTL, NET.replace("  ot_dp_rrelay u_rst_1 (\n    .clk(clk)\n  );\n", ""))
    assert rc == 1 and "instances differ" in out, out


def test_unread_register_is_not_a_pass(tmp_path):
    rc, out = run(tmp_path, RTL.replace("endmodule", "    ot_dp_other u_x (.clk(clk));\nendmodule"), NET)
    assert rc == 2 and "NO-DATA" in out, out
