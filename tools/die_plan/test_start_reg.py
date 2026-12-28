"""START-REG-1 (KV-BRIDGE-PC 12-25): landing_ring_wreg.start_reg_buses = a falling-edge START flop in front of the WREG ring.  The bind
emits it, strap_ties and clock_landing_verify.strap_k count it (K + 2 in all), and entry and netlist must agree in both directions."""
import json
from types import SimpleNamespace as N

import pytest

import clock_landings as CL
import count_align_bind as CAB
import start_reg_rows as SRR
import type_split as TS
from clock_landing_verify import Verification
from clock_landings import Landings, LandingError, ring_write_reg
from test_clock_landings import B_BODY
from test_param_wrap_hard_ring import _hard, _signed_child
from test_count_straps import strap_vehicle


def _plan(sr=("y",), buses=("y",), fall=True, **kw):
    p, t = strap_vehicle()
    c = p["partition_types"]["B"].setdefault("clock", {})
    c["landing_ring_wreg"] = dict(buses=list(buses), dsrep=4, **kw)
    if sr is not None:
        c["landing_ring_wreg"]["start_reg_buses"] = list(sr)
    if fall:
        p.setdefault("clock", {})["ring_hold"] = dict(write_edge="fall")
    return p, t


def _k(p, t):
    return {i: v["values"]["strap_ca_k_y"] for i, v in CAB.strap_ties(t["count_aligned"], p)["instances"].items()
            if "strap_ca_k_y" in v["values"]}


def test_strap_is_one_above_the_wreg_strap():
    plain, wreg, both = _k(*strap_vehicle()), _k(*_plan(sr=None)), _k(*_plan())
    assert plain and all(wreg[i] == (plain[i] + 1) % 64 and both[i] == (plain[i] + 2) % 64 for i in plain)


def test_bind_emits_the_register_in_front_of_the_ring():
    a, b = Landings(*_plan(sr=None)).type_rtl("B", B_BODY), Landings(*_plan()).type_rtl("B", B_BODY)
    ff = ('    wire cland_ws_y;\n    (* keep = "true" *) ot_meso_wen_ff #(.NEG(1)) u_cland_ws_y (.clk(fclk_in_y), '
          '.d(cland_fstart_in_y), .q(cland_ws_y));\n')
    assert ff in b and ".t_rst_n(cland_ws_y)" in b and ".t_rst_n(cland_fstart_in_y)" not in b
    assert b.replace(ff, "").replace(".t_rst_n(cland_ws_y)", ".t_rst_n(cland_fstart_in_y)") == a


@pytest.mark.parametrize("sr", [["z"], ["y", "z"], ["y", "y"], [], ["y;"]])
def test_bad_lists_stop(sr):
    with pytest.raises(ValueError, match="start_reg_buses"):
        ring_write_reg(_plan(sr=sr)[0], "B", "y")


def test_freg_together_and_a_rising_ring_stop():
    with pytest.raises(ValueError, match="exclusive"):
        ring_write_reg(_plan(freg=True)[0], "B", "y")
    with pytest.raises(LandingError, match="WFALL"):
        Landings(*_plan(fall=False)).type_rtl("B", B_BODY)


def test_other_bus_is_untouched():
    r = ring_write_reg(_plan(sr=["y"], buses=["y", "z"])[0], "B", "z")
    assert r["depth"] == 1 and "start_reg" not in r


def _verify(entry, flop, neg=1, clk="clk_region_s", d_ok=True, ring_on_pin=False):
    v = object.__new__(Verification)
    w = dict(buses=["i"], dsrep=1, **({"start_reg_buses": ["i"]} if entry else {}))
    v.raw = dict(partition_types=dict(S={}, D=dict(clock=dict(landing_ring_wreg=w))))
    v.parts, v.region = dict(s=dict(type="S"), d=dict(type="D")), dict(s="s", d="d")
    v.errors, v.expected, v.checks = [], set(), 0
    ring = N(path="d.u_cland_i", module="ot_dp_clk_landing_cas", params={}, ports=dict(t_rst_n=["ws" if flop and not ring_on_pin else "start"]))
    f = N(path="d.u_cland_ws_i", module="ot_meso_wen_ff", params=dict(NEG=neg), ports=dict(clk=[clk], d=["start" if d_ok else "x"], q=["ws"]))
    v.byname = {c.path: c for c in ([ring, f] if flop else [ring])}
    v.term = lambda b: ("top", b, 0) if str(b).startswith("clk_") else ("net", b)
    v.output = lambda path, port, bit=0: ("net", v.byname[path].ports[port][bit])
    v.ring_start(ring, "s", "d", "i", ("net", "start"))
    return v


def test_verifier_accepts_only_agreement():
    assert _verify(True, True).errors == [] and _verify(False, False).errors == []
    assert "d.u_cland_ws_i" in _verify(True, True).expected
    assert any("missing infrastructure" in e for e in _verify(True, False).errors)
    assert any("one short" in e for e in _verify(False, True).errors)
    assert any("falling edge" in e for e in _verify(True, True, neg=0).errors)
    assert any("u_cland_ws_i.clk" in e for e in _verify(True, True, clk="clk_region_d").errors)
    assert any("u_cland_ws_i.d" in e for e in _verify(True, True, d_ok=False).errors)
    assert any("u_cland_i.t_rst_n" in e for e in _verify(True, True, ring_on_pin=True).errors)      # flop there, ring still on the pin


