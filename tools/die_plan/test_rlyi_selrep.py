"""qkd_rlyi_258s with -DOT_QKD_RLYI_SELREP32 (KV-PV 12-25): nine kept copies of the select register, edge for edge the old module."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

SV = Path(__file__).resolve().parents[2] / "rtl/qwen_sys/split_20261014/qkd_pv_rtrunk.sv"
DEF = "-DOT_QKD_RLYI_SELREP32"
TB = """module tb; reg ck = 0; always #1 ck = ~ck; reg s; reg [257:0] a, y; wire [257:0] g, b; integer n, bad = 0, k;
  gold u_g (.ck(ck), .s(s), .a(a), .y(y), .b(g)); qkd_rlyi_258s u_n (.ck(ck), .s(s), .a(a), .y(y), .b(b));
  initial begin for (n = 0; n < 600; n = n + 1) begin @(negedge ck);
      if (n > 3 && g !== b) bad = bad + 1; s = $random; for (k = 0; k < 258; k = k + 1) begin a[k] = $random; y[k] = $random; end end
    $display("BAD %0d", bad); $finish; end
endmodule
"""


def module(txt, name):
    return re.search(rf"module {name} \(.*?\nendmodule", txt, re.S)[0]


def bad(tmp_path, txt, *defs):
    """mismatches of the new module (compiled with defs) against the old one (compiled without any define)"""
    pp = subprocess.run(["iverilog", "-g2012", "-E", "-o", "/dev/stdout", str(SV)], check=True, capture_output=True, text=True).stdout
    (tmp_path / "g.sv").write_text(module(pp, "qkd_rlyi_258s").replace("qkd_rlyi_258s", "gold"))
    (tmp_path / "n.sv").write_text(txt)
    (tmp_path / "tb.sv").write_text(TB)
    subprocess.run(["iverilog", "-g2012", *defs, "-s", "tb", "-o", "t.vvp", "tb.sv", "g.sv", "n.sv"], check=True, cwd=tmp_path)
    return int(re.search(r"BAD (\d+)", subprocess.run(["vvp", "t.vvp"], check=True, capture_output=True, text=True, cwd=tmp_path).stdout)[1])


iv = pytest.mark.skipif(shutil.which("iverilog") is None, reason="iverilog not installed")


@iv
@pytest.mark.parametrize("defs", [(), (DEF,)])
def test_lockstep(tmp_path, defs):
    assert bad(tmp_path, SV.read_text(), *defs) == 0


@iv
def test_errors_are_seen(tmp_path):
    t = SV.read_text()
    assert bad(tmp_path, t, DEF, "-DOT_QKD_RLYI_MUT") > 100
    for a, b in ((".d(s), .q(s_rc[g])", ".d(s ^ (g == 5)), .q(s_rc[g])"), ("s_rc[8] ? y[257:256]", "s ? y[257:256]")):
        assert t.count(a) == 1 and bad(tmp_path, t.replace(a, b), DEF) > 50


@pytest.mark.skipif(shutil.which("yosys") is None, reason="yosys not installed")
def test_synthesis_keeps_nine_copies(tmp_path):
    def left(txt):
        (tmp_path / "d.sv").write_text(txt)
        ys = f"read_verilog -sv {DEF} d.sv; hierarchy -top qkd_rlyi_258s; proc; opt; synth -flatten -top qkd_rlyi_258s; opt_merge; opt_clean; stat"
        o = subprocess.run(["yosys", "-p", ys], check=True, capture_output=True, text=True, cwd=tmp_path).stdout
        return [int(x) for x in re.findall(r"^\s+(?:qkd_rlyi_selcp\s+(\d+)|(\d+)\s+qkd_rlyi_selcp)\s*$", o[o.rindex("Printing statistics"):], re.M)[0] if x]
    assert left(SV.read_text()) == [9]
