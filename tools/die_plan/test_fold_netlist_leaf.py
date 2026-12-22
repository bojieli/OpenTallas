import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_module_receipt as C  # noqa: E402
import fold_netlist_leaf as F  # noqa: E402

need = pytest.mark.skipif(not Path(C.YOSYS).exists(), reason="yosys 0.68 not installed")

NET = r"""module top (clk, rst_n);
 INVx4_ASAP7_75t_R \u_rs/_4_  (.A(\u_rs/_0_ ),
    .Y(rs));
 INVx2_ASAP7_75t_R \u_rs/_5_  (.A(\u_rs/_1_ ),
    .Y(\u_rs/_3_ ));
 AND2x4_ASAP7_75t_R \u_rs/_6_  (.A(\u_rs/_3_ ),
    .B(rst_n),
    .Y(\u_rs/_2_ ));
 DFFHQNx1_ASAP7_75t_R \u_rs/s[0]$_DFF_P_  (.CLK(clk),
    .D(rst_n),
    .QN(\u_rs/_1_ ));
 DFFHQNx1_ASAP7_75t_R \u_rs/s[1]$_SDFF_PN0_  (.CLK(clk),
    .D(\u_rs/_2_ ),
    .QN(\u_rs/_0_ ));
 BUFx3_ASAP7_75t_R place1 (.A(rs),
    .Y(rs_b));
 DFFASRHQNx1_ASAP7_75t_R f1 (.CLK(clk), .D(d), .RESETN(rs_b), .SETN(one), .QN(q1));
 DFFASRHQNx1_ASAP7_75t_R f2 (.CLK(clk), .D(d), .RESETN(rs), .SETN(one), .QN(q2));
endmodule
"""


@need
def test_leaf_cells_are_extracted_by_script_and_proven_strict(tmp_path):
    (tmp_path / "n.v").write_text(NET)
    assert F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")]) == 0
    r = json.loads((tmp_path / "o/fold_netlist_leaf.json").read_text())
    assert len(r["cells"]) == 5 and [f["ok"] for f in r["formal"]] == [True, True] and [f["equal"] for f in r["formal"]] == [True, False]
    assert r["netlist_loads"]["sinks"] == {"DFFASRHQN.RESETN": 2} and r["netlist_loads"]["buffers_in_tree"] == 1


@need
def test_a_changed_leaf_netlist_is_refused(tmp_path):
    (tmp_path / "n.v").write_text(NET.replace(".B(rst_n),\n    .Y(\\u_rs/_2_ )", ".B(\\u_rs/_3_ ),\n    .Y(\\u_rs/_2_ )"))   # s1 no longer gated by rst_n
    rc = None
    try:
        rc = F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")])
    except SystemExit:
        rc = 1
    assert rc == 1


def test_unknown_leaf_cell_type_is_refused(tmp_path):
    (tmp_path / "n.v").write_text(NET.replace("AND2x4_ASAP7_75t_R", "OR2x4_ASAP7_75t_R"))
    with pytest.raises(SystemExit):
        F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")])