def test_verifier_and_bind_count_the_same_strap():
    for sr, want in ((None, 6), (["i"], 7)):
        w = dict(buses=["i"], dsrep=1, **({"start_reg_buses": sr} if sr else {}))
        v = object.__new__(Verification)
        v.raw = dict(partition_types=dict(S={}, D=dict(clock=dict(landing_ring_wreg=w))))
        v.parts = dict(s=dict(type="S"), d=dict(type="D"))
        assert v.strap_k(dict(dst="d"), dict(src=dict(part="s", bus="o"), dst=dict(part="d", bus="i")), dict(K=5)) == want


def test_built_block_against_the_entry(tmp_path):
    p = _plan(sr=["y"], buses=["y"])[0]
    p["partition_types"]["B"]["clock"]["landing_ring_wreg"] = dict(buses=["ft1_i", "ft10_i"], start_reg_buses=["ft1_i", "ft10_i"])
    rtl = "module dp_B (a);\n  ot_meso_wen_ff #(.NEG(1)) u_cland_ws_ft1_i (.clk(c));\n  ot_meso_wen_ff #(.NEG(1)) u_cland_ws_ft10_i (.clk(c));\nendmodule\n"
    gates = "DFFLQNx1_ASAP7_75t_R \\u_cland_ws_ft1_i.g_neg.q$_DFF_N_  (.CLK(c));\nDFFLQNx1_ASAP7_75t_R \\u_cland_ws_ft10_i/q_reg  (.CLK(c));\n"
    assert CL.start_reg_mismatch(p, "B", rtl) == [] and CL.start_reg_mismatch(p, "B", gates) == []
    assert "one too high" in CL.start_reg_mismatch(p, "B", rtl.replace("u_cland_ws_ft10_i", "u_other"))[0]
    del p["partition_types"]["B"]["clock"]["landing_ring_wreg"]["start_reg_buses"]
    assert len(CL.start_reg_mismatch(p, "B", gates)) == 2 and "one short" in CL.start_reg_mismatch(p, "B", gates)[0]
    pf, rf, of = tmp_path / "p.json", tmp_path / "b.sv", tmp_path / "o.json"
    pf.write_text(json.dumps(p)); rf.write_text(rtl)
    assert SRR.main(["check", str(pf), f"B={rf}"]) == 1
    assert SRR.main(["rows", str(pf), str(of), str(rf)]) == 0
    row = json.loads(of.read_text())["types"]["B"]
    assert row["start_reg_buses"] == ["ft1_i", "ft10_i"] and row["plan_buses_without_register"] == []
    p["partition_types"]["B"]["clock"]["landing_ring_wreg"]["start_reg_buses"] = row["start_reg_buses"]
    pf.write_text(json.dumps(p))
    assert SRR.main(["check", str(pf), f"B={rf}"]) == 0


def test_split_copy_keeps_only_its_buses():
    w = dict(buses=["a", "b", "c"], dsrep=8, start_reg_buses=["a", "b"])
    assert CL.ring_wreg_subset(w, ["b", "c"]) == dict(buses=["b", "c"], dsrep=8, start_reg_buses=["b"])
    assert CL.ring_wreg_subset(w, ["c"]) == dict(buses=["c"], dsrep=8) and w["start_reg_buses"] == ["a", "b"]


def test_type_split_gives_every_part_its_own_start_registers():
    ts = TS.TypeSplit.__new__(TS.TypeSplit)
    ts.tn, ts.n, ts.cut, ts.bus_piece = "t", 2, None, dict(a=0, b=1, c=1)
    ts.T = [dict(clock={}), dict(clock={})]
    ts._landing_contract = lambda lc: None
    ts._clock_rest(dict(landing_ring_wreg=dict(buses=["a", "b", "c"], dsrep=8, start_reg_buses=["a", "b"])))
    assert [t["clock"]["landing_ring_wreg"] for t in ts.T] == [dict(buses=["a"], dsrep=8, start_reg_buses=["a"]),
                                                               dict(buses=["b", "c"], dsrep=8, start_reg_buses=["b"])]


def test_hard_ring_is_refused():
    base, params = _signed_child()
    p, t = _plan(sr=None)
    p["partition_types"]["B"]["clock"]["landing_ring_wreg"].update(dsrep=1)
    params = dict(params, WFALL=1)
    _hard(p, base, params)
    assert ".WFALL(1)" in Landings(p, t).type_rtl("B", B_BODY)                                       # the hard ring itself binds
    p["partition_types"]["B"]["clock"]["landing_ring_wreg"]["start_reg_buses"] = ["y"]
    with pytest.raises(LandingError, match="needs a soft ring"):
        Landings(p, t).type_rtl("B", B_BODY)


def test_built_block_with_a_bus_name_that_does_not_end_in_i():
    p = _plan(sr=["ft1_i"], buses=["ft1_i", "i_u_ep_xo"])[0]
    rtl = "ot_meso_wen_ff #(.NEG(1)) u_cland_ws_ft1_i (.clk(c));\nDFFLQNx1_ASAP7_75t_R \\u_cland_ws_i_u_ep_xo/_0_  (.CLK(c));\n"
    assert CL.start_reg_mismatch(p, "B", rtl) == ["B.i_u_ep_xo: the block has u_cland_ws_i_u_ep_xo, but start_reg_buses does not name it (strap K one short)"]


def test_register_without_a_ring_is_unexpected_infrastructure():
    from test_clock_landing_verify import vehicle
    assert any("unexpected/unpriced infrastructure b.u_cland_ws_z" in e for e in vehicle("extra_start_reg")["errors"])
