import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema  # noqa: E402
import gen_phys as G  # noqa: E402
import landing_contract as LC  # noqa: E402
import partition_ft_reserve as R  # noqa: E402


def plan(opt):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["ports"] = []
    raw["lanes"] = []
    raw["partitions"] = raw["partitions"][:1]
    typ = raw["partitions"][0]["type"]
    t = raw["partition_types"][typ]
    t["hard_cores"] = []
    t["hard"] = False
    t["die_ft_bands"] = [dict(dir="NS", span_um=[0, t["outline_um"][0]], layers=["M7"], die_share=0.5)]
    if opt:
        t.setdefault("clock", {})["tap_reserve_snap"] = True
    return schema.Plan(raw), typ


def rects(P, typ):
    return [z["rect"] for z in R.reservation(P, typ)["rectangles_um"] if z["layer"] == "M7"]


def hit(q, x, y, w=0.032, h=0.768):
    return x + w / 2 > q[0] and x - w / 2 < q[2] and y + h / 2 > q[1] and y - h / 2 < q[3]


def inside(P, typ):
    q = rects(P, typ)[0]
    return (q[0] + q[2]) / 2, (q[1] + q[3]) / 2


def test_opted_in_snap_moves_a_pin_out_of_the_reservation():
    P, typ = plan(True)
    x, y = inside(P, typ)
    sx, sy = G._snap_tap(P, x, y, tn=typ)
    assert not any(hit(q, sx, sy) for q in rects(P, typ))
    assert abs(sx - x) < 6.0


def test_not_opted_in_snap_is_unchanged():
    P, typ = plan(False)
    x, y = inside(P, typ)
    assert G._snap_tap(P, x, y, tn=typ) == G._snap_tap(P, x, y)
    assert G.tap_reserve_rects(P, typ) == ()


def test_opted_in_snap_without_tn_is_unchanged():
    P, typ = plan(True)
    x, y = inside(P, typ)
    assert G._snap_tap(P, x, y) == G._snap_tap(P, x, y, tn=None)


def test_far_from_any_reservation_nothing_moves():
    P, typ = plan(True)
    qs = rects(P, typ)
    x = (qs[0][2] + qs[2][0]) / 2
    y = (qs[0][1] + qs[0][3]) / 2
    a = G._snap_tap(P, x, y, tn=typ)
    P0, _ = plan(False)
    assert a == G._snap_tap(P0, x, y)


# ---- landing separation and core-tap paths (the v8 plan uses both) --------------------------------------------------
from types import SimpleNamespace  # noqa: E402

import pytest  # noqa: E402

LAYERS = {"M7": {"dir": "V", "pitch_um": 0.064, "offset_um": 0.032}, "M6": {"dir": "H", "pitch_um": 0.064, "offset_um": 0.032}}


def _pin(name, x, y):
    return dict(name=name, dir="out", kind="ctl", layer="M7", xy_um=[x, y], epoch=False)


def test_landing_separation_slides_a_pin_out_of_the_reservation(monkeypatch):
    rs = ((21.0, 0.0, 24.5, 100.0),)
    t = {"outline_um": [777.6, 518.4], "clock": {"tap_reserve_snap": True,
                                                 "landing_contract": {"pins": [_pin("a", 20.064, 2.656), _pin("b", 20.064, 2.656)]},
                                                 "edge_clocks": []}}
    P = SimpleNamespace(types={"t": t}, layers=LAYERS, layer_budget={"partition_signal_max": "M7"})
    base = {p["name"]: p["xy_um"] for p in LC.separate_pins(P, "t")["clock"]["landing_contract"]["pins"]}
    assert 21.0 < base["b"][0] < 24.5                                  # without a reservation it slides into the band
    monkeypatch.setattr(G, "tap_reserve_rects", lambda P_, tn: rs)
    got = {p["name"]: p["xy_um"] for p in LC.separate_pins(P, "t")["clock"]["landing_contract"]["pins"]}
    assert got["a"] == [20.064, 2.656]
    assert not any(hit(r, got["b"][0], got["b"][1], 0.08, 0.432) for r in rs)


def test_core_tap_pin_is_snapped_out_of_the_reservation(monkeypatch):
    rs = ((10.0, 0.0, 15.4, 500.0),)
    t = {"outline_um": [777.6, 518.4], "clock": {}, "hard_cores": []}
    P = SimpleNamespace(types={"t": t}, layers={r["name"]: r for r in G.S.ASAP7_LAYERS}, layer_budget={"partition_signal_max": "M7"})
    monkeypatch.setattr(G.S, "core_taps", lambda *_: [("clk_c0", 12.7, 200.0, {})])
    monkeypatch.setattr(G, "tap_reserve_rects", lambda P_, tn: ())
    (n0, x0, y0), = G.core_tap_pins(P, "t")
    assert hit(rs[0], x0, y0)                                          # the as-routed site lies in the band
    monkeypatch.setattr(G, "tap_reserve_rects", lambda P_, tn: rs)
    (n1, x1, y1), = G.core_tap_pins(P, "t")
    assert not hit(rs[0], x1, y1) and abs(x1 - x0) < 6.0


def test_margin_is_kept():
    P, typ = plan(True)
    qs = rects(P, typ)
    x, y = inside(P, typ)
    sx, sy = G._snap_tap(P, x, y, tn=typ)
    gap = min(max(q[0] - (sx + 0.016), (sx - 0.016) - q[2], q[1] - (sy + 0.384), (sy - 0.384) - q[3]) for q in qs)
    assert gap >= 1.08 - 1e-6                         # pin box + margin (mutant: margin 0)


