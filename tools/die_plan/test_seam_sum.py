"""clock.seam_sum: one time per seam for both sides (seam_sum.py)."""
import copy
import re
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402
import landing_contract as LC  # noqa: E402
import seam_sum as S  # noqa: E402

T = 833.0
CFG = {"ft_ps": 480.0, "bus_ps": 333.0, "pin_lead_ps": {}, "built": {}}
#   up   --bus-->  leaf.ft0_i      ordinary bus into a plain slot input (t9 -> t62)
#   leaf --ft0_o--> up2.dn_i       slot output into an ordinary bus, 40 um apart
#   up   --bus2--> up2.b_i         ordinary bus to ordinary bus
#   leaf --ft1_o--> land.ft0_i     lands on a forwarded clock


def _plan(cfg=CFG, gap=40.0, window=0.0):
    slot = lambda n: {"name": n}
    types = {"up": {"buses": [{"name": "o", "dir": "out", "width": 8}, {"name": "bus2", "dir": "out", "width": 1}]},
             "leaf": {"ft_slots": [slot("ft0"), slot("ft1")]},
             "up2": {"buses": [{"name": "dn_i", "dir": "in", "width": 8}, {"name": "b_i", "dir": "in", "width": 1}]},
             "land": {"ft_slots": [slot("ft0")]}}
    parts = {n: {"type": t} for n, t in (("pu", "up"), ("pl", "leaf"), ("p2", "up2"), ("pr", "land"))}
    rect = {"pu": (0, 0, 100, 100), "pl": (100, 0, 200, 100), "p2": (0, 100, 200 + gap, 200), "pr": (200 + gap, 0, 300, 100)}
    rect["p2"] = (0, 100 + gap, 200, 200 + gap)
    rect["p2b"] = None
    e = lambda p, b: {"part": p, "bus": b}
    ports = {"x0": {"src": e("pu", "o"), "dst": e("pl", "ft0_i")}, "x1": {"src": e("pl", "ft0_o"), "dst": e("p2", "dn_i")},
             "x2": {"src": e("pu", "bus2"), "dst": e("p2", "b_i")}, "x3": {"src": e("pl", "ft1_o"), "dst": e("pr", "ft0_i")}}
    clock = {"ft_hop_in_share": 0.16, "plain_seam_split": {"rx_in_max_ps": 480.0, "rx_in_raw_max_ps": 580.0},
             "tap_window": {"window_ps": 100.0, "related_pair_ps": 100.0, "per_type_ps": {}}, "seam_hold": {"sender_ps": 0.0, "seam_ps": 40.0}}
    if cfg:
        clock["seam_sum"] = copy.deepcopy(cfg)
    return SimpleNamespace(die={"period_ps": T}, clock=clock, types=types, parts=parts, ports=ports, rect=rect.get)


@pytest.fixture(autouse=True)
def _simple(monkeypatch):
    monkeypatch.setattr(LC, "ring_input_ports", lambda P, tn: [("fclk_in_ft0_i", ["ft0_i[*]"])] if tn == "land" else [])
    monkeypatch.setattr(G, "tap_window_io_shift", lambda P, tn=None: (-100.0, 100.0))
    monkeypatch.setattr(G, "hold_out_min_sdc_ps", lambda P, tn=None: 0.0)
    monkeypatch.setattr(G, "insertion_binding", lambda P, tn: {"tt": 450.0, "ff": 364.5})
    monkeypatch.delenv("OT_BIND_TRIAL", raising=False)
    monkeypatch.delenv(S.WARN_ENV, raising=False)
    monkeypatch.delenv(S.IN_BITS, raising=False)
    monkeypatch.delenv(S.LEAD_FIX, raising=False)
    monkeypatch.setattr(S.cbc_rules, "REACH_UM_PER_HOP", 300.0)                # tools/conftest.py sets another reach for the whole suite
    monkeypatch.setenv("OT_FT_IN_BUDGET", "fixed")


def _with(built, **kw):
    """the tests write times after the planned virtual clock (450 TT / 364.5 FF); the table counts from the clock pin"""
    built = copy.deepcopy(built)
    for row in built.values():
        for side in ("in", "out"):
            for v in row.get(side, {}).values():
                row["zero"] = "clock pin"
                v["max"] += 450.0
                if "min" in v:
                    v["min"] += 364.5
    return _plan(dict(CFG, built=built, pin_lead_ps={t: {"tt": 450.0, "ff": 364.5} for t in built if t != "nope"}, **kw))


def _gaps(P):
    return {r[0]: r[7] for r in S.pairs(P)}


def test_without_the_key_nothing_is_written_and_the_hole_is_seen():
    P = _plan(None)
    assert S.limits(P, "up") == {} and S.sdc_lines(P, "up") == "" and S.check_sdc(P, "up", "") == []
    g = _gaps(P)
    assert g["x0"] == pytest.approx(666.4 - 480.0) and "x3" not in g          # t9 -> t62: 186 ps too late, and every kit passes
    assert g["x2"] > 500


def test_both_new_share_one_time_and_the_wire_is_in_the_sum():
    P = _plan()
    up, leaf, up2 = (S.limits(P, t) for t in ("up", "leaf", "up2"))
    assert up["out"]["o"]["max"] == 480.0 == leaf["in"]["ft0_i"]["max"]
    assert up2["in"]["dn_i"]["max"] == 333.0 and leaf["out"]["ft0_o"]["max"] == 333.0 - 0.65 * 40
    assert up["out"]["bus2"]["max"] == 333.0 - 0.65 * 40
    assert "ft1_o" not in leaf["out"] and S.limits(P, "land") == {"in": {}, "out": {}}
    assert all(g <= 0.0 for g in _gaps(P).values()) and S.unchecked(P) == []


