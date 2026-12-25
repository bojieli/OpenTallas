"""corridor_retime.py: the SPEF Miller scaling touches only core-net <-> parent-wire couplings; the report compares per endpoint."""
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corridor_retime as CR  # noqa: E402

SPEF = """*SPEF "IEEE 1481-1998"
*NAME_MAP
*1 core_a
*2 core_b
*3 CG_AGG_1
*4 CG_AGG_1_A
*5 u_inst

*PORTS
*4 I

*D_NET *1 3.5
*CONN
*I *5:A I
*CAP
1 *1:1 0.5
2 *1:1 *2:1 1.0
3 *1:2 *3:1 2.0
4 *5:A *4 0.25
5 *1:2 CG_AGG_1_B 1.0
*RES
1 *1:1 *1:2 4.0
*END

*D_NET *3 2.0
*CAP
1 *3:1 *1:2 2.0
2 *3:1 *4 0.125
*END
"""


def test_miller_scales_only_parent_couplings():
    out = io.StringIO()
    n, tot = CR.miller_stream(io.StringIO(SPEF), out, 2.0)
    t = out.getvalue()
    assert (n, tot) == (4, 5.25)
    assert "5 *1:2 CG_AGG_1_B 2\n" in t      # literal (unmapped) port name of a parent wire
    assert "3 *1:2 *3:1 4\n" in t and "1 *3:1 *1:2 4\n" in t and "4 *5:A *4 0.5\n" in t
    assert "2 *1:1 *2:1 1.0\n" in t          # core-internal coupling untouched
    assert "1 *1:1 0.5\n" in t and "1 *1:1 *1:2 4.0\n" in t   # ground cap and the 4-field resistor untouched
    assert "2 *3:1 *4 0.125\n" in t          # both sides parent: untouched


def test_miller_zero_removes_parent_coupling():
    out = io.StringIO()
    CR.miller_stream(io.StringIO(SPEF), out, 0.0)
    assert "3 *1:2 *3:1 0\n" in out.getvalue()


def test_report_per_endpoint_loss(tmp_path):
    (tmp_path / "base.tt.tsv").write_text("10.0\ta/D\n-40.0\tb/D\n")
    (tmp_path / "cross.tt.tsv").write_text("9.0\ta/D\n-47.5\tb/D\n")
    assert CR.main(["report", "--dir", str(tmp_path), "--out", str(tmp_path / "r.json")]) == 0
    v = json.loads((tmp_path / "r.json").read_text())["corners"]["tt"]["variants"]
    assert v["base"]["below_gate"] == 0 and v["cross"]["below_gate"] == 1
    assert v["cross"]["worst_loss_vs_base_ps"] == 7.5 and v["cross"]["worst_loss_endpoint"] == "b/D"
    assert v["cross"]["endpoints_losing_over_5ps"] == 1 and v["cross"]["endpoints_losing_over_1ps"] == 1


def test_tcl_written(tmp_path):
    assert CR.main(["tcl", "--out", str(tmp_path)]) == 0
    assert "coupling_threshold 0" in (tmp_path / "rcx.tcl").read_text() and "CG_RETIME_STA" in (tmp_path / "sta.tcl").read_text()
