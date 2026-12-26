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


P = {"pvw_0__u_ctl": {"TRUNK_D": 111, "FLAG_D": 123, "FIRST_INPUT_AGE": 511}, "pvw_1__u_ctl": {"TRUNK_D": 111, "FLAG_D": 123},
     "kvs_attn": {"ZB_ADD": 133, "FR_LEAD": 2}, "ectl_WS_0": {"RESPONSE_LAT": 31}}
V = {"TRUNK_D.pair0": 111, "TRUNK_D.pair1": 111, "FLAG_D.pair0": 123, "FLAG_D.pair1": 123, "Z_ADD": 133, "JOIN_GO.pair0": 3, "JOIN_GO.pair1": 3}
V8 = dict(V, Z_ADD=133, EXP_ADD=70, PV_LAG=149, PV_START_FIX=334)
W = dict(ECTL_HXK=48, d_qk=154, values=V8)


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
                                                                        record={"pv_trunk": {"k0": {"S": 2, "N": 1}}})))[1]
        return m

    monkeypatch.setattr(H, "_load", fake)
    f = tmp_path / "v.json"
    monkeypatch.setenv("OT_KV_HUB_BOOT_VALUES", str(f))
    f.write_text(json.dumps(W))                              # the law's 123 is refused
    with pytest.raises(ValueError, match="FLAG_D.pair0: lanes of this bind need 125"):
        H.regen(design())
    right = dict(V8, **{"FLAG_D.pair0": 125, "FLAG_D.pair1": 124})
    W2 = dict(W, values=right)
    f.write_text(json.dumps(W2))
    r = H.regen(design())
    assert r["record"]["boot_values_file"] == str(f) and r["params"]["ectl_WS_0"] == {"RESPONSE_LAT": 31, "HXK": 48}
    assert r["record"]["ectl_hxk"] == dict(value=48, controllers=1)
    f.write_text(json.dumps({k: x for k, x in W2.items() if k != "ECTL_HXK"}))
    with pytest.raises(ValueError, match="ECTL_HXK"):
        H.regen(design())
    for n in (0, 333, 335):
        f.write_text(json.dumps(dict(W, values=dict(right, PV_START_FIX=n))))
        with pytest.raises(ValueError, match="the calendar gives 334"):
            H.regen(design())
    f.write_text(json.dumps(dict(W, values=dict(right, **{"TRUNK_D.pair1": 112}))))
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


def test_flag_slot_is_law_plus_k0_of_the_side():
    _, boot = H.split(design(), P)
    got = {r["field"]: r["bound"] for r in H.flag_slot(boot, {"pv_trunk": {"k0": {"S": 2, "N": 1}}})}
    assert (got["FLAG_D.pair0"], got["FLAG_D.pair1"], got["TRUNK_D.pair0"], got["Z_ADD"]) == (125, 124, 111, 133)
    for rec in ({}, {"pv_trunk": {"k0": {"S": 2}}}):
        with pytest.raises(ValueError, match="k0 has no side"):
            H.flag_slot(boot, rec)
