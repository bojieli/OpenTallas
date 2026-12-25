"""rows_kv_pvelastic.py (PV-ELASTIC-PLAN 12-06): synthetic plan / as-built tree, no die data."""
import copy
import json
import re
import sys
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvelastic as R
import schema


def plan():
    pair = lambda i: {"inst": i, "module": "kv3_pv_pair"}
    pt = {"kv3_pv_v12": {"hard_cores": [pair("pvg0_p0"), pair("pvg0_p3"), {"inst": "x", "module": "other"}], "verilog_defines": ["OT_PV_VPORT_SELREP32"]},
          "kv3_pv_v12e": {"hard_cores": [pair("pvg1_p2")]},
          "kv3_hub_C": {"hard_cores": [{"inst": "ahub", "module": "qkd_ahub"}]}}
    return {"partitions": [{"name": "pv_N_7", "type": "kv3_pv_v12"}, {"name": "pv_N_7e", "type": "kv3_pv_v12e"}, {"name": "hub_C", "type": "kv3_hub_C"}],
            "partition_types": pt}


def cells_doc():
    return {"schema": "opentallas.kv_p4.cell_conns.v1",
            "types": {"kv3_pv_v12": {"bus_drivers": [], "leaf_binds": [], "rewired": [], "replicas": ["pv_N_7"],
                                     "cells": {"u_efault": {"module": "ot_dp_efault", "params": {}, "conns": {}}}}}}


def tree(tmp_path, p=None, doc=None):
    t = tmp_path / "g" / "tree"
    d = t / "physical/die_plan/qwen_kvsys/plan_of_record"
    d.mkdir(parents=True)
    (d / "plan.json").write_text(json.dumps(p or plan()))
    (d / "plan_cells.json").write_text(json.dumps(doc or cells_doc()))
    (d / "asbuilt.json").write_text(json.dumps({"plan_cells": "physical/die_plan/qwen_kvsys/plan_of_record/plan_cells.json", "substitute_inst": []}))
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "qkd_pv_el_front.sv").write_text("module qkd_pv_el_front; endmodule\n")
    return t, d


def run(tmp_path, d, *extra, src="plan.json"):
    return R.main(["x", str(d / src), str(d / "out.json"), str(tmp_path / "rep.json"), "--asbuilt",
                   "physical/die_plan/qwen_kvsys/plan_of_record/asbuilt.json", "--rtl", str(tmp_path / "rtl"), *extra])


def test_fronts_intercepts_parameters_and_scope(tmp_path):
    t, d = tree(tmp_path)
    assert run(tmp_path, d, "--tags", "open", "--defines", "1") == 0
    rep = json.loads((tmp_path / "rep.json").read_text())
    assert rep["fronts"] == 6 and rep["types"] == {"kv3_pv_v12": 4, "kv3_pv_v12e": 2} and len(rep["not_expressed"]) == 5
    assert rep["flops_static"] == 6 * (2 * (256 * 128 + 256 * 16) + 516)
    ab = json.loads((d / "asbuilt.json").read_text())
    assert ab["plan_cells"].endswith("plan_cells_pvelastic.json") and ab["substitute_inst"] == []      # no source-rule field touched
    doc = json.loads((t / ab["plan_cells"]).read_text())
    assert json.loads((d / "plan_cells.json").read_text()) == cells_doc()                                # the published file is not written
    v12 = doc["types"]["kv3_pv_v12"]
    assert set(v12["cells"]) == {"u_efault", "el_g0_p0_s0", "el_g0_p0_s1", "el_g0_p3_s0", "el_g0_p3_s1"}
    assert v12["cells"]["el_g0_p3_s1"]["params"] == {"DEPTH": 256, "EDEPTH": 0, "HI": 1, "MUT": 0}
    assert v12["cells"]["el_g0_p0_s1"]["params"]["HI"] == 0 and v12["cells"]["el_g0_p0_s0"]["module"] == "qkd_pv_el_front"
    assert set(v12["cells"]["el_g0_p0_s0"]["conns"]) == {"clk", "rst_n"}                                # valid pins open: never a constant
    ic = {(r["inst"], r["port"]): (r["cell"], r["in"], r["out"]) for r in v12["intercepts"]}
    assert len(ic) == 16 and ic[("pvg0_p3", "s1__pv2")] == ("el_g0_p3_s1", "pv2", "o_pv2")
    assert ic[("pvg0_p0", "s0__fault")] == ("el_g0_p0_s0", "bank_fault", "sf") and ic[("pvg0_p0", "s0__bc")][2] == "o_bc"
    assert doc["types"]["kv3_pv_v12e"]["replicas"] == ["pv_N_7e"] and "kv3_hub_C" not in doc["types"]
    q = json.loads((d / "out.json").read_text())
    assert q["partition_types"]["kv3_pv_v12"]["verilog_defines"] == ["OT_PV_VPORT_SELREP32", "OT_KV_PV_ELASTIC"]
    assert "verilog_defines" not in q["partition_types"]["kv3_hub_C"]
    node = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["verilog_defines"]
    for tp in q["partition_types"].values():
        jsonschema.validate(tp.get("verilog_defines", []), node)
    assert (t / "rtl/qwen_sys/kv_pv_elastic_20261206/qkd_pv_el_front.sv").is_file()