def test_a_new_sender_is_never_looser_than_today():
    P = _plan(dict(CFG, bus_ps=700.0), gap=0.0)
    assert S.limits(P, "up")["out"]["bus2"]["max"] == pytest.approx(0.8 * T) and S.limits(P, "up2")["in"]["b_i"]["max"] == 700.0


def test_finished_receiver_limits_the_new_sender():
    P = _with({"leaf": {"in": {"ft0_i": {"max": 395.0, "min": -30.0}}, "out": {"ft0_o": {"max": 200.0}}}})
    r = S.limits(P, "up")["out"]["o"]
    assert (r["max"], r["min"]) == (395.0, -30.0) and S.limits(P, "leaf") == {}
    txt = S.sdc_lines(P, "up")
    assert "set_output_delay -max %.4f -clock vclk [get_ports {o[*]}]" % G.t_lib(T - 395.0) in txt
    assert "set_output_delay -min 0.0000" in txt or "set_output_delay -min %.4f" % G.t_lib(0.0) in txt      # never looser than today
    assert "NOT CHECKED" not in txt


def test_finished_sender_sets_the_new_receivers_input_delay_both_ways():
    P = _with({"up": {"out": {"o": {"max": 170.0, "min": 12.0}, "bus2": {"max": 150.0}}}})
    r = S.limits(P, "leaf")["in"]["ft0_i"]
    assert (r["max"], r["min"]) == (170.0, 12.0)
    txt = S.sdc_lines(P, "leaf")
    assert "set_input_delay -max %.4f -clock vclk [get_ports {ft0_i[*]}]" % G.t_lib(170.0) in txt
    assert "set_input_delay -min %.4f -clock vclk [get_ports {ft0_i[*]}]" % G.t_lib(12.0) in txt
    assert S.limits(P, "up2")["in"]["b_i"] == dict(max=150.0 + 26.0, min=None, src={"built"}, err=[])


def test_a_finished_side_without_a_value_counts_with_todays_limit_and_is_named():
    P = _with({"leaf": {}})
    assert S.limits(P, "up")["out"]["o"]["max"] == 480.0
    assert ("leaf", "in", "ft0_i", "x0") in S.unchecked(P) and ("leaf", "out", "ft0_o", "x1") in S.unchecked(P)
    assert "# seam_sum NOT CHECKED: leaf in ft0_i\n" in S.sdc_lines(P, "up") and "1 port(s) of finished neighbours" in S.sdc_lines(P, "up")


def test_the_strictest_receiver_and_the_latest_sender_decide():
    P = _with({"leaf": {"in": {"ft0_i": {"max": 395.0, "min": -30.0}}}})
    P.parts["pl2"], P.types["leaf2"] = {"type": "leaf2"}, {"ft_slots": [{"name": "ft0"}]}
    P.clock["seam_sum"]["pin_lead_ps"]["leaf2"] = {"tt": 450.0, "ff": 364.5}
    P.clock["seam_sum"]["built"]["leaf2"] = {"zero": "clock pin", "in": {"ft0_i": {"max": 750.0, "min": 354.5}}}
    real = P.rect
    P.rect = lambda n: real(n) or (100, 0, 200, 100)
    P.ports["x9"] = {"src": {"part": "pu", "bus": "o"}, "dst": {"part": "pl2", "bus": "ft0_i"}}
    r = S.limits(P, "up")["out"]["o"]
    assert (r["max"], r["min"], r["by"][1]) == (300.0, -10.0, "leaf2")
    P = _with({"up": {"out": {"o": {"max": 170.0, "min": 12.0}}}, "u3": {"out": {"o": {"max": 260.0, "min": -5.0}}}})
    P.parts["p3"], P.types["u3"] = {"type": "u3"}, {"buses": [{"name": "o", "dir": "out", "width": 8}]}
    P.rect = lambda n: real(n) or (100, 0, 200, 100)
    P.ports["x9"] = {"src": {"part": "p3", "bus": "o"}, "dst": {"part": "pl", "bus": "ft0_i"}}
    r = S.limits(P, "leaf")["in"]["ft0_i"]
    assert (r["max"], r["min"]) == (260.0, -5.0)
    P.ports = dict(reversed(P.ports.items()))
    del P._seam_sum_rx, P._seam_sum_index, P._seam_sum_seams
    r = S.limits(P, "leaf")["in"]["ft0_i"]
    assert (r["max"], r["min"]) == (260.0, -5.0)                          # in either order of the ports
    del P.clock["seam_sum"]["built"]["u3"]["out"]["o"]["min"], P._seam_sum_rx
    assert S.limits(P, "leaf")["in"]["ft0_i"]["min"] is None              # one sender without an earliest arrival: today's value stays


INS = {"leaf": {"tt": 300.0, "ff": 240.0}}
FAST = {"up": {"zero": "clock pin", "planned_insertion_ps": {"tt": 450.0, "ff": 364.5}, "measured_clock_ps": {"tt": 199.0, "ff": 160.0},
               "out": {"o": {"max": 380.0, "min": 310.0}}}}
