"""su8_cone: forward cone of the red status inputs (QC-PIPE-RTL 12-24).  The real netlist (db3f2140 6_final.v, sha 536275ee...) is read from
OT_SU8_NETLIST when set (hub: ~/coord/lanes/evidence/QC-PIPE-RTL/su8/6_final.v); the synthetic one pins the behaviour."""
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import su8_cone as C  # noqa: E402

MINI = """
module m (rd_v, red_busy, red_fault);
  OR4x1_ASAP7_75t_R g1 (.A(a), .B(b), .C(c_rd_v), .D(c_red_busy), .Y(n1));
  INVx1_ASAP7_75t_R g2 (.A(n1), .Y(n2));
  DFFASRHQNx1_ASAP7_75t_R \\c_su_idle$_DFF_PN1_ (.D(n2), .CLK(ck), .QN(q1));
  OR4x1_ASAP7_75t_R g3 (.A(l0), .B(l1), .C(c_red_fault), .D(fq), .Y(n3));
  OR5x1_ASAP7_75t_R g4 (.A(x), .B(y), .C(z), .D(n3), .E(w), .Y(n4));
  DFFASRHQNx1_ASAP7_75t_R \\fault_q$_DFF_PN0_ (.D(n4), .CLK(ck), .QN(fq));
endmodule
"""


def test_cone_of_the_three_nets(tmp_path, capsys):
    f = tmp_path / "m.v"
    f.write_text(MINI)
    assert C.main(str(f)) == 0
    out = capsys.readouterr().out
    assert "c_su_idle" in out and "fault_q" in out


def test_a_second_consumer_breaks_the_fact(tmp_path):
    f = tmp_path / "m.v"
    f.write_text(MINI.replace("endmodule", "  AND2x2_ASAP7_75t_R g9 (.A(c_rd_v), .B(k), .Y(n9));\nendmodule"))
    assert C.main(str(f)) == 1


@pytest.mark.skipif(not os.environ.get("OT_SU8_NETLIST"), reason="OT_SU8_NETLIST not set")
def test_real_su8_netlist():
    assert C.main(os.environ["OT_SU8_NETLIST"]) == 0
