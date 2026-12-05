"""CLK-ARMD die-level contract: an arm D type (plan clock.htree) exposes ONE feed pin; every die-level view (die clock sites, abstract
LEF, die STA windows, pin audit) reads it; types not listed are byte-identical."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G
import die_clock as DC
import die_sta_related as R

HT = dict(types=["tH"], trunk_tt_ps=1137.5, trunk_ff_ps=895.5, window_ps=22.0)
TAPS = [("clk", 10.0, 20.0), ("clk_t1", 30.0, 40.0)]
CORE = [("clk_c1", 50.0, 60.0)]


def _P(htree=True):
    clock = dict(htree=HT) if htree else {}
    return NS(clock=clock, types={"tH": dict(outline_um=[100.0, 80.0]), "tO": dict(outline_um=[100.0, 80.0])})


def _patch(mp):
    mp.setattr(G, "clock_pins", lambda P, tn: list(TAPS))
    mp.setattr(G, "core_tap_pins", lambda P, tn: list(CORE))
    mp.setattr(G, "tap_pins", lambda P, tn: TAPS + CORE + [("arst_n", 1.0, 2.0), ("fclk_in_a", 3.0, 4.0)])


def test_off_by_default_identity(monkeypatch):
    _patch(monkeypatch)
    for P in (_P(False), _P(True)):             # no block / type not listed
        tn = "tO" if P.clock else "tH"
        assert G.htree_feed_pin(P, tn) is None
        assert G.die_clock_pins(P, tn) == TAPS + CORE
        assert G.die_tap_pins(P, tn) == G.tap_pins(P, tn)


def test_feed_pin_replaces_tap_set(monkeypatch):
    _patch(monkeypatch)
    P = _P()
    assert G.htree_feed_pin(P, "tH") == ("clkr", 50.0, 40.0, "M9")        # outline centre, tool default layer
    assert G.die_clock_pins(P, "tH") == [("clkr", 50.0, 40.0)]
    names = [n for n, *_ in G.die_tap_pins(P, "tH")]
    assert names == ["clkr", "arst_n", "fclk_in_a"]                       # taps gone, reset + forwarded clocks stay
    P.clock["htree"] = dict(HT, feed_um=[20, 30], feed_pin="ckf", layer="M8")
    assert G.htree_feed_pin(P, "tH") == ("ckf", 20.0, 30.0, "M8")
    P.clock["htree"] = dict(HT, feed_um=[500, 30])                         # outside outline -> centre, like the tool
    assert G.htree_feed_pin(P, "tH")[1:3] == (50.0, 40.0)


def test_kit_view_untouched(monkeypatch):
    _patch(monkeypatch)
    assert [n for n, *_ in G.tap_pins(_P(), "tH")][:3] == ["clk", "clk_t1", "clk_c1"]   # io.tcl / port_bind_pins keep the tap ports


def test_die_clock_plan_taps_single_feed(monkeypatch):
    _patch(monkeypatch)
    import schema as S
    P = _P()
    P.parts = {"a": dict(type="tH"), "b": dict(type="tO")}
    P.to_die = lambda n, xy: xy
    monkeypatch.setattr(S, "bare_hard_single_tap", lambda t: False)
    monkeypatch.setattr(S, "core_taps", lambda P, tn: [("clk_c1", 50.0, 60.0, {})])
    monkeypatch.setattr(S, "core_tap_early_ps", lambda P, tp, c, t: 123.0)
    monkeypatch.setattr(DC, "plan_taps", DC.plan_taps)
    import gen_phys
    out = DC.plan_taps(P)
    a = [r for r in out if r[0] == "a"]
    b = [r for r in out if r[0] == "b"]
    assert a == [("a", "clkr", 50.0, 40.0, 0.0)]
    assert [r[1] for r in b] == ["clk", "clk_t1", "clk_c1"] and b[-1][4] == 123.0
    e = DC.plan_tap_early(P)
    assert ("a", "clk_c1") not in e and ("b", "clk_c1") in e


def test_die_sta_window_per_region():
    pc = dict(insertion_tol_ps=40, htree=HT)
    plan = dict(die=dict(period_ps=833.333), clock=pc, partitions=[dict(name="p", type="tH"), dict(name="q", type="tO")])
    w = R.kit_windows(pc, None, plan)["intra"]
    assert w["per_region"] == {"p": 22.0, "q": 0.0}
    pc0 = dict(insertion_tol_ps=40)
    assert "per_region" not in R.kit_windows(pc0, None, dict(plan, clock=pc0))["intra"]
    assert "per_region" not in R.kit_windows(pc, None, None)["intra"]       # no plan: unchanged


def test_mock_lef_feed_pin(monkeypatch):
    _patch(monkeypatch)
    src = Path(G.__file__).read_text()
    assert "die_tap_pins(P, tn)" in src.split("def mock_lef")[1].split("def write_mock_views")[0]


def test_die_top_wires_feed_pin_only():
    """gen_rtl.die_top: an arm D type's instance connects ONE .clkr (the hardened region), other types keep .clk/.clk_t*; off = identical."""
    import json
    import gen_rtl
    import schema
    here = Path(__file__).resolve().parent
    raw = json.loads((here / "examples/tiny_plan.json").read_text())
    base = gen_rtl.die_top(schema.Plan(raw), gen_rtl.bus_epochs(schema.Plan(raw)))
    tn = raw["partitions"][0]["type"]
    raw["clock"] = dict(raw.get("clock") or {}, htree=dict(HT, types=[tn]))
    P = schema.Plan(raw)
    top = gen_rtl.die_top(P, gen_rtl.bus_epochs(P))
    mod = P.types[tn]["module"]
    blk = top.split(f"    {mod} ")[1].split("    );")[0]
    assert ".clkr(clk)" in blk and ".clk(" not in blk and ".clk_t" not in blk and ".clk_c" not in blk
    assert ".clk(" in base                                          # off: unchanged
    raw["clock"].pop("htree")
    P0 = schema.Plan(raw)
    assert gen_rtl.die_top(P0, gen_rtl.bus_epochs(P0)) == base


def test_kit_port_machinery_single_feed():
    row = dict(part="a")
    assert R.kit_port("t_a__clkr", row) == "clkr" and R.pair_tap_kind("t_a__clkr", row) == "reg"
    assert R.glue_medians({("a", "clkr"): 5.0}) == {"a": 5.0}


def test_die_normal_clock_pins(monkeypatch):
    _patch(monkeypatch)
    assert G.die_normal_clock_pins(_P(), "tH") == [("clkr", 50.0, 40.0)]
    assert G.die_normal_clock_pins(_P(), "tO") == TAPS and G.die_normal_clock_pins(_P(False), "tH") == TAPS


def test_tcl_feed_box_from_dbu():
    t = (Path(G.__file__).with_name("clock_htree.tcl")).read_text()
    assert "100]" not in t.split("# 3. feed pin")[1].split("# 4.")[0] and "0.025*$ht_dbu" in t