SLOW = {"leaf": {"zero": "clock pin", "planned_insertion_ps": {"tt": 400.0, "ff": 320.0}, "in": {"ft0_i": {"max": 700.0, "min": 330.0}}}}


@pytest.fixture
def ins(monkeypatch):
    monkeypatch.setattr(G, "insertion_binding", lambda P, tn: INS.get(tn, {"tt": 450.0, "ff": 364.5}))


@pytest.mark.parametrize("lead", [{"tt": 450.0, "ff": 364.5}, {"tt": 199.0, "ff": 152.0}])
def test_a_finished_sender_counts_from_its_clock_pin_and_the_trees_lead(ins, lead):
    """time after the finished block's clock pin -> after the common register time: minus the lead of the die tree, whatever the new block's insertion is"""
    P = _plan(dict(CFG, pin_lead_ps={"up": lead}, built=FAST))
    r = S.limits(P, "leaf")["in"]["ft0_i"]
    assert (r["max"], r["min"]) == (380.0 - lead["tt"], 310.0 - lead["ff"]) and _gaps(P)["x0"] == 0.0


def test_a_finished_receiver_and_a_new_block_with_its_own_lead(ins):
    P = _plan(dict(CFG, pin_lead_ps={"leaf": {"tt": 280.0, "ff": 230.0}}, built=SLOW))
    r = S.limits(P, "up")["out"]["o"]
    assert (r["max"], r["min"]) == (700.0 - 280.0, 330.0 - 230.0) and _gaps(P)["x0"] == 0.0
    P.clock["seam_sum"]["pin_lead_ps"]["up"] = {"tt": 400.0, "ff": 350.0}       # the tree reaches the new block 50 / 14.5 ps later than its planned insertion asks
    del P._seam_sum_tx
    r = S.limits(P, "up")["out"]["o"]
    assert (r["max"], r["min"]) == (420.0 - 50.0, 100.0 - 14.5) and _gaps(P)["x0"] == 0.0


def test_new_blocks_with_different_planned_insertions_share_the_common_time(ins):
    P = _plan()
    assert S.limits(P, "up")["out"]["o"]["max"] == 480.0 == S.limits(P, "leaf")["in"]["ft0_i"]["max"] and _gaps(P)["x0"] == 0.0
    P = _plan(dict(CFG, pin_lead_ps={"leaf": {"tt": 350.0, "ff": 280.0}}))      # the tree reaches the new receiver 50 ps early: its registers switch early, the sender follows
    assert S.limits(P, "up")["out"]["o"]["max"] == 430.0 and _gaps(P)["x0"] == 0.0


def test_the_trees_ratio_sets_the_ff_lead_of_blocks_without_an_entry(ins):
    P = _plan(dict(CFG, lead_ff_per_tt=0.766, pin_lead_ps={"up": {"tt": 199.0, "ff": 152.0}}, built=FAST))
    r = S.limits(P, "leaf")["in"]["ft0_i"]
    assert r["max"] == 380.0 - 199.0 and r["min"] == pytest.approx(310.0 - 152.0 + 0.766 * 300.0 - 240.0)


def test_a_finished_neighbour_without_a_lead_stops_a_counting_kit(monkeypatch):
    P = _with({"leaf": {"in": {"ft0_i": {"max": 395.0}}, "out": {"ft0_o": {"max": 200.0}}}})
    P.clock["seam_sum"]["pin_lead_ps"] = {}
    for tn in ("up", "up2"):
        with pytest.raises(ValueError, match=tn + ": NOT CHECKED, clock.seam_sum.pin_lead_ps .* leaf"):
            S.limits(P, tn)
    assert S.limits(P, "leaf") == {} and S.missing_lead(P) == ["leaf"]
    monkeypatch.setenv("OT_BIND_TRIAL", "1")
    assert S.limits(P, "up")["out"]["o"]["max"] == 395.0
    assert "# seam_sum NOT CHECKED: leaf pin_lead_ps, its planned insertion is assumed\n" in S.sdc_lines(P, "up")
    P.clock["seam_sum"]["built"].update({t: {} for t in ("up", "up2")})
    assert S.missing_lead(P) == []                                            # both sides finished: only listed


def test_a_missing_value_is_moved_with_the_finished_blocks_own_insertion():
    P = _plan(dict(CFG, pin_lead_ps={"leaf": {"tt": 430.0, "ff": 350.0}}, built={"leaf": {"planned_insertion_ps": {"tt": 400.0, "ff": 320.0}}}))
    assert S.limits(P, "up")["out"]["o"]["max"] == 480.0 + 400.0 - 430.0 and _gaps(P)["x0"] == 0.0


def test_times_without_the_zero_point_are_refused():
    P = _plan(dict(CFG, pin_lead_ps={"leaf": {"tt": 1.0, "ff": 1.0}}, built={"leaf": {"in": {"ft0_i": {"max": 700.0}}}}))
    with pytest.raises(ValueError, match='leaf: field zero must say "clock pin"'):
        S.limits(P, "up")


def test_an_impossible_seam_stops_with_its_name():
    P = _with({"leaf": {"in": {"ft0_i": {"max": 67.6}}}})
    with pytest.raises(ValueError, match=r"seam x0: up o would have 67\.6 ps .* because leaf ft0_i .*its built value"):
        S.limits(P, "up")
    P = _with({"up": {"out": {"o": {"max": 760.0}}}})
    with pytest.raises(ValueError, match="too late for a register"):
        S.limits(P, "leaf")


