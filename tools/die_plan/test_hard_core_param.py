"""FABLE-PD-QCC-0740: bind ERROR when a plan hard-core param_wrap row differs from the bound instance."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hard_core_param as H

ROW = dict(inst="u_sk", module="wrap_m", physical_inst="u_bound.u_sk", param_wrap=dict(base="skew_pipe", params={"SKEW_N": 6, "SKEW_S": 7}))


def _bound(n=6, s=7, mod="skew_pipe"):
    return f"module t(input clk);\n    {mod} #(.SKEW_N({n}), .SKEW_S({s}), .HI_PAD(18)) u_sk (\n        .clk(clk));\nendmodule\n"


def test_equal_params_pass():
    assert H.check_bound_text("T", _bound(), [ROW]) == []


def test_qcc_0740_values_are_errors():
    r = H.check_bound_text("T", _bound(8, 9), [ROW])
    assert len(r) == 2 and "SKEW_N bound 8, plan param_wrap 6" in r[0] and "SKEW_S bound 9, plan param_wrap 7" in r[1]


def test_wrong_module_missing_param_and_missing_instance():
    assert "bound module other" in H.check_bound_text("T", _bound(mod="other"), [ROW])[0]
    r = dict(ROW, param_wrap=dict(base="skew_pipe", params={"NOPE": 1}))
    assert "parameter NOPE bound None" in H.check_bound_text("T", _bound(), [r])[0]
    assert "found 0" in H.check_bound_text("T", "module t();\nendmodule\n", [ROW])[0]


def test_row_without_param_wrap_is_not_checked():
    row = {k: v for k, v in ROW.items() if k != "param_wrap"}
    assert H.check_bound_text("T", _bound(9, 9), [row]) == []


# ---- 12-23: plan row name = parameters = counted netlist (QC st_a bt2/bt3 case)
def _row(master="sta_region_nb0_h15_n9_s11_bt3", bt=3, hi=15, n=9, s=11):
    return dict(inst="u_r0", module=master, physical_master=master, physical_inst="u_bound.u_u_r0",
                param_wrap=dict(base="b", params={"HI_PAD": hi, "SKEW_N": n, "SKEW_S": s, "BT_LAT": bt}))


def test_name_equals_params():
    assert H.check_names("T", [_row()]) == []
    for kw, key in (dict(bt=2), "BT_LAT"), (dict(hi=14), "HI_PAD"), (dict(n=8), "SKEW_N"), (dict(s=13), "SKEW_S"):
        r = H.check_names("T", [_row(**kw)])
        assert len(r) == 2 and key in r[0], r  # module and physical_master both name it
    assert H.check_names("T", [_row(master="other_core")]) == []  # no station-region name: nothing to compare


def test_counted_netlist_holds_the_planned_master():
    ok = "module top();\n  sta_region_nb0_h15_n9_s11_bt3 \\u_bound.u_u_r0  (\n  .clk(c));\nendmodule\n"
    assert H.check_counted_text("T", [_row()], ok) == []
    old = ok.replace("_bt3", "_bt2")  # unsigned bt2 build counted while the plan says bt3
    r = H.check_counted_text("T", [_row()], old)
    assert len(r) == 1 and "sta_region_nb0_h15_n9_s11_bt2" in r[0] and "no sta_region_nb0_h15_n9_s11_bt3" in r[0]
    assert "holds none" not in r[0]
    assert "holds none" in H.check_counted_text("T", [_row()], "module top();\nendmodule\n")[0] or "none" in H.check_counted_text("T", [_row()], "module top();\nendmodule\n")[0]
    # another instance with the right master does not stand in for u_r0
    assert len(H.check_counted_text("T", [_row()], ok.replace("u_u_r0", "u_u_r1"))) == 1


def test_cli_reports_name_mismatch_and_counted(tmp_path, capsys):
    import json
    plan = {"partition_types": {"T": {"module": "T", "hard_cores": [_row(bt=2)]}}}
    (tmp_path / "p.json").write_text(json.dumps(plan))
    (tmp_path / "T.sv").write_text("module T();\n  b #(.HI_PAD(15), .SKEW_N(9), .SKEW_S(11), .BT_LAT(2)) u_u_r0 (\n  .clk(c));\nendmodule\n")
    assert H.main([str(tmp_path / "p.json"), str(tmp_path)]) == 1
    assert "says BT_LAT 3" in capsys.readouterr().out
    (tmp_path / "f.v").write_text("sta_region_nb0_h15_n9_s11_bt2 u_u_r0 (\n);\n")
    plan["partition_types"]["T"]["hard_cores"] = [_row()]
    (tmp_path / "p.json").write_text(json.dumps(plan))
    assert H.main([str(tmp_path / "p.json"), "--counted", f"T={tmp_path / 'f.v'}"]) == 1
    assert "HARD_CORE_COUNTED" in capsys.readouterr().out
