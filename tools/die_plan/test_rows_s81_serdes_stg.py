"""C-S81-SERDES-STG: the row adds the staged-decoder defines and the 10 landing multicycle rows, is idempotent, refuses a type
that is not the landed decoder form, passes the plan schema fragment for mcp, and gen_phys emits the contract SDC lines."""
import copy
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, os.path.join(ROOT, "tools/diecomp/constructs")):
    sys.path.insert(0, p)
import emit  # noqa: E402
import rows_s81_serdes_stg as R  # noqa: E402

BASE = ["OT_KP4_DEC_HARD", "OT_S81_LPL_CHUNK", "OT_S81_LPL_MIDVLD", "OT_S81_DCHN_KLOCK"]


def plan():
    return {"partition_types": {t: {"verilog_defines": list(BASE)} for t in R.TYPES + ["serdes__t4"]}}


def test_apply_adds_defines_and_rows():
    p, rep = R.apply(plan())
    for t in R.TYPES:
        v = p["partition_types"][t]["verilog_defines"]
        assert v == BASE + R.DEFINES
        rows = p["partition_types"][t]["mcp"]
        assert [r["name"] for r in rows] == ["kp4_lpl%d" % n for n in (0, 1, 2, 3, 4, 5, 6, 7, 8, 10)]   # 9 is swept by synthesis
        assert all(r["c"] == 2 and r["hold"] == 3 for r in rows)
        assert rep[t]["defines_added"] == R.DEFINES and len(rep[t]["mcp_added"]) == 10
    t4 = p["partition_types"]["serdes__t4"]                           # other serdes types: multicycle rows only
    assert t4["verilog_defines"] == BASE and len(t4["mcp"]) == 10 and rep["serdes__t4"]["defines_added"] == []
    q, _ = R.apply(plan(), mcp_all=False)
    assert "mcp" not in q["partition_types"]["serdes__t4"]


def test_idempotent():
    p, _ = R.apply(plan())
    q, rep = R.apply(copy.deepcopy(p))
    assert q == p and all(not r["defines_added"] and not r["mcp_added"] for r in rep.values())


def test_refuses_non_landed_form_and_unknown_type():
    p = plan()
    p["partition_types"]["serdes__t13"]["verilog_defines"].remove("OT_S81_LPL_CHUNK")
    for bad in (p, {"partition_types": {}}):
        try:
            R.apply(bad)
        except SystemExit:
            continue
        raise AssertionError("must refuse")


def test_conflicting_row_refused():
    p = plan()
    p["partition_types"]["serdes__t13"]["mcp"] = [{"name": "kp4_lpl0", "c": 2, "from": ["a*"], "to": ["b*"]}]
    try:
        R.apply(p)
    except SystemExit:
        return
    raise AssertionError("a different row of the same name must be refused")


def test_rows_fit_schema_and_emit_contract_lines():
    import schema
    frag = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["mcp"]
    props = frag["items"]["properties"]
    import re
    for r in R.mcp_rows():
        assert set(r) <= set(props) and set(frag["items"]["required"]) <= set(r)
        for g in r["from"] + r["to"]:
            assert re.fullmatch(props["from"]["items"]["pattern"], g), g
        a, b = emit.mcp_path_lines(r)
        assert a.startswith("set_multicycle_path -setup 2 -from [get_cells {u_bound.u_core.u_dec.u_lpl_")
        assert b.startswith("set_multicycle_path -hold 3 -from [get_cells {u_bound.u_core.u_dec.u_lpl_")
        assert "_w.*}] -to [get_cells {" in a and a.endswith("_r.*}]")


def test_extra_define_enc_chs():
    p = plan()
    for t in R.TYPES:
        p["partition_types"][t]["verilog_defines"].append("OT_S81_KP4_ENC_PW16")
    q, rep = R.apply(copy.deepcopy(p), types=["serdes__t1__clfe1f0815"], extra=["OT_S81_KP4_ENC_CHS"])
    assert q["partition_types"]["serdes__t1__clfe1f0815"]["verilog_defines"][-1] == "OT_S81_KP4_ENC_CHS"
    assert "OT_S81_KP4_ENC_CHS" not in q["partition_types"]["serdes__t13"]["verilog_defines"]
    for bad in (dict(extra=["OT_NOT_KNOWN"]), dict(types=["serdes__t4"], extra=["OT_S81_KP4_ENC_CHS"])):
        try:
            R.apply(plan(), **bad)
        except SystemExit:
            continue
        raise AssertionError("must refuse")
