"""LEC-GATE-MULTIDRV 12-25 (KV-PV-S2, counted kv3_pv_v8e, 255 output bits): a netlist bit with two drivers stops the comparison"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lec  # noqa: E402

CELLS = """module DFF(input CLK, D, output reg Q); always @(posedge CLK) Q <= D; endmodule
module BUF(input A, output Y); assign Y = A; endmodule
"""
TRAP = CELLS + """module m(input clk, input d, output [0:0] q);
 wire acl_1_0_y;
 BUF u_old (.A(d), .Y({old}));
 DFF acl_1_0 (.CLK(clk), .D({old}), .Q(acl_1_0_y));
 assign q[0] = acl_1_0_y;
endmodule
"""
DEEP = CELLS + """module leaf(input clk, d, output o); DFF r (.CLK(clk), .D(d), .Q(o)); endmodule
module m(input clk, input d, output [0:0] q);
 leaf a (.clk(clk), .d(d), .o(q[0]));
 leaf b (.clk(clk), .d(q[0]), .o(q[0]));
endmodule
"""


def _have_image():
    return bool(shutil.which("docker")) and subprocess.run(["docker", "image", "inspect", lec.IMAGE], capture_output=True).returncode == 0


def gate(tmp_path, netlist):
    (tmp_path / "gate.v").write_text(netlist)
    (tmp_path / "stubs.v").write_text("\n")
    (tmp_path / "wrap.v").write_text(f"module {lec.WRAP}(input clk, d, output [0:0] q); m u_dut(.clk(clk), .d(d), .q(q)); endmodule\n")
    (tmp_path / "lecff.v").write_text(lec.LECFF_V)
    py = ("import json, sys; from pathlib import Path; sys.path.insert(0, '/t'); import lec; rec = {}; o = Path('/o'); lec.STD_LIBS = []\n"
          "s = lec.gate_script({}, '/o/gate.v', '/o/stubs.v', '/o/wrap.v', '/o/lecff.v', '/o/gate')\n"
          "try:\n    lec.run_side({}, s, o, 'gate', [], rec); v = 'OK'\n"
          "except lec.Unproven as e:\n    v = str(e)\n"
          "(o / 'r.json').write_text(json.dumps({'v': v, 'rec': rec}))\n")
    r = subprocess.run(["docker", "run", "--rm", "-m", "4g", "-v", f"{HERE}:/t:ro", "-v", f"{tmp_path}:/o", lec.IMAGE, "python3", "-B", "-c", py],
                       capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-800:]
    return json.loads((tmp_path / "r.json").read_text())


@pytest.mark.skipif(not _have_image(), reason="needs docker + the ORFS image")
@pytest.mark.parametrize("netlist,cells", ((TRAP.replace("{old}", "q[0]"), "acl_1_0, u_old"), (DEEP, "b, a")), ids=("inserted register", "two instances"))
def test_a_bit_with_two_drivers_is_unproven_and_named(tmp_path, netlist, cells):
    r = gate(tmp_path, netlist)
    first = r["rec"]["multi_driven_bits"]["gate"]["first"][0]
    assert "several drivers" in r["v"] and sorted(first[first.index("(cells ") + 7:-1].split(", ")) == sorted(cells.split(", ")), r


@pytest.mark.skipif(not _have_image(), reason="needs docker + the ORFS image")
def test_the_same_netlist_with_the_old_net_renamed_passes_with_its_register(tmp_path):
    r = gate(tmp_path, TRAP.replace("{old}", "old_q"))
    assert r == {"v": "OK", "rec": {}} and lec.read_aig(str(tmp_path / "gate.aig"))["L"] == 1


LOG = "Warning: multiple conflicting drivers for lec_top.\\q [0]:\n    port Y[0] of cell $a ($_BUF_)\n    port Q[0] of cell $b ($_DFF_P_)\n"


@pytest.mark.parametrize("log,why", ((LOG, "1 reports"), ("Warning: multiple conflicting drivers for something in another form\n", "0 reports"), (None, "can't be read"), ("", None)))
def test_the_log_decides(tmp_path, monkeypatch, log, why):
    if log is not None:
        (tmp_path / "gate.ys.log").write_text(log)
    monkeypatch.setattr(lec, "run_yosys", lambda *a: "ran")
    s = lec.gate_script({}, "g.v", "s.v", "w.v", "ff.v", tmp_path / "gate")
    if why is None:
        assert lec.run_side({}, s, tmp_path, "gate", [], {}) == "ran"
    else:
        with pytest.raises(lec.Unproven, match=why):
            lec.run_side({}, s, tmp_path, "gate", [], {})


def test_the_check_runs_before_anything_can_drop_a_driver():
    s = lec.gate_script({}, "g.v", "s.v", "w.v", "ff.v", "/o/gate").splitlines()
    f = s.index("flatten -noscopeinfo")
    assert lec.GATE_DRIVER_CHECK in s[:f] and s[f + 1] == lec.GATE_DRIVER_CHECK and "opt_clean" not in s[:f]
