"""A flat escaped instance in a child SPEF needs its slash protected after prefixing."""
import shutil
import subprocess

import pytest

from test_die_sta import D, _HDR, _dnet, _seg

RAW = r"u_rrl_61/q\$_DFF_P_:CLK"
FIXED = r"u_rrl_61\/q\$_DFF_P_:CLK"


def _fixture(d, token=RAW, extra="", verified=True):
    top, part, sp = d/"top.v", d/"part.v", d/"part.spef"
    top.write_text("module X(clk); input clk; part ctl(.clk(clk)); endmodule\n")
    part.write_text(r"""module part(clk);
 input clk;
 FF \u_rrl_61/q$_DFF_P_  (.CLK(clk));
 """ + extra + "\nendmodule\n")
    sp.write_text(_HDR + "*PORTS\nclk I\n" + _dnet("clk", ["*P clk I", f"*I {token} I"],
                                                    *_seg("clk", "clk", token, 1500, 0.005)))
    path, *_ = D.write_stitch(D.read_verilog(top)["X"], {"part": D.port_dirs(part)}, {"ctl": sp}, d/"rc",
                              module_netlists={"part": part} if verified else {})
    return path


@pytest.mark.parametrize("token,extra,verified,want", [
    (RAW, "", True, FIXED),
    (FIXED, "", True, FIXED),
    (RAW, "", False, RAW),
    (RAW, "sub u_rrl_61 (.clk(clk));", True, RAW),  # ambiguous flat and hierarchical interpretations
    ("branch/q:CLK", "sub branch (.clk(clk));", True, "branch/q:CLK"),
    ("u_rrl_61/q\\$_DFF_P_:D", "", True, "u_rrl_61/q\\$_DFF_P_:D"),
])
def test_flat_pin_token(tmp_path, token, extra, verified, want):
    wire = _fixture(tmp_path, token, extra, verified).read_text()
    assert wire.count("ctl/" + want) == 3  # CONN, CAP, RES
    assert "*I ctl/" + want + " I" in wire


@pytest.mark.skipif(not shutil.which("sta"), reason="requires OpenSTA")
def test_flat_pin_opensta(tmp_path):
    sp = _fixture(tmp_path)
    (tmp_path/"ff.lib").write_text("""library(test) {
  delay_model : table_lookup;
  time_unit : "1ns";
  voltage_unit : "1V";
  current_unit : "1mA";
  capacitive_load_unit (1,pf);
  input_threshold_pct_rise : 50;
  input_threshold_pct_fall : 50;
  output_threshold_pct_rise : 50;
  output_threshold_pct_fall : 50;
  slew_lower_threshold_pct_rise : 20;
  slew_lower_threshold_pct_fall : 20;
  slew_upper_threshold_pct_rise : 80;
  slew_upper_threshold_pct_fall : 80;
  cell (FF) {
    pin(CLK) { direction : input; capacitance : 0.002; }
    pin(QN) { direction : output; }
  }
}
""")
    (tmp_path/"read.tcl").write_text(f"""read_liberty ff.lib
read_verilog part.v
read_verilog top.v
link_design X
read_spef {sp.relative_to(tmp_path)}
report_parasitic_annotation -report_unannotated
exit
""")
    res = subprocess.run(["sta", "-no_splash", "-exit", "read.tcl"], cwd=tmp_path, check=True,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    assert "partially unannotated drivers" in res.stdout, res.stdout
    assert "0 partially unannotated drivers" in res.stdout, res.stdout
    assert "not found" not in res.stdout, res.stdout
