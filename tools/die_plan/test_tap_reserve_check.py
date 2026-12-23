import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema  # noqa: E402
import gen_phys as G  # noqa: E402
import infra_rtl as IR  # noqa: E402
import landing_contract as LC  # noqa: E402
import pad_clock as PC  # noqa: E402
import partition_ft_reserve as R  # noqa: E402
import tap_reserve_check as C  # noqa: E402


def plan(share=1.0):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["ports"] = []
    raw["lanes"] = []
    raw["partitions"] = raw["partitions"][:1]
    typ = raw["partitions"][0]["type"]
    t = raw["partition_types"][typ]
    t["hard_cores"] = []
    t["hard"] = False
    t["die_ft_bands"] = [dict(dir="NS", span_um=[0, t["outline_um"][0]], layers=["M7"], die_share=share)]
    return schema.Plan(raw), typ


def silence(mp, **keep):
    """every interior pin generator off except the ones named in keep (name -> replacement)"""
    mp.setattr(G, "tap_pins", keep.get("tap_pins", lambda P, tn: []))
    mp.setattr(G, "reset_out_pins", keep.get("reset_out_pins", lambda P, tn: []))
    mp.setattr(G, "strap_pin_sites", keep.get("strap_pin_sites", lambda P, tn: []))
    mp.setattr(G, "reset_spine_pin_sites", keep.get("reset_spine_pin_sites", lambda P, tn: []))
    mp.setattr(G, "signal_pad_sites", keep.get("signal_pad_sites", lambda P, tn: []))
    mp.setattr(IR, "type_ports", keep.get("type_ports", lambda t: []))
    mp.setattr(LC, "io_tcl", keep.get("landing_io", lambda P, tn: ""))
    mp.setattr(PC, "io_tcl", keep.get("pad_io", lambda P, tn: ""))


def inside_point(P, typ, layer="M7"):
    rects = [z["rect"] for z in R.reservation(P, typ)["rectangles_um"] if z["layer"] == layer]
    q = rects[0]
    return (q[0] + q[2]) / 2, (q[1] + q[3]) / 2


def kinds(P, typ):
    return sorted({b["kind"] for b in C.violations(P, typ)[1]})


