"""PAIR-ELASTIC 12-06: row C-PAIR-ELASTIC (tools/die_plan/rows_pair_elastic.py) and the elastic pair recipe."""
import json
import os
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows_pair_elastic as R  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def plan(module="kv3_sys_c_part", die="qwen_kvsys", defs=("OT_KV_SYSC_WEST_ABORT_CRC_EARLY",)):
    return {"die": {"name": die},
            "partition_types": {"kv3_sys_c": {"module": module, "cells": 147573, "note": "x", "verilog_defines": list(defs)},
                                "kv3_pc_v3": {"module": "kv3_pc_part", "cells": 5, "verilog_defines": ["OT_BOOT_CMPSPLIT"]}}}


def test_row_sets_the_define_on_the_master_type_only(tmp_path):
    (tmp_path / "in.json").write_text(json.dumps(plan()))
    assert R.main([str(tmp_path / "in.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json")]) == 0
    out = json.loads((tmp_path / "out.json").read_text())
    t = out["partition_types"]["kv3_sys_c"]
    assert t["verilog_defines"] == ["OT_KV_SYSC_WEST_ABORT_CRC_EARLY", "OT_PAIR_ELASTIC"] and t["cells"] == 147573 + R.CELLS
    assert "C-PAIR-ELASTIC" in t["note"] and out["partition_types"]["kv3_pc_v3"] == plan()["partition_types"]["kv3_pc_v3"]
    rep = json.loads((tmp_path / "rep.json").read_text())
    assert (rep["die"], rep["type"], rep["master"], rep["state"]) == ("qwen_kvsys", "kv3_sys_c", "qkd_d2d_static_sfm", "on")
    # every define a plan may carry is a bare macro name (gen_phys.type_verilog_defines)
    assert all(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", d) for d in t["verilog_defines"])
    # --off returns the plan to the input except the note
    assert R.main([str(tmp_path / "out.json"), str(tmp_path / "back.json"), str(tmp_path / "rep2.json"), "--off"]) == 0
    back = json.loads((tmp_path / "back.json").read_text())["partition_types"]["kv3_sys_c"]
    assert back["verilog_defines"] == ["OT_KV_SYSC_WEST_ABORT_CRC_EARLY"] and back["cells"] == 147573


def test_compute_die_and_conflicts():
    q = plan("qfd_qc_glue_part", "qwen_compute", ("OT_QC_SF_PROG_RELAY",))
    assert R.apply(q)["master"] == "qfd_d2d_static_ovl_sf7_obs1"
    with pytest.raises(SystemExit, match="already set"):
        R.apply(q)
    with pytest.raises(SystemExit, match="belongs to qwen_compute"):
        R.apply(plan("qfd_qc_glue_part", "qwen_kvsys"))
    with pytest.raises(SystemExit, match="expected ONE"):
        R.apply({"partition_types": {"a": {"module": "other"}}})
    with pytest.raises(SystemExit, match="is not set"):
        R.apply(plan(), off=True)


def test_define_is_read_by_both_bound_masters_and_the_store_exists():
    """the define the row sets is not a silent no-op: the two bound masters' slot controls and the landing module read it"""
    rtl = ROOT / "rtl/qwen_sys"
    if not (rtl / "d2d_static_20261015/ot_qwen_d2d_sfm.sv").is_file():
        pytest.skip("rtl not in this sparse checkout")
    assert (ROOT / R.LAND_FILE).is_file()
    for f in ("d2d_static_20261015/ot_qwen_d2d_sfm.sv", "d2d_static_20261015/ot_qwen_d2d_safe7.sv"):
        t = (rtl / f).read_text()
        assert "`ifdef " + R.DEFINE in t and "ot_qwen_slot_land" in t, f


def test_elastic_recipe_is_the_exact_recipe_plus_slack():
    base = json.loads((HERE / "kv_pair_pins/pair_recipe.json").read_text())
    e = R.elastic_recipe(base)
    assert int(e["env"]["OT_KV_LINK_PHY"]) == int(base["env"]["OT_KV_LINK_PHY"]) + R.SLACK
    assert e["env"]["OT_KV_CAL_OFS"] == base["env"]["OT_KV_CAL_OFS"] and e["elastic"]["as_built_link_phy"] == int(base["env"]["OT_KV_LINK_PHY"])
    d = {k: v for k, v in e.items() if k != "elastic"}
    d["env"] = dict(d["env"], OT_KV_LINK_PHY=base["env"]["OT_KV_LINK_PHY"])
    assert d == base
    # the committed elastic recipe is exactly the generated one
    assert json.loads((HERE / "kv_pair_pins/pair_recipe_elastic.json").read_text()) == e
    with pytest.raises(SystemExit, match="already an elastic"):
        R.elastic_recipe(e)


def test_asbuilt_gets_the_die_wide_define(tmp_path):
    """the master is dissolved: the bind elab reads only the as-built defines, so the row sets it there too"""
    (tmp_path / "in.json").write_text(json.dumps(plan()))
    (tmp_path / "ab.json").write_text(json.dumps({"top": "qfd_die", "rtl_roots": ["rtl"]}))
    (tmp_path / "ab.json").chmod(0o444)                  # a sealed tree file is read-only: the row replaces it, never writes through
    ino = (tmp_path / "ab.json").stat().st_ino
    a = [str(tmp_path / "in.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--asbuilt", str(tmp_path / "ab.json")]
    assert R.main(a) == 0
    assert json.loads((tmp_path / "ab.json").read_text())["defines"] == ["OT_PAIR_ELASTIC"]
    assert (tmp_path / "ab.json").stat().st_ino != ino
    assert json.loads((tmp_path / "rep.json").read_text())["asbuilt"]["defines"] == ["OT_PAIR_ELASTIC"]
    with pytest.raises(SystemExit, match="already set"):
        R.apply_asbuilt({"defines": ["-DOT_PAIR_ELASTIC"]})
    a[0] = str(tmp_path / "out.json"); a[1] = str(tmp_path / "back.json")
    assert R.main(a + ["--off"]) == 0 and json.loads((tmp_path / "ab.json").read_text())["defines"] == []
    # without --asbuilt the report says the bind would not see it
    assert R.main([str(tmp_path / "in.json"), str(tmp_path / "o2.json"), str(tmp_path / "r2.json")]) == 0
    assert "BIND_IGNORED" in json.loads((tmp_path / "r2.json").read_text())["warning"]