def test_a_long_seam_needs_its_own_wire_value():
    P = _plan(gap=341.0)
    with pytest.raises(ValueError, match=r"seam x1: 341\.0 um .*wire_ps"):
        S.limits(P, "leaf")
    assert S.limits(P, "land") == {"in": {}, "out": {}}                       # a type without a long seam is not held up
    assert len(S.pairs(P)) == 3
    P = _plan(dict(CFG, wire_ps={"x1": 150.0, "x2": 90.0}), gap=341.0)
    assert S.limits(P, "leaf")["out"]["ft0_o"]["max"] == 183.0 and S.limits(P, "up")["out"]["bus2"]["max"] == 243.0


@pytest.mark.parametrize("built, text", [({"nope": {}}, "nope"), ({"leaf": {"in": {"ft7_i": {"max": 1.0}}}}, "leaf in ft7_i"),
                                         ({"leaf": {"out": {"ft0_i": {"max": 1.0}}}}, "leaf out ft0_i"),
                                         ({"leaf": {"in": {"ft0_i": {"max": 1.0, "min": 500.0}}}}, "min 864.5 > max 451")])
def test_wrong_names_in_the_table_stop(built, text):
    with pytest.raises(ValueError, match=re.escape(text)):
        S.limits(_with(built), "up")


def test_a_measured_port_on_a_forwarded_clock_is_named_and_not_used():
    P = _with({"leaf": {"in": {"ft0_i": {"max": 395.0}}, "out": {"ft0_o": {"max": 200.0}, "ft1_o": {"max": 9999.0}}}})
    assert S.limits(P, "up")["out"]["o"]["max"] == 395.0 and S.limits(P, "land") == {"in": {}, "out": {}}
    assert S.off_clock(P) == [("leaf", "out", "ft1_o")] and S.unchecked(P) == []


def test_a_wire_value_for_an_unknown_seam_stops():
    with pytest.raises(ValueError, match="wire_ps x77"):
        S.limits(_plan(dict(CFG, wire_ps={"x77": 1.0})), "up")


def test_the_finished_text_is_checked_against_the_table():
    P = _plan()
    base = "set_input_delay -max 0.1 -clock vclk $non_clk_in\nset_output_delay -max 0.1 -clock vclk [all_outputs]\n"
    good = base + S.sdc_lines(P, "leaf")
    assert S.check_sdc(P, "leaf", good) == []
    late = "set_input_delay -max %.4f -clock vclk [get_ports {ft0_i[*]}]\n" % G.t_lib(300.0)      # a later line takes the port back
    assert ["leaf ft0_i" in x for x in S.check_sdc(P, "leaf", good + late)] == [True]
    out = "set_output_delay -max %.4f -clock vclk [get_ports {ft0_o[*]}]\n" % G.t_lib(133.0)
    assert "ft0_o" in S.check_sdc(P, "leaf", good + out)[0]
    same = "set_input_delay -max %.4f -clock fclk [get_ports {ft0_i[*]}]\n" % G.t_lib(480.0)
    assert "on fclk" in S.check_sdc(P, "leaf", good + same)[0]              # the right number against another clock is no seam time
    assert len(S.check_sdc(P, "leaf", base)) == 2 and len(S.check_sdc(P, "leaf", "")) == 2


def test_schema_takes_the_key_and_refuses_an_unknown_field():
    import schema
    prop = schema.SCHEMA["properties"]["clock"]["properties"]["seam_sum"]
    def errs(v):
        e = []
        schema._check(v, prop, "$", e)
        return e
    good = dict(CFG, lead_ff_per_tt=0.766, built={"t": {"in": {"a": {"max": 1.0, "min": -2.0}}}, "u": {}}, wire_ps={"x": 3.0})
    assert errs(good) == []
    for bad in (dict(good, wire=1), dict(good, bus_ps=0), {k: v for k, v in good.items() if k != "pin_lead_ps"}, {k: v for k, v in good.items() if k != "lead_ff_per_tt"}, dict(good, pin_lead_ps={"t": {"tt": 1.0}}), dict(good, built={"t": {"in": {"a": {"min": 1.0}}}}), dict(good, built={"t": {"side": {}}}), dict(good, built={"t": {"zero": "vclk"}}), {"built": {}}):
        assert errs(bad), bad


def test_only_the_neighbourhood_of_the_asked_type_is_worked_out(monkeypatch):
    """a finished type without a value costs its whole tap grid: never for a kit that has no seam with it"""
    P = _with({"up2": {}}, floor_ps=10.0)
    asked, real = [], S.legacy_ps
    monkeypatch.setattr(S, "legacy_ps", lambda P, tn, port, side: asked.append((tn, port)) or real(P, tn, port, side))
    S.limits(P, "land")
    assert asked == []
    S.limits(P, "leaf")
    assert ("up2", "dn_i") in asked and ("up2", "b_i") not in asked


def _short():
    """up -> up2 with a clock lead 330 ps smaller than its neighbour's: 333 - 330 = 3 ps, less the 40 um wire"""
    return _plan(dict(CFG, pin_lead_ps={"up": {"tt": 120.0, "ff": 90.0}}))


BASE = "set_input_delay -max 0.1 -clock vclk $non_clk_in\nset_output_delay -max 0.1 -clock vclk [all_outputs]\n"


