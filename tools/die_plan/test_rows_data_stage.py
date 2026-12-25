import copy, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.append(str(HERE.parent / "autoloop"))
import rows_data_stage as D   # noqa: E402
import rows_autoloop_lane as L  # noqa: E402

T = "svc_t"
# (start, end, slack, data_delay, wire_delay) -- names as measured (svc t4 3_place, kv pc form1)
TAB = [
    ("u_bound.u_bin_i_u_rsv_09_Q_p_2/q[143]$_DFF_P_/QN", "u_bound.u_sx.g_gi.o[41]$_DFF_PN0_/D", -179.9, 569.0, 569.0),   # bus landing
    ("u_bound.u_bin_i_u_rsv_09_Q_p_2/q[7]$_DFF_P_/QN", "u_bound.u_sx.g_gi.o[8]$_DFF_PN0_/D", -60.0, 400.0, 100.0),
    ("u_bound.u_y_xd_kvpc3_pc_pi_0_1.q[75]$_DFF_P_/QN", "u_bound.u_y_xd_kvpc3_pc_pi_0_2.q[75]$_DFF_P_/D", -543.0, 900.0, 800.0),
    ("u_bound.u_y_xd_kvpc9_pc_pi_0_1.q[3]$_DFF_P_/QN", "u_bound.u_y_xd_kvpc9_pc_pi_0_2.q[3]$_DFF_P_/D", -100.0, 600.0, 150.0),
    ("u_bound.u_sx.g_so.g_ab[0].o[149]$_DFF_PN0_/QN", "u_bound.u_sx.g_so.g_ab[1].o[149]$_DFF_PN0_/D", -219.0, 700.0, 659.0),
    ("u_bound.u_rrl_364/q$_DFF_P_/QN", "u_bound.u_x.g_rsreg.rq$_DFF_PN0_/RESETN", -293.0, 800.0, 400.0),               # reset: not ours
    ("cland_fstart_in_attn_i2[0]", "u_bound.u_cland_attn_i2/u_wen/q$_DFF_N_/D", -81.0, 300.0, 128.0),
    ("u_bound.u_bin_i_o_other/q[1]$_DFF_P_/QN", "u_bound.u_sx.o[1]$_DFF_PN0_/D", -90.0, 400.0, 100.0),                # not an input bus
]


def plan():
    return {"partition_types": {T: {"buses": [{"name": "i_u_rsv_09_Q_p_2", "dir": "in"}, {"name": "o_other", "dir": "out"}],
                                    "hard_cores": [{"inst": "kvpc3"}, {"inst": "kvpc9"}],
                                    "relay_depth": [{"inst": "kvpc3", "port": "pc__pi", "side": "sink", "bits": [0, 276], "D": 3}]}}}


def run(monkeypatch):
    got = []
    monkeypatch.setattr(L, "apply", lambda raw, e: got.extend(e) or dict(lanes={}, types=[T], skipped=[]))
    raw = plan()
    rep = D.apply(raw, {T: TAB})
    return raw, rep, got


def test_stage_count_from_slack_and_wire():
    o = dict(max_hop_um=250.0, ps_per_um=0.62, ovh_ps=70.0, max_stages=6)
    assert D.stages_needed(-60.0, 400.0, 100.0, -42.0, o) == 1                    # slack only: one split
    assert D.stages_needed(-179.9, 569.0, 569.0, -42.0, o) == 3                   # 917 um of wire: 4 hops of <= 250 um
    assert D.stages_needed(-543.0, 900.0, 800.0, -42.0, o) >= 5
    with pytest.raises(D.RowError):
        D.stages_needed(-900.0, 800.0, 100.0, -42.0, o)                          # allowed delay below the stage overhead


def test_lane_and_relay_knobs_and_unmapped(monkeypatch):
    raw, rep, got = run(monkeypatch)
    r = rep["types"][T]
    assert [e["scope"] for e in got] == ["lane:%s:i_u_rsv_09_Q_p_2" % T] and got[0]["delta_cycles"] == 3   # worst endpoint of the bus
    rows = {x["inst"]: x for x in raw["partition_types"][T]["relay_depth"]}
    assert rows["kvpc3"]["D"] > 3 and "DATA-STAGE" in rows["kvpc3"]["note"]                # existing row raised
    assert rows["kvpc9"]["side"] == "sink" and rows["kvpc9"]["bits"][0] == 3 and rows["kvpc9"]["D"] >= 1   # new row
    assert r["counts"]["reset_skipped"] == 1 and r["counts"]["lane"] == 2 and r["counts"]["relay"] == 2
    why = " ".join(u["reason"] for u in r["unmapped"])
    assert "hard leaf" in why and "landing-contract" in why and "output-bus" in why
    assert all("rrl" not in str(u["signature"]) for u in r["unmapped"])                 # reset leg never staged here
    assert rep["lag"] and all(x["rate"] == 1 and x["access_cycles"] == 1 and x["delta_cycles"] >= 1 for x in rep["lag"])


def test_no_table_or_no_failing_data_is_byte_copy(tmp_path):
    import json
    pin = tmp_path / "in.json"
    pin.write_text(json.dumps(plan()) + "\n")
    assert D.main([str(pin), str(tmp_path / "o.json"), str(tmp_path / "r.json")]) == 0
    assert (tmp_path / "o.json").read_bytes() == pin.read_bytes()
    tab = tmp_path / "t.tsv"
    tab.write_text("#tt_path_dump v1 endpoints 1 n 1\nE\tu.a$_DFF_P_/D\t-10.0\t0\t0\t0\t100\t10\t0\t3\tu.b$_DFF_P_/QN\tsetup\t1\n")
    assert D.main([str(pin), str(tmp_path / "o2.json"), str(tmp_path / "r2.json"), "--table", "%s=%s" % (T, tab)]) == 0
    assert (tmp_path / "o2.json").read_bytes() == pin.read_bytes()