def test_tap_pin_inside_is_reported(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    silence(monkeypatch, tap_pins=lambda P_, tn: [("clk", x, y)])
    n, bad, has = C.violations(P, typ)
    assert has and n == 1 and [b["kind"] for b in bad] == ["tap"] and bad[0]["pin"] == "clk" and bad[0]["layer"] == "M7"


def test_reset_out_pin_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    silence(monkeypatch, reset_out_pins=lambda P_, tn: [("rst_o", x, y)])
    assert kinds(P, typ) == ["reset_out"]


def test_strap_pin_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    silence(monkeypatch, strap_pin_sites=lambda P_, tn: [("id0", "M7", x, y)])
    assert kinds(P, typ) == ["strap"]


def test_reset_spine_pin_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    silence(monkeypatch, reset_spine_pin_sites=lambda P_, tn: [("ri_x", "M7", x, y)])
    assert kinds(P, typ) == ["reset_spine"]


def test_infra_port_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    silence(monkeypatch, type_ports=lambda t: [dict(name="u_infra", layer="M7", xy_um=[x, y])])
    assert kinds(P, typ) == ["infra_port"]


def test_signal_pad_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    silence(monkeypatch, signal_pad_sites=lambda P_, tn: [("pad", 0, "M7", x, y)])
    assert kinds(P, typ) == ["signal_pad"]


def test_landing_pin_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    P.types[typ].setdefault("clock", {})["landing_contract"] = {"x": 1}
    line = f"place_pin -pin_name {{lp}} -layer M7 -location {{{x:.4f} {y:.4f}}} -pin_size {{0.0800 0.4320}} ;# real scalar landing infrastructure pin\n"
    silence(monkeypatch, landing_io=lambda P_, tn: line)
    assert kinds(P, typ) == ["landing"]


def test_pad_clock_kind(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ)
    P.types[typ].setdefault("clock", {})["pad_clock"] = {"x": 1}
    line = f"place_pin -pin_name {{pc[0]}} -layer M7 -location {{{x:.4f} {y:.4f}}} -pin_size {{0.1920 0.1920}} ;# explicit PHY pad clock\n"
    silence(monkeypatch, pad_io=lambda P_, tn: line)
    assert kinds(P, typ) == ["pad_clock"]


def test_pin_on_another_layer_than_the_reservation_does_not_overlap(monkeypatch):
    P, typ = plan()
    x, y = inside_point(P, typ, "M7")
    silence(monkeypatch, strap_pin_sites=lambda P_, tn: [("id0", "M6", x, y)])      # the reservation is M7 only
    assert C.violations(P, typ)[1] == []


def test_pin_height_counts_not_only_the_centre(monkeypatch):
    P, typ = plan(0.5)
    rects = [z["rect"] for z in R.reservation(P, typ)["rectangles_um"] if z["layer"] == "M7"]
    w, h = P.types[typ]["outline_um"]
    free = lambda x, y, hh: not any(q[0] < x + 0.016 and x - 0.016 < q[2] and q[1] < y + hh / 2 and y - hh / 2 < q[3] for q in rects)
    spot = None
    for q in rects:                                                  # a centre 0.3 below a rectangle: clear for a short pin, inside for a tall one
        for x in (8.1 + 10.8 * k for k in range(int(w // 10.8) - 1)):
            y = q[1] - 0.3
            if 0 < y < h and free(x, y, 0.1) and not free(x, y, 2.0):
                spot = (x, y)
                break
        if spot:
            break
    assert spot, "fixture has no such spot"
    silence(monkeypatch, tap_pins=lambda P_, tn: [("clk", *spot)])
    monkeypatch.setattr(G, "tap_pin_height", lambda P_, tn, name: 0.1)
    short = C.violations(P, typ)[1]
    monkeypatch.setattr(G, "tap_pin_height", lambda P_, tn, name: 2.0)
    tall = C.violations(P, typ)[1]
    assert short == [] and len(tall) == 1


def test_clear_um_grows_the_pin_box(monkeypatch):
    P, typ = plan(0.5)
    rects = [z["rect"] for z in R.reservation(P, typ)["rectangles_um"] if z["layer"] == "M7"]
    q = rects[0]
    x, y = q[2] + 0.5, (q[1] + q[3]) / 2
    if any(r[0] < x < r[2] and r[1] < y < r[3] for r in rects):
        pytest.skip("fixture point lies inside another rect")
    silence(monkeypatch, tap_pins=lambda P_, tn: [("clk", x, y)])
    assert C.violations(P, typ, 0.0)[1] == [] and len(C.violations(P, typ, 1.0)[1]) == 1


def test_type_without_die_ft_bands_has_its_own_line_and_is_not_clean(monkeypatch, capsys):
    P, typ = plan()
    P.types[typ].pop("die_ft_bands")
    monkeypatch.setattr(schema, "Plan", lambda raw: P)
    monkeypatch.setattr(schema, "load", lambda p: {})
    assert C.violations(P, typ) == (0, [], False)
    rc = C.main(["x.json", "--types", typ])
    out = capsys.readouterr().out
    assert rc == 0 and f"NO-RESERVATION {typ}" in out and "0 clean" in out and "1 without reservation" in out


def test_unknown_type_name_fails(monkeypatch, capsys):
    P, typ = plan()
    monkeypatch.setattr(schema, "Plan", lambda raw: P)
    monkeypatch.setattr(schema, "load", lambda p: {})
    assert C.main(["x.json", "--types", "no_such_type"]) == 1
    assert "not a type of the plan" in capsys.readouterr().out


def test_unbuildable_type_is_a_failure_and_as_routed_is_reported_not_failed(monkeypatch, capsys):
    P, typ = plan()
    monkeypatch.setattr(schema, "Plan", lambda raw: P)
    monkeypatch.setattr(schema, "load", lambda p: {})
    silence(monkeypatch, tap_pins=lambda P_, tn: (_ for _ in ()).throw(ValueError("no pins")))
    assert C.main(["x.json", "--types", typ]) == 1 and "cannot check" in capsys.readouterr().out
    x, y = inside_point(P, typ)
    silence(monkeypatch, tap_pins=lambda P_, tn: [("clk", x, y)])
    assert C.main(["x.json", "--types", typ]) == 1
    capsys.readouterr()
    assert C.main(["x.json", "--types", typ, "--as-routed", typ]) == 0
    out = capsys.readouterr().out
    assert f"AS-ROUTED {typ}" in out and "not checked: hard-IP bump sites" in out