def test_a_short_seam_warns_only_at_the_named_port(monkeypatch, capsys):
    P = _short()
    with pytest.raises(ValueError, match="at least 100"):
        S.limits(P, "up")
    monkeypatch.setenv(S.WARN_ENV, "up:bus2,up:o")
    try:
        lim = S.limits(P, "up")["out"]
    except ValueError as e:                                  # o has room: naming it must stop
        assert "nothing to warn about" in str(e)
        monkeypatch.setenv(S.WARN_ENV, "up:bus2")
        lim = S.limits(P, "up")["out"]
    real = lim["bus2"]["max"]
    assert real < 100.0 and lim["bus2"]["warn"]
    text = S.sdc_lines(P, "up")
    assert "# seam_sum WARN up bus2 %.1f ps, short by %.1f ps" % (real, 100.0 - real) in text and "seam_sum WARN" in capsys.readouterr().err
    assert "-max %.4f -clock vclk [get_ports {bus2}]" % G.t_lib(round(T - real, 4)) in text      # the calculated time, not the floor
    assert S.check_sdc(P, "up", BASE + text) == []


@pytest.mark.parametrize("entry", ["leaf:bus2", "up:dn_i", "up2:bus2"])
def test_another_name_does_not_open_the_seam(monkeypatch, entry):
    monkeypatch.setenv(S.WARN_ENV, entry)
    with pytest.raises(ValueError):
        S.limits(_short(), "up")


@pytest.mark.parametrize("entry", ["up", "up:", ":bus2", "up:*", "up:a:b", "up:bus2[0]"])
def test_a_malformed_entry_stops(monkeypatch, entry):
    monkeypatch.setenv(S.WARN_ENV, entry)
    with pytest.raises(ValueError, match="is not TYPE:PORT"):
        S.limits(_plan(), "up")


def test_an_entry_without_a_reason_stops(monkeypatch):
    monkeypatch.setenv(S.WARN_ENV, "up:o")
    with pytest.raises(ValueError, match="nothing to warn about"):
        S.limits(_plan(), "up")
    monkeypatch.setenv(S.WARN_ENV, "up2:dn_i")               # another type's entry is not judged in this kit
    assert "warn" not in S.limits(_plan(), "up")["out"]["o"]


def test_a_long_seam_warns_with_the_price_of_its_full_length(monkeypatch):
    P = _plan(gap=350.0)
    with pytest.raises(ValueError, match="more than one hop"):
        S.limits(P, "leaf")
    monkeypatch.setenv(S.WARN_ENV, "leaf:ft0_o")
    r = S.limits(P, "leaf")["out"]["ft0_o"]
    assert r["warn"] and S._wire(P, "x1")[0] == pytest.approx(350.0 * S.cbc_rules.SEAM_PS_PER_UM)
    assert "350.0 um" in S.sdc_lines(P, "leaf")


def test_a_missing_lead_stops_with_the_switch_too(monkeypatch):
    P = _with({"leaf": {"in": {"ft0_i": {"max": 395.0}}}})
    P.clock["seam_sum"]["pin_lead_ps"] = {}
    monkeypatch.setenv(S.WARN_ENV, "up:o")
    with pytest.raises(ValueError, match="pin_lead_ps"):
        S.limits(P, "up")


@pytest.mark.parametrize("named, other", [("bus2", "o"), ("o", "bus2")])
def test_naming_one_short_port_leaves_the_other_stopping(monkeypatch, named, other):
    P = _plan(dict(CFG, pin_lead_ps={"up": {"tt": 60.0, "ff": 45.0}}))
    monkeypatch.setenv(S.WARN_ENV, f"up:{named}")
    with pytest.raises(ValueError, match=rf"up {other} would have .*at least 100"):
        S.limits(P, "up")
    monkeypatch.setenv(S.WARN_ENV, "up:o,up:bus2")           # both are short: with both named the kit goes on
    out = S.limits(P, "up")["out"]
    assert all(out[p]["max"] < 100.0 and len(out[p]["warn"]) == 1 for p in ("o", "bus2"))


@pytest.mark.parametrize("named, other", [("dn_i", "x2"), ("b_i", "x1")])
def test_naming_one_long_seam_leaves_the_other_stopping(monkeypatch, named, other):
    P = _plan(gap=350.0)
    monkeypatch.setenv(S.WARN_ENV, f"up2:{named}")
    with pytest.raises(ValueError, match=rf"{other}\b.*more than one hop"):
        S.limits(P, "up2")
    monkeypatch.setenv(S.WARN_ENV, "up2:dn_i,up2:b_i")
    assert all(r["warn"] for r in S.limits(P, "up2")["in"].values())


def test_the_full_length_uses_the_plans_own_rate():
    assert S._wire(_plan(dict(CFG, wire_ps_per_um=0.4), gap=350.0), "x1")[0] == pytest.approx(140.0)


def test_a_warning_does_not_stay_after_the_switch_is_gone(monkeypatch):
    P = _short()
    monkeypatch.setenv(S.WARN_ENV, "up:bus2")
    assert S.limits(P, "up")["out"]["bus2"]["warn"] == S.limits(P, "up")["out"]["bus2"]["warn"]
    monkeypatch.delenv(S.WARN_ENV)
    with pytest.raises(ValueError, match="at least 100"):
        S.limits(P, "up")
    assert all("warn" not in r for side in S.limits(P, "leaf").values() for r in side.values())


