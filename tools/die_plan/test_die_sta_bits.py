"""die_sta_bits.script keeps the run's constraints and seam list and drops the per-bus report body."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta_bits as B  # noqa: E402

TCL = """read_liberty /l/a.lib
read_verilog /r/ilm/x/6_final.v
link_design top
read_spef /r/stitch/stitch.spef
create_clock -name clk -period 833.0000 [get_ports clk]
proc ot_leaf {p dir} { return {} }
set_clock_uncertainty 25.0000 -hold [all_clocks]
set fh [open /r/sta_ilm_FF.txt w]
puts $fh "mode ilm corner FF"
proc ot_ck {pin} { return NA }
proc ot_ckpin {pin} { return "" }
proc ot_arr {pin} { return NA }
proc ot_ckmin {pin} { return NA }
proc ot_ftp {dly k args} { return {} }
source /r/sta_ilm_FF_seams.tcl
puts $fh "WNS"
"""


def test_script_keeps_constraints_and_seams(tmp_path):
    (tmp_path / "sta_ilm_FF.tcl").write_text(TCL)
    s = B.script(tmp_path, "FF")
    for keep in ("read_spef /r/stitch/stitch.spef", "set_clock_uncertainty 25.0000 -hold", "proc ot_ckmin",
                 "source /r/sta_ilm_FF_seams.tcl", f"set ot_bits_out {tmp_path.resolve()}/bits_FF.tsv"):
        assert keep in s
    assert "set fh [open" not in s and "puts $fh" not in s and "proc ot_ftp" not in s
    assert s.index("proc ot_ckpin") < s.index("source /r/sta_ilm_FF_seams.tcl") < s.index("foreach g $OT_SEAMS")


def test_script_fails_closed(tmp_path):
    (tmp_path / "sta_ilm_FF.tcl").write_text(TCL.replace("source /r/sta_ilm_FF_seams.tcl\n", ""))
    with pytest.raises(SystemExit):
        B.script(tmp_path, "FF")


def test_sum(tmp_path, capsys):
    f = tmp_path / "b.tsv"
    f.write_text("\t".join(B.COLS) + "\n" + "\t".join(["a->b/x", "b/x[0]", "a/y[0]", "-5", "100"] + ["NA"] * 7) + "\n"
                 + "\t".join(["a->b/x", "b/x[1]", "a/y[1]", "7", "-50"] + ["NA"] * 7) + "\n")
    assert B.main(["sum", str(f)]) == 0
    assert "bits 2\thold_neg 1\thold_worst -5.0\tsetup_worst -50.0\tsetup_below_-42 1" in capsys.readouterr().out
