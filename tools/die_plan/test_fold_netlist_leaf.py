import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_module_receipt as C  # noqa: E402
import fold_netlist_leaf as F  # noqa: E402

RTL = ["--rtl-files", "rtl/rom/ot_coll_fold_slice.sv", "rtl/rom/ot_coll_rst_leaf.sv", "rtl/hdc/ot_hdc_fp32_add_lat.sv", "rtl/hdc/ot_hdc_prefix.sv", "rtl/hdc/ot_hdc_fastfp.sv"]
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
 DFFASRHQNx1_ASAP7_75t_R \\g_si.vq$_DFF_PN0_  (.CLK(clk), .D(d), .RESETN(rs_b), .SETN(one), .QN(q1));
 DFFASRHQNx1_ASAP7_75t_R \\e_out$_DFF_PN0_  (.CLK(clk), .D(d), .RESETN(rs), .SETN(one), .QN(q2));
endmodule
"""


@need
def test_leaf_cells_are_extracted_by_script_and_proven_strict(tmp_path):
    (tmp_path / "n.v").write_text(NET)
    assert F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")] + RTL) == 0
    r = json.loads((tmp_path / "o/fold_netlist_leaf.json").read_text())
    assert len(r["cells"]) == 5 and [f["ok"] for f in r["formal"]] == [True, True] and [f["equal"] for f in r["formal"]] == [True, False]
    assert r["netlist_loads"]["sinks"] == {"DFFASRHQN.RESETN": 2} and r["netlist_loads"]["buffers_in_tree"] == 1


@need
def test_a_changed_leaf_netlist_is_refused(tmp_path):
    (tmp_path / "n.v").write_text(NET.replace(".B(rst_n),\n    .Y(\\u_rs/_2_ )", ".B(\\u_rs/_3_ ),\n    .Y(\\u_rs/_2_ )"))   # s1 no longer gated by rst_n
    rc = None
    try:
        rc = F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")] + RTL)
    except SystemExit:
        rc = 1
    assert rc == 1


def test_unknown_leaf_cell_type_is_refused(tmp_path):
    (tmp_path / "n.v").write_text(NET.replace("AND2x4_ASAP7_75t_R", "OR2x4_ASAP7_75t_R"))
    with pytest.raises(SystemExit):
        F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")] + RTL)


@need
def test_a_flop_of_the_netlist_that_is_no_rtl_register_is_refused(tmp_path):
    (tmp_path / "n.v").write_text(NET.replace("endmodule", " DFFASRHQNx1_ASAP7_75t_R \\g_st[1].planted_reg[3]$_DFF_PN0_  (.CLK(clk), .D(d), .RESETN(rs), .SETN(one), .QN(q3));\nendmodule"))
    assert F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")] + RTL) == 1
    r = json.loads((tmp_path / "o/fold_netlist_leaf.json").read_text())
    assert r["verdict"] == "REFUSE" and r["flop_names"]["proc"]["netlist_only"] == ["g_st[1].planted_reg[3]"]


def test_without_rtl_files_it_does_not_run_and_is_not_a_pass(tmp_path, capsys):
    (tmp_path / "n.v").write_text(NET)
    assert F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")]) == 3
    assert "NOT RUN" in capsys.readouterr().out and not (tmp_path / "o/fold_netlist_leaf.json").exists()


def test_a_netlist_without_async_flops_is_refused(tmp_path):
    (tmp_path / "n.v").write_text("\n".join(l for l in NET.splitlines() if "DFFASRHQN" not in l))
    with pytest.raises(SystemExit):
        F.main(["--netlist", str(tmp_path / "n.v"), "--out", str(tmp_path / "o")] + RTL)