# ---------------------------------------------------------------------------------- OT_SEAM_LEAD_FIX (DIE-S81 12-26)
FIXCFG = dict(CFG, lead_ff_per_tt=0.766, pin_lead_ps={"up": {"tt": 250.0, "ff": 191.5}, "leaf": {"tt": 450.0, "ff": 344.7}, "up2": {"tt": 450.0, "ff": 344.7}, "land": {"tt": 322.0, "ff": 246.7}}, built={"land": {}})
FIXDOC = {"format": "seam-lead-fix-1", "pin_lead_ps": {"up": {"tt": 450.0, "ff": 344.7}}}


def _fix(tmp_path, monkeypatch, plan_sha="a" * 64, sha=None, **kw):
    import hashlib
    import json
    import kit_istations
    monkeypatch.setattr(kit_istations, "PLAN_SHA256", "a" * 64)
    f = tmp_path / "fix.json"
    f.write_text(json.dumps({**FIXDOC, "base_plan_sha256": plan_sha, **kw}))
    monkeypatch.setenv("OT_SEAM_LEAD_FIX", f"{f}:{sha or hashlib.sha256(f.read_bytes()).hexdigest()}")
    P = _plan(FIXCFG)
    for t in P.types:
        P.types[t]["clock"] = {"insertion_ps": 450.0}
    return P


def test_lead_fix_reaches_the_type_and_its_neighbour(tmp_path, monkeypatch):
    """the sender's own limit rises by the 200 ps its row went up; as a receiver's neighbour the same file decides"""
    P = _fix(tmp_path, monkeypatch)
    fixed, line = S.limits(P, "up")["out"]["o"]["max"], S.sdc_lines(P, "up")
    monkeypatch.delenv("OT_SEAM_LEAD_FIX")
    Q = _plan(FIXCFG)
    before = S.limits(Q, "up")["out"]["o"]["max"]
    assert fixed - before == pytest.approx(200.0) and fixed == pytest.approx(S.limits(P2(), "up")["out"]["o"]["max"])
    assert "OT_SEAM_LEAD_FIX" in line and "up 250.0/191.5 -> 450/344.7" in line and "OT_SEAM_LEAD_FIX" not in S.sdc_lines(Q, "up")
    assert Q.clock["seam_sum"] == P.clock["seam_sum"]                     # the plan itself is untouched


def P2():
    """the same plan with the right number in it: the file must give exactly this"""
    P = _plan(dict(FIXCFG, pin_lead_ps=dict(FIXCFG["pin_lead_ps"], up={"tt": 450.0, "ff": 344.7})))
    return P


def test_lead_fix_of_a_receiver_changes_the_sender(tmp_path, monkeypatch):
    """up -> leaf with the correction on leaf: the kit of up (not named in the file) gets another limit"""
    cfg = dict(FIXCFG, pin_lead_ps=dict(FIXCFG["pin_lead_ps"], up={"tt": 450.0, "ff": 344.7}, leaf={"tt": 250.0, "ff": 191.5}))
    P = _fix(tmp_path, monkeypatch, pin_lead_ps={"leaf": {"tt": 450.0, "ff": 344.7}})
    P.clock["seam_sum"] = cfg
    a = S.limits(P, "up")["out"]["o"]["max"]
    monkeypatch.delenv("OT_SEAM_LEAD_FIX")
    Q = _plan(cfg)
    assert S.limits(Q, "up")["out"]["o"]["max"] != pytest.approx(a) and a == pytest.approx(S.limits(P2(), "up")["out"]["o"]["max"])


@pytest.mark.parametrize("kw, why", [
    (dict(sha="0" * 64), "named was"), (dict(plan_sha="b" * 64), "is for plan bbbb"), (dict(format="x"), "format"), (dict(pin_lead_ps={}), "names no type"),
    (dict(pin_lead_ps={"nope": {"tt": 450.0, "ff": 344.7}}), "not a type of the plan"), (dict(pin_lead_ps={"land": {"tt": 450.0, "ff": 344.7}}), "finished"),
    (dict(pin_lead_ps={"up": {"tt": 448.0, "ff": 343.2}}), "not its row"), (dict(pin_lead_ps={"up": {"tt": 450.0, "ff": 364.5}}), "lead_ff_per_tt"),
    (dict(pin_lead_ps={"up": {"tt": 450.0}}), "exactly the numbers")])
def test_lead_fix_refuses_a_wrong_file(tmp_path, monkeypatch, kw, why):
    P = _fix(tmp_path, monkeypatch, **kw)
    with pytest.raises(SystemExit, match=why):
        S.limits(P, "leaf")                       # also for a type the file does not name


def test_lead_fix_needs_a_known_plan_and_a_sha(tmp_path, monkeypatch):
    import kit_istations
    P = _fix(tmp_path, monkeypatch)
    monkeypatch.setattr(kit_istations, "PLAN_SHA256", None)
    with pytest.raises(SystemExit, match="builds from None"):
        S.cfg(P)
    monkeypatch.setenv("OT_SEAM_LEAD_FIX", str(tmp_path / "fix.json"))
    with pytest.raises(SystemExit, match="64-digit"):
        S.cfg(P)


def test_lead_fix_keeps_the_leads_of_types_it_does_not_name(tmp_path, monkeypatch):
    """PR-REVIEW 12-26: a file for one type must not drop the others"""
    P = _fix(tmp_path, monkeypatch)
    got = S.cfg(P)["pin_lead_ps"]
    assert got["up"]["tt"] == 450.0 and {t: v for t, v in got.items() if t != "up"} == {t: v for t, v in FIXCFG["pin_lead_ps"].items() if t != "up"}