def test_idempotent_and_table(tmp_path):
    t, d = tree(tmp_path)
    tab = tmp_path / "tab.json"
    tab.write_text(json.dumps({"kv3_pv_v12e": {"el_g1_p2_s0": {"DEPTH": 8, "EDEPTH": 128}}}))
    args = ("--tags", "open", "--defines", "1", "--table", str(tab), "--types", "^kv3_pv_v12e$")
    assert run(tmp_path, d, *args) == 0
    f = t / json.loads((d / "asbuilt.json").read_text())["plan_cells"]
    one = (f.read_text(), (d / "out.json").read_text(), (d / "asbuilt.json").read_text())
    (d / "plan2.json").write_text(one[1])
    assert run(tmp_path, d, *args, src="plan2.json") == 0
    assert one == (f.read_text(), (d / "out.json").read_text(), (d / "asbuilt.json").read_text())
    doc = json.loads(f.read_text())
    assert set(doc["types"]["kv3_pv_v12"]["cells"]) == {"u_efault"} and "intercepts" not in doc["types"]["kv3_pv_v12"]
    assert doc["types"]["kv3_pv_v12e"]["cells"]["el_g1_p2_s0"]["params"] == {"DEPTH": 8, "EDEPTH": 128, "HI": 1, "MUT": 0}
    assert json.loads((tmp_path / "rep.json").read_text())["flops_static"] == 2 * (8 * 128 + 128 * 16) + 516 + 2 * (256 * 144) + 516


def test_fails_closed(tmp_path):
    t, d = tree(tmp_path)
    assert run(tmp_path, d) == 1                                         # default --tags fail: the valid lanes have no plan form
    assert not (d / "out.json").exists() and not (d / "plan_cells_pvelastic.json").exists()
    assert "plan_cells.json" in json.loads((d / "asbuilt.json").read_text())["plan_cells"]
    assert run(tmp_path, d, "--tags", "open", "--depth", "100") == 1    # DEPTH not a power of two
    assert run(tmp_path, d, "--tags", "open", "--types", "^kv3_hub") == 1
    p = plan()
    p["partition_types"]["kv3_pv_v12"]["hard_cores"][0]["inst"] = "bank7"
    errs = []
    R.banks(p, re.compile("^kv3_pv"), errs)
    assert errs and "bank7" in errs[0]
    doc = cells_doc()
    doc["types"]["kv3_pv_v12"]["rewired"] = [{"sink": {"inst": "pvg0_p0", "port": "s0__bc"}, "driver": {"net": "clk"}}]
    errs = []
    R.apply_cells(doc, plan(), R.banks(plan(), re.compile("^kv3_pv"), []), errors=errs)
    assert any("already intercepted / rewired" in e for e in errs)
    p = plan()
    p["partition_types"]["kv3_pv_v12e"]["param_base_type"] = "kv3_pv_v12"
    errs = []
    R.apply_cells(cells_doc(), p, R.banks(p, re.compile("^kv3_pv"), []), errors=errs)
    assert any("clone" in e for e in errs)
    bad = tmp_path / "repo" / "physical/die_plan/x"
    bad.mkdir(parents=True)
    (bad / "plan.json").write_text(json.dumps(plan()))
    try:
        R.main(["x", str(bad / "plan.json"), str(bad / "o.json"), str(bad / "r.json"), "--asbuilt", "a.json", "--tags", "open"])
        assert False
    except SystemExit as e:
        assert "refusing" in str(e)


