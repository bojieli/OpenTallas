"""C-FWDCLK-PHASE-BALANCE (QC-R3-SCCLK 11-29): fwdclk_balance.tcl pads early forwarded-clock export branches at the port.
Pure decision helpers under tclsh; wiring into cts_post.tcl (opt-in, after the tap balance, before PG connect), the kit file list
and the config.mk env pass-through."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = HERE / "fwdclk_balance.tcl"


def tcl(body):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.tcl"
        p.write_text(f"set ::ot_fwb_lib_only 1\nsource {TCL}\n{body}\n")
        r = subprocess.run([tclsh, str(p)], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


def test_need_only_early_branches():
    # measured TT d-f max at the export pins (QC probes): 251.2 (st_b x_st_a_o near tap), 192.5 (coll_core out_data), 114.2, -496.6
    assert tcl("puts [ot_fwb_need 251.2 60]; puts [ot_fwb_need 60 60]; puts [ot_fwb_need 59.9 60]; puts [ot_fwb_need -496.6 60]; "
               "puts [ot_fwb_need {} 60]") == ["1", "0", "0", "0", "0"]


def test_keep_needs_gain_and_min_floor():
    out = tcl("puts [ot_fwb_keep {251.2 195.8} {230.0 175.0} -285 2]; "   # improves, min ok -> keep
              "puts [ot_fwb_keep {251.2 195.8} {250.0 195.0} -285 2]; "   # < gain -> drop
              "puts [ot_fwb_keep {-200.0 -280.0} {-230.0 -300.0} -285 2]; "  # would push min under the floor -> drop
              "puts [ot_fwb_keep {100 50} {{} 40} -285 2]")                  # lost a measurement -> drop
    assert out == ["1", "0", "0", "0"]


def test_bus_of_port_names():
    assert tcl("puts [ot_fwb_bus_of fclk_out_x_st_a_o]; puts [ot_fwb_bus_of {fclk_out_io_collective__out_data[0]}]; "
               "puts \"<[ot_fwb_bus_of clk_t3]>\"") == ["x_st_a_o", "io_collective__out_data", "<>"]


def test_knob_defaults_and_env():
    assert tcl("puts [ot_fwb_knob OT_FWB_HI 60]; set ::env(OT_FWB_HI) 40; puts [ot_fwb_knob OT_FWB_HI 60]; "
               "set ::env(OT_FWB_HI) {}; puts [ot_fwb_knob OT_FWB_HI 60]") == ["60", "40", "60"]


def test_only_delays_and_is_fail_soft():
    t = TCL.read_text()
    # the hook never removes or resizes existing cells, never writes SDC, and an error is a WARN line, not a CTS failure
    assert "set_clock_latency" not in t and "write_sdc" not in t and "set_output_delay" not in t
    assert re.search(r'catch \{ ot_fwb_run \} e\]\} \{ puts "OT_FWB WARN', t)
    assert "setDoNotTouch 1" in t and "setSigType CLOCK" in t


def test_wired_opt_in_into_cts_post_and_kit():
    post = (HERE / "cts_post.tcl").read_text()
    i = post.index("fwdclk_balance.tcl")
    assert post.index("tap_balance.tcl") < i < post.index("pg_connect.tcl")
    assert 'OT_FWDCLK_BALANCE) eq "1"' in post
    gp = (HERE / "gen_phys.py").read_text()
    assert '"tap_insertion.tcl", "fwdclk_balance.tcl"' in gp
    assert 'export OT_FWDCLK_BALANCE = 1' in gp
