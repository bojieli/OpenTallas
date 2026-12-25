"""kv_pv_col_regen_hb: the split between RTL parameters and boot values, and a value wrong by 1 is caught."""
import importlib.util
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
     "kvs_attn": {"ZB_ADD": 133, "FR_LEAD": 2}, "ectl_WS_0": {"RESPONSE_LAT": 26}}
V = {"TRUNK_D.pair0": 111, "TRUNK_D.pair1": 111, "FLAG_D.pair0": 123, "FLAG_D.pair1": 123, "Z_ADD": 133, "JOIN_GO.pair0": 3, "JOIN_GO.pair1": 3}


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
    assert keep == {"pvw_0__u_ctl": {"FIRST_INPUT_AGE": 511}, "kvs_attn": {"FR_LEAD": 2}, "ectl_WS_0": {"RESPONSE_LAT": 26}}
    assert {r["field"]: r["bound"] for r in boot} == {k: v for k, v in V.items() if not k.startswith("JOIN")}
    assert H.compare(boot, V) == []
    for r in boot:
        for d in (-1, 1):
            assert len(H.compare(boot, dict(V, **{r["field"]: V[r["field"]] + d}))) == 1
    assert len(H.compare(boot, dict(V, **{"JOIN_GO.pair1": 2}))) == 1
    assert len(H.compare(boot, {k: v for k, v in V.items() if k != "JOIN_GO.pair0"})) == 1
