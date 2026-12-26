"""kv_pv_col_regen_hb: the split between RTL parameters and boot values, and a value wrong by 1 is caught."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as N

import pytest

s = importlib.util.spec_from_file_location("hb", Path(__file__).with_name("kv_pv_col_regen_hb.py"))
H = importlib.util.module_from_spec(s)
s.loader.exec_module(H)


def cell(path, module, **p):
    return N(path=path, module=module, params=p, kind="leaf", ytype=module)


def design():
    return N(F=N(cells=[cell("pvw_0__u_ctl", H.TILE, FIRST_INPUT_AGE="511"), cell("pvw_1__u_ctl", H.TILE, FIRST_INPUT_AGE="511"),
                        cell("kvs_attn", H.ATTN), cell("ahub", H.AHUB), cell("x", "other")]), param_defaults={}, ab={})


P = {"pvw_0__u_ctl": {"TRUNK_D": 111, "FLAG_D": 125, "FIRST_INPUT_AGE": 511}, "pvw_1__u_ctl": {"TRUNK_D": 111, "FLAG_D": 124},
     "kvs_attn": {"ZB_ADD": 133, "FR_LEAD": 2}, "ectl_WS_0": {"RESPONSE_LAT": 31}}
V = {"TRUNK_D.pair0": 111, "TRUNK_D.pair1": 111, "FLAG_D.pair0": 125, "FLAG_D.pair1": 124, "Z_ADD": 133, "JOIN_GO.pair0": 3, "JOIN_GO.pair1": 3}
V8 = dict(V, Z_ADD=133, EXP_ADD=70, PV_LAG=149, PV_START_FIX=334, FR_OFS=-45, HUB_START_DLY=126, PUB_GAP=176)
W = dict(ECTL_HXK=48, d_qk=154, fr_lead=2, values=V8)


def test_view_leaves_the_real_cells_alone():
    d = design()
    v = H.view(d)
    assert [c.module for c in v.F.cells] == [H.TILE, H.TILE, "qkd_kvs_attn_fl", "kvhb_ahub_strapped", "other"]
    assert v.F.cells[0].params["TRUNK_D"] == "54" and "TRUNK_D" not in d.F.cells[0].params and d.F.cells[2].module == H.ATTN
    d.F.cells.pop(1)
    with pytest.raises(ValueError):
        H.view(d)


def test_split_and_wrong_by_one():
    keep, boot = H.split(design(), P)
    assert keep == {"pvw_0__u_ctl": {"FIRST_INPUT_AGE": 511}, "kvs_attn": {"FR_LEAD": 2}, "ectl_WS_0": {"RESPONSE_LAT": 31}}
    assert {r["field"]: r["bound"] for r in boot} == {k: v for k, v in V.items() if not k.startswith("JOIN")}
    assert H.compare(boot, V) == []
    for r in boot:
        for d in (-1, 1):
            assert len(H.compare(boot, dict(V, **{r["field"]: V[r["field"]] + d}))) == 1
    assert len(H.compare(boot, dict(V, **{"JOIN_GO.pair1": 2}))) == 1
    assert len(H.compare(boot, {k: v for k, v in V.items() if k != "JOIN_GO.pair0"})) == 1


def test_regen_runs_the_hook_chain_and_stops_on_a_value_wrong_by_one(monkeypatch, tmp_path):
    """through regen() with the committed d24 hook; only the lane laws below it are replaced"""
    load = H._load

    def fake(name, f):
        m = load(name, f)                                   # the file has to be in the repository
        if name == "kv_pv_col_regen_d24":
            inner = m._load
            m._load = lambda n, g: (inner(n, g), N(regen=lambda ctx: dict(params={k: dict(v) for k, v in P.items()},
                                                                        record={})))[1]
        return m

    monkeypatch.setattr(H, "_load", fake)
    f = tmp_path / "v.json"
    monkeypatch.setenv("OT_KV_HUB_BOOT_VALUES", str(f))
    f.write_text(json.dumps(dict(W, values=dict(V8, **{"FLAG_D.pair0": 123, "FLAG_D.pair1": 123}))))    # the law number is refused
    with pytest.raises(ValueError, match="FLAG_D.pair0: lanes of this bind need 125"):
        H.regen(design())
    f.write_text(json.dumps(W))
    r = H.regen(design())
    assert r["record"]["boot_values_file"] == str(f) and r["params"]["ectl_WS_0"] == {"RESPONSE_LAT": 31, "HXK": 48}
    assert r["record"]["ectl_hxk"] == dict(value=48, controllers=1)
    f.write_text(json.dumps({k: x for k, x in W.items() if k != "ECTL_HXK"}))
    with pytest.raises(ValueError, match="ECTL_HXK"):
        H.regen(design())
    for n in (0, 333, 335):
        f.write_text(json.dumps(dict(W, values=dict(V8, PV_START_FIX=n))))
        with pytest.raises(ValueError, match="the calendar gives 334"):
            H.regen(design())
    f.write_text(json.dumps(dict(W, values=dict(V8, **{"TRUNK_D.pair1": 112}))))
    with pytest.raises(ValueError, match="TRUNK_D.pair1"):
        H.regen(design())
    monkeypatch.delenv("OT_BIND_PARAM_STRICT", raising=False)
    monkeypatch.delenv("OT_KV_HUB_BOOT_VALUES")
    with pytest.raises(ValueError, match="OT_KV_HUB_BOOT_VALUES is not set"):
        H.regen(design())
    monkeypatch.setenv("OT_KV_HUB_BOOT_VALUES", "none")
    assert "NOT COMPARED" in H.regen(design())["record"]["boot_values_status"]
    monkeypatch.setenv("OT_BIND_PARAM_STRICT", "1")
    with pytest.raises(ValueError, match="OT_KV_HUB_BOOT_VALUES is none"):
        H.regen(design())


def test_registers_from_ahub_to_pvfin_are_in_the_publish_gap():
    keep = {"kvs_attn": {"FR_LEAD": 2}}
    assert H.pub_gap(keep, W) == []
    for d in (dict(W, fr_lead=9), {k: v for k, v in W.items() if k != "fr_lead"}):
        assert "registers bound" in H.pub_gap(keep, d)[0]
    for n in (174, 175, 177, 178):                                          # 174: without the two registers; 178: FR_OFS -47 has them already, counted twice
        assert "needs 176" in H.pub_gap(keep, dict(W, values=dict(V8, PUB_GAP=n)))[0]
    assert H.pub_gap({"kvs_attn": {"FR_LEAD": 9}}, dict(W, fr_lead=9, values=dict(V8, PUB_GAP=183))) == []


def test_pvfin_wrapper_with_registers_sets_fr_lead():
    D = H._load("d24", H.HERE / "kv_pv_col_regen_d24.py")
    old = [dict(src=a, dst=f"pvfin.{b}", stages=2) for a, b in D.FR]
    rz = [dict(inst="pvfin", module="qkd_pv_fin_s2x8_pin_i1_rst2_rz9")]
    assert D.fr_lead(dict(substitute_inst=rz))[0] == 9
    assert D.fr_lead(dict(substitute_inst=[dict(inst="pvfin", module="qkd_pv_fin_s2x8_pin_i1_rst2")], land_intra_stations=dict(nets=old)))[0] == 2
    with pytest.raises(ValueError, match="same nets"):
        D.fr_lead(dict(substitute_inst=rz, land_intra_stations=dict(nets=old)))
    src = (H.HERE.parents[3] / "rtl/qwen_sys/split_20261014/qkd_pv_fin_s2x8_rz9.sv").read_text()
    assert "localparam integer N = 9;" in src and src.count(".D(N)") == 3


def test_each_tile_gets_law_flag_plus_the_k0_of_its_pair(monkeypatch):
    B = H._load("base", H.HERE / "kv_pv_col_regen.py")
    law = dict(TRUNK_D_asb=54, FLAG_D_asb=58, C=57, TRUNK_D=111, FLAG_D=123, k0={"S": 2, "N": 1},
               columns={"pvw_0.s0": dict(cmd_pad=0, flag_pad=0)})
    ctl = {"pvw_0__u_ctl": None, "pvw_1__u_ctl": None}
    pads = N(SIDES=(("S", "pvw_0"), ("N", "pvw_1")), LegView=lambda ctx: N(ctl=ctl), plan=lambda V: (law, []))
    monkeypatch.setattr(B, "_load", lambda n, f: pads)
    params, rec = B.pv_trunk(None)
    assert [params[p]["FLAG_D"] for p in sorted(ctl)] == [125, 124] and rec["FLAG_D"] == 123