# ---------------------------------------------------------------------------------- OT_SEAM_IN_BITS (S81-LEAF 12-26: leaf t2 ft1_o -> leaf t1 ft5_i)
BITS = [200.0, 210.0, 640.0, 190.0, 380.0, 205.0, 215.0, 201.0]                       # up o, 8 bits, after up's clock pin
UP_MAX = 640.0


def _bits(tmp_path, monkeypatch, named="2+4", vals=BITS, head="# database up " + "b" * 64 + "\n# corner TT. zero = clock pin\n", sha=None, port="ft0_i", rows=None, built=UP_MAX):
    import hashlib
    f = tmp_path / "bits.tsv"
    f.write_text(head + "port\tbit\tlatest_ps_TT\tstate\n" + "".join(rows or [f"o\t{i}\t{v}\tok\n" for i, v in enumerate(vals)]))
    monkeypatch.setenv(S.IN_BITS, f"leaf:{port}:{named}@{f}:{sha or hashlib.sha256(f.read_bytes()).hexdigest()}")
    P = _with({"up": {"zero": "clock pin", "out": {"o": {"max": built - 450.0}}}})      # _with adds the 450 back
    P.ports["x0"].update(width=7, kind="data")                                      # seven data bits and the epoch bit
    return P


def test_late_bits_get_their_own_limit_and_the_bus_the_latest_of_the_rest(tmp_path, monkeypatch):
    P = _bits(tmp_path, monkeypatch)
    r = S.limits(P, "leaf")["in"]["ft0_i"]
    assert r["bits"] == {2: pytest.approx(r["max"]), 4: pytest.approx(r["max"] - 260.0)} and r["base"] == pytest.approx(r["max"] - (640.0 - 215.0))
    monkeypatch.delenv(S.IN_BITS)
    whole = S.limits(P, "leaf")["in"]["ft0_i"]
    assert "bits" not in whole and whole["max"] == r["max"] and "[2]" not in S.sdc_lines(P, "leaf")


def test_the_constraint_has_the_bus_first_and_the_check_reads_every_bit(tmp_path, monkeypatch):
    P = _bits(tmp_path, monkeypatch)
    r, text = S.limits(P, "leaf")["in"]["ft0_i"], S.sdc_lines(P, "leaf")
    bus = f"set_input_delay -max {G.t_lib(round(r['base'], 4)):.4f} -clock vclk [get_ports {{ft0_i[*]}}]"
    late = f"set_input_delay -max {G.t_lib(round(r['max'], 4)):.4f} -clock vclk [get_ports {{ft0_i[2]}}]"
    assert text.index(bus) < text.index(late) and S.IN_BITS in text
    ok = BASE_SDC + text
    assert S.check_sdc(P, "leaf", ok) == []
    assert any("ft0_i[2]" in b for b in S.check_sdc(P, "leaf", ok.replace(late + "\n", "")))
    assert any("ft0_i[2]" in b for b in S.check_sdc(P, "leaf", ok + bus + "\n"))                 # a later line on the whole bus takes the bit's limit back
    assert any("ft0_i[4]" in b for b in S.check_sdc(P, "leaf", ok + late.replace("[2]", "[4]") + "\n"))
    assert any("ft0_i:" in b for b in S.check_sdc(P, "leaf", ok.replace(bus, bus.replace("-max ", "-max -9999 -clock vclk [get_ports {ft0_i[*]}] ;# "))))


BASE_SDC = "set_input_delay -max 0.1 -clock vclk $non_clk_in\nset_output_delay -max 0.1 -clock vclk [all_outputs]\n"


@pytest.mark.parametrize("kw, text", [
    (dict(sha="0" * 64), "named was"), (dict(vals=BITS[:-1]), "every bit needs its time"), (dict(built=700.0), "built value"), (dict(named="2+3"), "not later than the others"),
    (dict(named="9"), "not single bits"), (dict(head="# database other " + "b" * 64 + "\n# zero = clock pin\n"), "the head must name"), (dict(head="# database up " + "b" * 64 + "\n"), "the head must name"),
    (dict(port="nope"), "no such seam input"), (dict(rows=[f"o\t{i}\t{v}\t{'missing' if i == 5 else 'ok'}\n" for i, v in enumerate(BITS)]), "is not 'o"),
    (dict(rows=[f"o\t{min(i, 6)}\t{v}\tok\n" for i, v in enumerate(BITS)]), "is not 'o")])
def test_a_bit_file_that_does_not_fit_stops(tmp_path, monkeypatch, kw, text):
    P = _bits(tmp_path, monkeypatch, **kw)
    with pytest.raises(SystemExit, match=text):
        S.limits(P, "leaf")


@pytest.mark.parametrize("entry", ["leaf:ft0_i@/x:" + "0" * 64, "leaf:ft0_i:2@x:" + "0" * 64, "leaf:ft0_i:2@/x:123", "leaf:ft0_i:a@/x:" + "0" * 64])
def test_a_malformed_bit_setting_stops(monkeypatch, entry):
    monkeypatch.setenv(S.IN_BITS, entry)
    with pytest.raises(SystemExit, match="is not TYPE:PORT:BIT"):
        S.limits(_plan(), "up")


