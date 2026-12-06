from pathlib import Path

import pytest

import core_ck_delay as CKD
import rows_s81_col_col3ckdly as ROWS

HERE = Path(__file__).resolve().parent


def _plan():
    cores = [{"inst": "u_e8w.u_view.u_c", "module": ROWS.COL3}, {"inst": "u_e8e.u_view.u_c", "module": ROWS.COL3},
             {"inst": "u_e8w.u_view.u_ha", "module": "ot_v41_bf16_half"}]
    return {"partition_types": {"col_x": {"hard_cores": cores}, "other": {"hard_cores": [{"inst": "a", "module": ROWS.COL3}]}}}


def test_no_row_leaves_kit_unchanged(tmp_path):
    assert CKD.install(_plan()["partition_types"]["col_x"], tmp_path) == []
    assert list(tmp_path.iterdir()) == []


def test_rows_tool_and_install(tmp_path):
    plan = _plan()
    assert ROWS.apply(plan) == {"types": 1, "col3_cores": 2, "cell": ROWS.CELL}
    assert "clk_pin_delay" not in plan["partition_types"]["other"]["hard_cores"][0]
    cfg = CKD.install(plan["partition_types"]["col_x"], tmp_path)
    assert "export OT_CORE_CK_DELAY = 1" in cfg
    assert (tmp_path / CKD.TSV).read_text() == f"{ROWS.COL3}\tclk\t{ROWS.CELL}\t2\n"
    assert (tmp_path / CKD.TCL).read_bytes() == (HERE / CKD.TCL).read_bytes()


def test_partly_or_differently_declared_module_is_refused():
    plan = _plan()
    ROWS.apply(plan)
    cores = plan["partition_types"]["col_x"]["hard_cores"]
    cores[1]["clk_pin_delay"] = {"pin": "clk", "cell": "HB1xp67_ASAP7_75t_R"}
    with pytest.raises(ValueError, match="different rows"):
        CKD.rows(plan["partition_types"]["col_x"])
    del cores[1]["clk_pin_delay"]
    with pytest.raises(ValueError, match="all or none"):
        CKD.rows(plan["partition_types"]["col_x"])


def test_hook_is_opt_in_staged_and_schema_known():
    post = (HERE / "cts_post.tcl").read_text()
    assert post.index("core_ck_delay.tcl") > post.index("chn_ck_pad.tcl")
    assert post.index("core_ck_delay.tcl") < post.index("ot_pg_connect_all cts_post")
    assert 'OT_CORE_CK_DELAY) ne "1"} { return }' in (HERE / CKD.TCL).read_text()
    assert "_CKD.install(P.types[tn], kd)" in (HERE / "gen_phys.py").read_text()
    import schema as S
    item = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]
    assert item["properties"]["clk_pin_delay"]["required"] == ["pin", "cell"]
