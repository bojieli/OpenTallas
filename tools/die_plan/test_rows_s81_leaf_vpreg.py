import copy, gzip, json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_s81_leaf_vpreg as V          # noqa: E402
import s81_vp_nrrep_overlay as N         # noqa: E402
import s81_vp_selrep_overlay as SEL      # noqa: E402
import s81_vp_nrrep_lockstep as LS       # noqa: E402

RAW = HERE / "fixtures/s81_vp_xr/ot_s81sl_vp.sv.gz"
BASE = ["OT_S81SL_VP_SRAMREG", "OT_S81SL_VP_CFX", "OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB"]


def plan():
    return {"partition_types": {"ot_s81sl_leaf__t53__clb66fa5cb": {"verilog_defines": list(BASE)},
                                "ot_s81sl_leaf__t74": {"verilog_defines": list(BASE) + ["OT_S81SL_VP_SELREP"]},
                                "ot_s81sl_kv_leaf__t1": {"verilog_defines": ["OT_S81_VN_CONST_ZERO"] + BASE},
                                "col_h9_r2__t1": {"verilog_defines": ["X"]}}}


def raw():
    return gzip.decompress(RAW.read_bytes()).decode()


def test_overlay_counts_lines_and_order():
    s = SEL.patch(raw())
    out = N.patch(s)
    assert out.count("\n") == s.count("\n")
    assert [i for i, (x, y) in enumerate(zip(s.split("\n"), out.split("\n"))) if x != y].__len__() == len(N.EDITS)
    assert "parameter integer NRREP = `ifdef OT_S81SL_VP_NRREP 1 `else 0 `endif" in out
    assert "nq <= {8{dv1 && dop1 == OP_NORMR}}" in out and ": nrs[gq] ? q1r[16 * gq +: 16] :" in out
    assert "assign nrs = {8{nr_done}};" in out                                   # NRREP 0 = the SELREP expression
    assert out.index("reg [3:0] dop1;") < out.index("begin : g_nrr")             # dv1 / dop1 are declared before their use
    with pytest.raises(SystemExit, match="NRREP_OVERLAY_TWICE"):
        N.patch(out)
    with pytest.raises(SystemExit, match="NRREP_OVERLAY_NEEDS_SELREP"):
        N.patch(raw())
    with pytest.raises(SystemExit, match="NRREP_OVERLAY_MISS"):
        N.patch(s.replace(": nr_done ? q1r[16 * gq +: 16] :", ": nr_done ? q1r[16 * gq +: 15] :"))


def test_lockstep_forms_differ_only_in_the_select():
    f = LS.forms(N.patch(SEL.patch(raw())))
    dut, ref = f["move"]
    assert "parameter integer NRREP = 1" in dut and "parameter integer NRREP = 0" in ref and "module ot_s81sl_vp_ref #(" in ref
    assert "nq <= {8{dv && dop == OP_NORMR}}" in f["mutant"][0]
    t = LS.tb(LS.LS.ports(dut), 1)
    assert "u_a.nr_done" in t and "n_go_a !== n_go_b" in t and "n_pre_a !== n_pre_b" in t


def test_ops_add_missing_defines_only():
    P = plan()
    doc = V.build(P, r"^ot_s81sl_leaf__")
    assert doc["types"] == ["ot_s81sl_leaf__t53__clb66fa5cb", "ot_s81sl_leaf__t74"]
    by = {o["path"].split("/")[2]: o for o in doc["ops"]}
    assert by["ot_s81sl_leaf__t53__clb66fa5cb"]["value"] == BASE + V.DEFINES and by["ot_s81sl_leaf__t53__clb66fa5cb"]["old"] == BASE
    assert by["ot_s81sl_leaf__t74"]["value"] == BASE + ["OT_S81SL_VP_SELREP", "OT_S81SL_VP_NRREP"]
    assert V.build(P)["types"] == doc["types"]                                    # default: leaf only, kv_leaf and columns untouched
    import apply_ops
    assert not apply_ops.apply(P, doc["ops"])[3]
    assert V.build(P)["ops"] == []                                                # second run: nothing to do


def test_refusals(tmp_path):
    P = plan()
    P["partition_types"]["ot_s81sl_leaf__t9"] = {"verilog_defines": ["OT_S81SL_VP_CFX"]}
    with pytest.raises(ValueError, match="no OT_S81SL_VP_SRAMREG"):
        V.build(P)
    with pytest.raises(ValueError, match="no type matches"):
        V.build(plan(), "nomatch")
    f = tmp_path / V.REL
    f.parent.mkdir(parents=True)
    f.write_text(SEL.patch(raw()))
    with pytest.raises(ValueError, match="S81-VP-NRREP"):
        V.build(plan(), tree=tmp_path)
    f.write_text(N.patch(SEL.patch(raw())))
    assert V.tree_check(tmp_path) == [] and V.build(plan(), tree=tmp_path)["types"]