def test_pin_height_is_kept():
    P, typ = plan(True)
    _, y2 = G._snap_tap(P, 8.1, 851.0, tn=typ)
    assert y2 + 0.384 + 1.08 <= 853.2 + 1e-6          # pin height term (mutant: height 0)


def test_no_room_under_the_band_is_a_loud_refusal():
    P, typ = plan(True)
    with pytest.raises(ValueError, match="no PG-free interior tap track"):
        G._snap_tap(P, 8.1, 852.0, tn=typ)


def _wide_core_tap(outline, rs, x, y, monkeypatch):
    from types import SimpleNamespace
    t = {"outline_um": outline, "clock": {}, "hard_cores": []}
    P = SimpleNamespace(types={"t": t}, layers={r["name"]: r for r in G.S.ASAP7_LAYERS}, layer_budget={"partition_signal_max": "M7"})
    monkeypatch.setattr(G.S, "core_taps", lambda *_: [("clk_c0", x, y, {})])
    monkeypatch.setattr(G, "tap_reserve_rects", lambda P_, tn: rs)
    (_, sx, sy), = G.core_tap_pins(P, "t")
    return sx, sy


def test_outline_bound_uses_the_axis_of_the_pin_layer_on_a_non_square_outline(monkeypatch):
    # outline 100 x 900: the band reaches the right edge, so the only exit on the right lies at x >= 100.6 (off the outline);
    # with the axes swapped (bound 900) the snap would take it.  It has to go left.
    sx, _ = _wide_core_tap([100.0, 900.0], ((40.0, 0.0, 99.5, 900.0),), 96.0, 200.0, monkeypatch)
    assert 0.0 < sx < 40.0


def test_outline_bound_is_strict_at_the_edge(monkeypatch):
    # x = 100.0 is a track of the 100 um wide outline and a clear exit of this band (band edge 98.9 + pin half 0.016 + 1.08):
    # intended: a pin ON the outline edge is not legal (0 < q < lim), so the snap goes to the left exit (mutant: <=).
    sx, _ = _wide_core_tap([100.0, 900.0], ((40.0, 0.0, 98.9, 900.0),), 97.0, 200.0, monkeypatch)
    assert sx < 100.0 - 1e-6
    # (q == 0 cannot be a track: M7 tracks sit at 0.032 + k * 0.064)


def test_opted_in_hard_pin_in_the_band_is_loud():
    P, typ = plan(True)
    x, y = inside(P, typ)
    with pytest.raises(ValueError):
        G._snap_tap(P, x, y, pg_legal=False, tn=typ)
    G._snap_tap(P, x, y, pg_legal=False)                                # no tn: declared coordinate kept


def test_landing_pin_of_an_opted_in_copy_is_loud():
    t = {"outline_um": [777.6, 518.4], "clock": {"tap_reserve_snap": True, "landing_contract": {"pins": []},
                                                 "edge_clocks": [dict(port="e", tap_um=[20.064, 2.656], period_mult=1)]}}
    P = SimpleNamespace(types={"t": t}, layers=LAYERS, layer_budget={"partition_signal_max": "M7"})
    with pytest.raises(ValueError):
        LC._placed_pin(P, dict(t), _pin("e", 20.064, 2.656))


def _edge_type(opt):
    # an edge-clock input (kept first) and a ctl pin on the same site: the ctl pin must move, which makes separate_pins
    # price the kept clock pin on its working copy (the copy is not a P.types value)
    t = {"outline_um": [777.6, 518.4],
         "clock": {"landing_contract": {"pins": [_pin("e", 20.064, 2.656), _pin("b", 20.064, 2.656)]},
                   "edge_clocks": [dict(port="e", tap_um=[20.064, 2.656], period_mult=1)]}}
    if opt:
        t["clock"]["tap_reserve_snap"] = True
    return SimpleNamespace(types={"t": t}, layers=LAYERS, layer_budget={"partition_signal_max": "M7"})


def test_separate_pins_of_an_opted_in_type_with_an_edge_clock_pin_works(monkeypatch):
    rs = ((21.0, 0.0, 24.5, 100.0),)
    P = _edge_type(True)
    monkeypatch.setattr(G, "tap_reserve_rects", lambda P_, tn: rs if tn == "t" else ())
    pins = P.types["t"]["clock"]["landing_contract"]["pins"]
    pins[1]["xy_um"] = list(LC._placed_pin(P, P.types["t"], pins[0])[1])         # b sits on the clock pin's placed site
    got = {p["name"]: p["xy_um"] for p in LC.separate_pins(P, "t")["clock"]["landing_contract"]["pins"]}
    assert got["e"] != got["b"]
    assert not any(hit(r, got["b"][0], got["b"][1], 0.08, 0.432) for r in rs)      # the moved pin honours the reservation
    assert "b" in LC.overlapping_pins(P, P.types["t"])


def test_separate_pins_of_a_type_without_the_opt_in_is_unchanged():
    got = LC.separate_pins(_edge_type(False), "t")["clock"]["landing_contract"]["pins"]
    assert {p["name"] for p in got} == {"e", "b"}


def test_a_landing_pin_copy_without_a_name_is_still_loud_for_an_opted_in_type():
    P = _edge_type(True)
    with pytest.raises(ValueError):
        LC._placed_pin(P, dict(P.types["t"]), P.types["t"]["clock"]["landing_contract"]["pins"][0])