def test_bounds_table_gives_per_bank_depth(tmp_path):
    t, d = tree(tmp_path)
    bn = {f"native_composite_pv_N_7e_pvg1_p2.s{s}": {"spread": sp} for s, sp in ((0, 58), (1, 126))}
    b = tmp_path / "bounds.json"
    b.write_text(json.dumps({"base": bn, "m4": {}}))
    args = ("--tags", "open", "--types", "^kv3_pv_v12e$", "--bounds", str(b))
    assert run(tmp_path, d, *args) == 0
    doc = json.loads((t / json.loads((d / "asbuilt.json").read_text())["plan_cells"]).read_text())
    c = doc["types"]["kv3_pv_v12e"]["cells"]
    assert c["el_g1_p2_s0"]["params"]["DEPTH"] == 64 and c["el_g1_p2_s1"]["params"]["DEPTH"] == 128
    assert run(tmp_path, d, *args, "--bind", "m4") == 1                    # a bank the table lacks: refused
    errs = []
    R.bounds_table(plan(), {"kv3_pv_v12e": [(1, 2, 0)]}, {"native_composite_pv_N_7e_pvg1_p2.s0": {"spread": 255}}, errs)
    assert errs and "> 256" in errs[0]
    assert R.bounds_table(plan(), {"kv3_pv_v12e": [(1, 2, 0)]}, {"native_composite_pv_N_7_pvg1_p2.s0": {"spread": 30}}, []) == \
        {"kv3_pv_v12e": {"el_g1_p2_s0": {"DEPTH": 32}}}                    # split piece: as-built name of the unsplit partition
    assert R.bounds_table(plan(), {"kv3_pv_v12e": [(1, 2, 0)]}, {"native_composite_pv_N_7e_pvg1_p2.s0": {"spread": 1}}, []) == \
        {"kv3_pv_v12e": {"el_g1_p2_s0": {"DEPTH": 8}}}


def test_tags_emit_pieces_and_astk_sources(tmp_path):
    t, d = tree(tmp_path)
    p = plan()
    p["partitions"].append({"name": "hg_EN_7", "type": "hg"})
    p["partition_types"]["hg"] = {}
    (d / "plan.json").write_text(json.dumps(p))
    (d / "asbuilt.json").write_text(json.dumps({
        "plan_cells": str((d / "plan_cells.json").relative_to(t)),
        "map": {"parts": {
            "astk_EN__u_strip_g_er_chain_u_er_g_owner_7__u_owner": ["hg_EN_7", "owner"],
            "vport_EN_3": ["pv_N_7e", "vport_E"],
        }},
    }))
    (tmp_path / "rtl/qkd_pv_el_etag.sv").write_text("module qkd_pv_el_etag; endmodule\n")
    tagjoin = tmp_path / "rtl/qkd_pv_el_tagjoin.sv"
    tagjoin.write_text("module qkd_pv_el_tagjoin; endmodule\n")
    assert run(tmp_path, d, "--tags", "on") == 0
    assert (t / R.RTL_REL / tagjoin.name).read_bytes() == tagjoin.read_bytes()
    ab = json.loads((d / "asbuilt.json").read_text())
    doc = json.loads((t / ab["plan_cells"]).read_text())["types"]
    assert len(doc["kv3_pv_v12"]["riders"]) == 16
    rr = doc["kv3_pv_v12e"]["riders"]
    assert len(rr) == 8
    assert [(r["data"]["bits"], r["sink"]["bits"]) for r in rr[:2]] == [([0, 127], [0, 1]), ([128, 255], [2, 3])]
    assert rr[2]["source"] == {"port": "e_tag", "intercept": True, "group_width": 16}
    owner = doc["hg"]["cells"]["el_etag_owner"]
    assert owner["conns"]["response_v"] == [{"inst": "owner", "port": "response_v", "bits": [0, 3]}]
    assert doc["hg"]["intercepts"][0]["out"] == "e_data"
    q = json.loads((d / "out.json").read_text())
    assert q["partition_types"]["kv3_pv_v12e"]["verilog_defines"] == [R.DEFINE]
    f = t / ab["plan_cells"]
    before = f.read_bytes()
    assert run(tmp_path, d, "--tags", "on", src="out.json") == 0
    assert f.read_bytes() == before


def test_define_off_form_has_no_riders(tmp_path):
    t, d = tree(tmp_path)
    p = json.loads((d / "plan.json").read_text())
    assert run(tmp_path, d, "--tags", "open", "--defines", "0") == 0
    assert json.loads((d / "out.json").read_text()) == p
    ab = json.loads((d / "asbuilt.json").read_text())
    assert all("riders" not in r for r in json.loads((t / ab["plan_cells"]).read_text())["types"].values())