def test_row_form(tmp_path):
    p, o, r = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "r.json"
    p.write_text(json.dumps(plan()))
    assert V.main(["row", str(p), str(o), str(r), "--types", "t53"]) == 0
    out = json.loads(o.read_text())["partition_types"]
    assert out["ot_s81sl_leaf__t53__clb66fa5cb"]["verilog_defines"] == BASE + V.DEFINES
    assert out["ot_s81sl_leaf__t74"] == plan()["partition_types"]["ot_s81sl_leaf__t74"]
    assert json.loads(r.read_text())["types"] == ["ot_s81sl_leaf__t53__clb66fa5cb"]
    assert V.main(["row", str(p), str(o), str(r), "--types", "nomatch"]) == 2


def test_spr_option(tmp_path):
    doc = V.build(plan(), "t53", spr=True)
    assert doc["ops"][0]["value"] == BASE + V.DEFINES + [V.SPR]
    f = tmp_path / V.REL
    f.parent.mkdir(parents=True)
    f.write_text(N.patch(SEL.patch(raw())))
    assert V.tree_check(tmp_path) == []                                           # SPR is only required when asked for
    with pytest.raises(ValueError, match="S81-VPW-SPR"):
        V.build(plan(), "t53", tree=tmp_path, spr=True)


def test_npx_overlay_and_option(tmp_path):
    import s81_vp_npx_overlay as X
    import s81_vp_npx_lockstep as XL
    base = N.patch(SEL.patch(raw()))
    out = X.patch(base)
    assert out.count("\n") == base.count("\n")
    assert out.count("`ifdef OT_S81SL_VP_NPX") == X.SITES + 1
    norm = lambda t: " ".join(t.replace("/* " + X.TAG + " */", "").split())                          # noqa: E731
    assert norm(X.resolve(out, False)) == norm(base)                                                 # define absent = the source tokens
    on = X.resolve(out, True)
    assert "n_go_i <= e_nm || nr_done;" in on and "n_pre <= n_pre_i;" in on and "output reg           n_go, output reg [127:0] n_pre," in on
    with pytest.raises(SystemExit, match="NPX_OVERLAY_TWICE"):
        X.patch(out)
    with pytest.raises(SystemExit, match="NPX_OVERLAY_NEEDS_NRREP"):
        X.patch(SEL.patch(raw()))
    f = XL.forms(out)
    assert "n_go_i" in f["move"][0] and "n_go_i" not in f["move"][1] and "n_pre <= q1r;" in f["mutant"][0]
    t = XL.tb(XL.LS.ports(out), 1)
    assert t.count("_d !== ") == 6 and "if (lo_v_a !== lo_v_b)" in t
    doc = V.build(plan(), "t53", spr=True, npx=True)
    assert doc["ops"][0]["value"] == BASE + V.DEFINES + [V.SPR, V.NPX]
    g = tmp_path / V.REL
    g.parent.mkdir(parents=True)
    g.write_text(base)
    with pytest.raises(ValueError, match="S81-VP-NPX"):
        V.build(plan(), "t53", tree=tmp_path, npx=True)
    g.write_text(out)
    assert V.build(plan(), "t53", tree=tmp_path, npx=True)["types"]


def test_row_checks_the_launch_tree_by_default(tmp_path, monkeypatch):
    """kit A t53 12-06: the gate ran in a tree without the overlays; the row now refuses there"""
    p, o, r = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "r.json"
    p.write_text(json.dumps(plan()))
    f = tmp_path / "tree" / V.REL
    f.parent.mkdir(parents=True)
    f.write_text(SEL.patch(raw()))                                               # SELREP only: no NRREP overlay
    monkeypatch.chdir(tmp_path / "tree")
    assert V.main(["row", str(p), str(o), str(r), "--types", "t53"]) == 2
    assert "S81-VP-NRREP" in json.loads(r.read_text())["why"]
    f.write_text(N.patch(SEL.patch(raw())))
    assert V.main(["row", str(p), str(o), str(r), "--types", "t53"]) == 0
    assert json.loads(r.read_text())["tree_checked"] == str(tmp_path / "tree")