def test_a_port_with_two_senders_stops(tmp_path, monkeypatch):
    P = _bits(tmp_path, monkeypatch)
    P.ports["x9"] = {"src": {"part": "pu", "bus": "bus2"}, "dst": {"part": "pl", "bus": "ft0_i"}}
    with pytest.raises(SystemExit, match="2 different senders"):
        S.limits(P, "leaf")


def _lint(extra, floor):
    import sdc_lint as L
    head = ("create_clock -name clk -period 833 [get_ports clk]\nset_input_delay -max 100 -clock clk [get_ports {d[*]}]\nset_input_delay -min -50 -clock clk [get_ports {d[*]}]\n")
    r = L.lint(head + extra, period_ps=833.0, insertion_ps=0.0, insertion_tol_ps=1.0, clock_ports=["clk"], inputs=["d"], outputs=[], io_floor_ps=floor)
    return [e for e in (r["errors"] if isinstance(r, dict) else r) if "d[" in e or "per-bit" in e or " d " in e]


def test_the_lint_takes_a_stricter_bit_and_wants_the_declared_ones():
    fl = {"d": 100.0, "d[3]": 300.0}
    late = "set_input_delay -max 300 -clock clk [get_ports {d[3]}]\n"
    assert _lint(late, fl) == []
    assert any("d[3]" in e and "missing" in e for e in _lint("", fl))
    assert any("d[3]" in e for e in _lint(late.replace("300", "200"), fl))
    assert any("relaxes" in e for e in _lint("set_input_delay -max 50 -clock clk [get_ports {d[3]}]\n", {"d": 100.0}))
    var = "set non_clk_in [remove_from_collection [all_inputs] [get_ports clk]]\n"
    for whole in ("[get_ports {d[*]}]", "[get_ports d]", "[all_inputs]", "$non_clk_in"):
        assert any("d[3]" in e and "missing" in e for e in _lint(var + late + f"set_input_delay -max 100 -clock clk {whole}\n", fl)), whole
    assert _lint(var + "set_input_delay -max 100 -clock clk $non_clk_in\n" + late, fl) == []


def test_a_named_port_can_carry_the_wire_delay_of_its_long_seam(monkeypatch):
    P = _plan(gap=350.0)                                     # x1 and x2 are 350 um: 227.5 ps at the plan's rate
    monkeypatch.setenv(S.WARN_ENV, "leaf:ft0_o=300.5")
    assert S._wire(P, "x1")[0] == 300.5 and S._wire(P, "x2")[0] == pytest.approx(227.5)
    r = S.limits(P, "leaf")["out"]["ft0_o"]
    assert "300.5 ps from OT_SEAM_SUM_WARN" in r["warn"][0] and "300.5 ps from OT_SEAM_SUM_WARN" in S.sdc_lines(P, "leaf")
    monkeypatch.setenv(S.WARN_ENV, "leaf:ft0_o")
    assert S.limits(_plan(gap=350.0), "leaf")["out"]["ft0_o"]["max"] - r["max"] == pytest.approx(300.5 - 227.5)


def test_a_value_does_not_open_another_port(monkeypatch):
    monkeypatch.setenv(S.WARN_ENV, "up2:dn_i=300")
    with pytest.raises(ValueError, match=r"x2\b.*more than one hop"):
        S.limits(_plan(gap=350.0), "up2")


@pytest.mark.parametrize("entry, text", [("leaf:ft0_o=200", "at least 227.5 ps"), ("leaf:ft0_o=300,up2:dn_i=310", "one value of at least")])
def test_a_value_below_the_plans_rate_or_two_values_stop(monkeypatch, entry, text):
    monkeypatch.setenv(S.WARN_ENV, entry)
    with pytest.raises(ValueError, match=text):
        S.limits(_plan(gap=350.0), "leaf")


def test_a_value_without_a_long_seam_stops(monkeypatch):
    monkeypatch.setenv(S.WARN_ENV, "up:bus2=300")            # 40 um: a finding (too short), but no long seam
    with pytest.raises(ValueError, match="gives a wire delay at up bus2"):
        S.limits(_short(), "up")
    monkeypatch.setenv(S.WARN_ENV, "leaf:ft0_o=300")         # the plan has its own value: it wins, the entry stops
    with pytest.raises(ValueError, match="gives a wire delay at leaf ft0_o"):
        S.limits(_plan(dict(CFG, wire_ps={"x1": 150.0, "x2": 90.0}), gap=350.0), "leaf")


@pytest.mark.parametrize("entry", ["up:o=", "up:o=-5", "up:o=1e3", "up:o=nan", "up:o,up:o=300"])
def test_a_malformed_value_stops(monkeypatch, entry):
    monkeypatch.setenv(S.WARN_ENV, entry)
    with pytest.raises(ValueError, match="is not TYPE:PORT"):
        S.limits(_plan(), "up")


def test_only_the_named_port_gets_356_ps_an_unnamed_one_keeps_282(monkeypatch):
    P = _plan(gap=434.1)                                     # the length of the ten seams of dsdv_slice_c3x_C__t1
    monkeypatch.setenv(S.WARN_ENV, "up2:dn_i=356,up2:b_i")
    assert S._wire(P, "x1")[0] == 356.0 and S._wire(P, "x2")[0] == pytest.approx(282.2, abs=0.05)
    r = S.limits(P, "up2")["in"]
    assert "timed with 356 ps from OT_SEAM_SUM_WARN" in r["dn_i"]["warn"][0] and "timed with 282.2 ps, its full length" in r["b_i"]["warn"][0]
