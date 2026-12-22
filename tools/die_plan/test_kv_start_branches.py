"""kv_start_corridor_event start --branches (DEFER-COVERED 12-22, lane a3 on P16): the full start step re-derives EVERY START branch
and refused on writer branches nobody moved; --branches re-derives only the named ones, same router and legality, the rest
byte-identical.  The macro-aware router is stubbed (an L path; one writer branch has no legal corridor, as on P16)."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_start_corridor_event as K  # noqa: E402
import reset_tree as RT  # noqa: E402


def stage(x, y):
    return {"xy_um": [x, y], "raw_reset": "rr_t0"}


def type_rec(reader_depth=2, rb_band=(290.0, 190.0, 310.0, 210.0)):
    pins = [{"name": "cland_tstart_in", "xy_um": [100.0, 0.0]}, {"name": "cland_fstart_in_rb", "xy_um": [0.0, 200.0]},
            {"name": "cland_fstart_in_rx", "xy_um": [0.0, 600.0]}, {"name": "cland_fstart_out_wbad", "xy_um": [990.0, 990.0]}]
    return {"outline_um": [1000.0, 1000.0], "hard_cores": [],
            "clock": {"landing_contract": {"pins": pins, "bands": {"rb": {"rect_um": list(rb_band)},
                                                                   "rx": {"rect_um": [90.0, 590.0, 110.0, 610.0]}}},
                      "landing_reader_start": {"depth": reader_depth, "origin_rect_um": [91.36, 6.48, 108.64, 19.44],
                                               "branches": {"rb": {"stages": [stage(100.0, 60.0), stage(200.0, 120.0)]},
                                                            "rx": {"stages": [stage(100.0, 200.0), stage(100.0, 400.0)]}}},
                      "landing_writer_start": {"depth": 1, "branches": {"wbad": {"stages": [stage(500.0, 500.0)]}}}}}


@pytest.fixture
def stub_router(monkeypatch):
    def route(o, tgt, obs, W, H):
        if tgt[0] > 900:
            raise ValueError("START endpoint inside keepout or outside outline")
        return [list(o), [tgt[0], o[1]], list(tgt)]
    monkeypatch.setattr(K, "_route", route)
    monkeypatch.setattr(K, "corridor_obstacles", lambda t, margin, min_um: [])
    monkeypatch.setattr(K, "legal_target", lambda tgt, obs, W, H: (tgt, False))
    monkeypatch.setattr(RT, "consumer_taps", lambda P, tn: [("t0", 100.0, 100.0)])


def test_full_start_refuses_on_an_unmoved_writer_branch(stub_router):
    with pytest.raises(SystemExit, match="no legal corridor.*wbad"):
        K.start_type(None, "T", type_rec(), 4.32, 10.8)


def test_branches_rederives_only_the_named_branch(stub_router):
    t = type_rec()
    before = copy.deepcopy(t)
    rep = K.start_type(None, "T", t, 4.32, 10.8, only={("landing_reader_start", "rb")})
    ck, ck0 = t["clock"], before["clock"]
    assert rep["landing_reader_start"]["only"] == ["rb"]
    assert ck["landing_reader_start"]["branches"]["rb"] != ck0["landing_reader_start"]["branches"]["rb"]   # re-derived
    assert len(ck["landing_reader_start"]["branches"]["rb"]["stages"]) == 2                               # depth kept
    assert ck["landing_reader_start"]["branches"]["rx"] == ck0["landing_reader_start"]["branches"]["rx"]   # untouched
    assert ck["landing_writer_start"] == ck0["landing_writer_start"]                                       # never routed
    assert {k: v for k, v in ck["landing_reader_start"].items() if k != "branches"} == \
        {k: v for k, v in ck0["landing_reader_start"].items() if k != "branches"}


def test_branches_refuses_a_group_depth_change(stub_router):
    far = (690.0, 690.0, 710.0, 710.0)                                 # a ~1.3 mm corridor needs more stages than depth 1
    with pytest.raises(SystemExit, match=r"group depth 1 -> \d"):
        K.start_type(None, "T", type_rec(reader_depth=1, rb_band=far), 4.32, 10.8, only={("landing_reader_start", "rb")})


def test_branches_keeps_the_legality_rule(stub_router):
    with pytest.raises(SystemExit, match="no legal corridor.*wbad"):
        K.start_type(None, "T", type_rec(), 4.32, 10.8, only={("landing_writer_start", "wbad")})


def test_branches_refuses_an_unknown_bus_and_a_bad_spec(stub_router, tmp_path):
    with pytest.raises(SystemExit, match="no such START bus"):
        K.start_type(None, "T", type_rec(), 4.32, 10.8, only={("landing_reader_start", "nope")})
    with pytest.raises(SystemExit, match="<landing_reader_start|landing_writer_start>"):
        K.main(["start", "a.json", "b.json", "r.json", "--branches", "reader.rb"])
    with pytest.raises(SystemExit, match="start step only"):
        K.main(["raw", "a.json", "b.json", "r.json", "--branches", "landing_reader_start.rb"])


def test_e5_a_named_writer_branch_that_no_longer_needs_a_chain_refuses(stub_router):
    """--branches never drops a branch the way the full step would: a short writer corridor (<= need_um) refuses"""
    t = type_rec()
    t["clock"]["landing_contract"]["pins"].append({"name": "cland_fstart_out_wshort", "xy_um": [150.0, 50.0]})
    t["clock"]["landing_writer_start"]["branches"]["wshort"] = {"stages": [stage(120.0, 30.0)]}
    with pytest.raises(SystemExit, match="no longer needs a writer START chain"):
        K.start_type(None, "T", t, 4.32, 10.8, only={("landing_writer_start", "wshort")})
