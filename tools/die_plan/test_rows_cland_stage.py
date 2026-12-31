import copy, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_cland_stage as R   # noqa: E402
import rows_data_stage as D    # noqa: E402
import clock_landings as CL    # noqa: E402

T = "svc_t"
# (start, end, slack, data_delay, wire_delay) -- names as measured on the svc t4 placed db
TAB = [
    ("cland_fstart_in_attn_i2[0]", "u_bound.u_cland_attn_i2/u_ring.g_wreg.sl[3].ch[1].u_wen/q$_DFF_N_/D", -81.9, 300.0, 128.7),
    ("cland_fstart_in_attn_i2[0]", "u_bound.u_cland_attn_i2/u_ring.g_wreg.sl[3].ch[3].u_wen/q$_DFF_N_/D", -81.7, 300.0, 128.5),
    ("u_bound.u_cland_origin/s2$_SDFF_PN0_/QN", "u_bound.u_cland_rstart_tx/q$_SDFF_PN0_/D", -128.0, 890.0, 410.0),
    ("cland_fstart_in_vid_i0[0]", "u_bound.u_cland_vid_i0/u_ring.u_wen/q$_DFF_N_/D", -60.0, 300.0, 100.0),      # 2-bit ring: no FREG form
    ("u_bound.u_bin_i_x/q[1]$_DFF_P_/QN", "u_bound.u_sx.o[1]$_DFF_PN0_/D", -90.0, 400.0, 100.0),              # data leg: not ours
]


def plan(wreg=None):
    clk = {"landing_contract": {"pins": [{"name": "cland_rstart_out"}], "bands": {"attn_i2": {"width": 1882}, "vid_i0": {"width": 1}}}}
    if wreg:
        clk["landing_ring_wreg"] = wreg
    return {"partition_types": {T: {"clock": clk, "buses": [{"name": "attn_i2", "dir": "in", "width": 1882},
                                                          {"name": "vid_i0", "dir": "in", "width": 1}]}}}


def test_classify():
    assert R.classify(*TAB[0][:2]) == ("freg", "attn_i2")
    assert R.classify(*TAB[2][:2]) == ("tx", None)
    assert R.classify(*TAB[4][:2]) == ("other", None)


def test_freg_and_tx_rows_keep_stock_ring_cfg():
    raw = plan()
    before = CL.ring_write_reg(raw, T, "attn_i2")
    rep = R.apply(raw, {T: TAB})
    after = CL.ring_write_reg(raw, T, "attn_i2")
    assert after["freg"] and after["depth"] == 2
    drop = ("freg", "depth", "reach")
    assert {k: v for k, v in after.items() if k not in drop} == {k: v for k, v in before.items() if k not in drop}
    assert raw["partition_types"][T]["landing_relay_tx_stages"] >= 1
    r = rep["types"][T]
    assert r["counts"] == dict(freg=2, tx=1, other=1, unmapped=1)
    assert [u["key"] for u in r["unmapped"]] == ["vid_i0"]                      # the 2-bit ring has no FREG form
    assert CL.ring_write_reg(raw, T, "vid_i0") is None
    assert rep["freg"] == [dict(type=T, bus="attn_i2")]


def test_idempotent():
    raw = plan()
    R.apply(raw, {T: TAB})
    once = copy.deepcopy(raw)
    rep = R.apply(raw, {T: TAB})
    assert raw == once and rep["changed"] == []


def test_tx_refused_over_max():
    raw = plan()
    with pytest.raises(D.RowError, match="over 16"):
        R.apply(raw, {T: [("u_bound.u_cland_origin/s2/QN", "u_bound.u_cland_rstart_tx/q/D", -400.0, 600.0, 6000.0)]}, max_stages=40)


def test_no_failing_cland_leg_is_noop():
    raw = plan(); ref = copy.deepcopy(raw)
    rep = R.apply(raw, {T: [TAB[4]]})
    assert raw == ref and rep["changed"] == []


def test_sidecar_patch():
    p = {"partitions": [{"name": "a", "type": T}, {"name": "b", "type": "o"}],
         "ports": [{"id": "p1", "src": {"part": "b", "bus": "y"}, "dst": {"part": "a", "bus": "attn_i2"}},
                   {"id": "p2", "src": {"part": "b", "bus": "y"}, "dst": {"part": "a", "bus": "vid_i0"}}]}
    side = {"count_aligned": {"rows": [{"port": "p1", "lat_cycles": 7, "rx_lat_counts": 4}, {"port": "p2", "lat_cycles": 3}]}}
    got = R.patch_sidecar(side, p, [dict(type=T, bus="attn_i2")])
    assert got == ["p1"]
    assert side["count_aligned"]["rows"][0] == {"port": "p1", "lat_cycles": 8, "rx_lat_counts": 5, "freg": 1}
    assert side["count_aligned"]["rows"][1] == {"port": "p2", "lat_cycles": 3}
    assert R.patch_sidecar(side, p, [dict(type=T, bus="attn_i2")]) == []        # idempotent


def test_sidecar_bind_form():
    p = {"partitions": [{"name": "a", "type": T}, {"name": "b", "type": "o"}],
         "ports": [{"id": "p1", "src": {"part": "b", "bus": "y"}, "dst": {"part": "a", "bus": "attn_i2"}}]}
    side = {"count_aligned": {"ports": {"p1": {"K": 5, "depth": 4, "sched_lat": 7, "tree": False}, "p2": {"sched_lat": 3}},
                              "ring_cycles": {"p1": 7, "p2": 3}}}
    assert R.patch_sidecar(side, p, [dict(type=T, bus="attn_i2")]) == ["p1"]
    ca = side["count_aligned"]
    assert ca["ports"]["p1"] == {"K": 5, "depth": 4, "sched_lat": 8, "tree": False, "freg": 1}
    assert ca["ports"]["p2"] == {"sched_lat": 3} and ca["ring_cycles"] == {"p1": 8, "p2": 3}
    assert R.patch_sidecar(side, p, [dict(type=T, bus="attn_i2")]) == []
