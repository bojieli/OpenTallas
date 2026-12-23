import json
from pathlib import Path
import pytest
from tools.die_plan import schema, gen_phys as G, partition_ft_reserve as R, tap_reserve_check as C


def plan(share=1.0, layers=("M7",)):
    raw = json.loads((Path(schema.__file__).parent / "examples/tiny_plan.json").read_text())
    raw["ports"] = []
    raw["lanes"] = []
    raw["partitions"] = raw["partitions"][:1]
    typ = raw["partitions"][0]["type"]
    t = raw["partition_types"][typ]
    t["hard_cores"] = []
    t["hard"] = False
    t["die_ft_bands"] = [dict(dir="NS", span_um=[0, t["outline_um"][0]], layers=list(layers), die_share=share)]
    return schema.Plan(raw), typ


def test_pin_inside_the_reservation_is_reported_with_its_position(monkeypatch):
    P, typ = plan(1.0)
    monkeypatch.setattr(G, "tap_pins", lambda P_, tn: [("clk", 100.0, 100.0)])
    monkeypatch.setattr(G, "reset_out_pins", lambda P_, tn: [])
    monkeypatch.setattr(G, "strap_pin_sites", lambda P_, tn: [])
    monkeypatch.setattr(G, "reset_spine_pin_sites", lambda P_, tn: [])
    n, bad = C.violations(P, typ)
    assert n == 1 and len(bad) == 1 and bad[0]["pin"] == "clk" and bad[0]["layer"] == "M7"


def test_pin_in_a_free_band_and_a_type_without_reservation_pass(monkeypatch):
    P, typ = plan(0.5)
    res = R.reservation(P, typ)
    rects = [z["rect"] for z in res["rectangles_um"] if z["layer"] == "M7"]
    w, h = P.types[typ]["outline_um"]
    free = None
    for ix in range(1, int(w)):
        for iy in range(1, int(h)):
            if not any(q[0] - 1 < ix < q[2] + 1 and q[1] - 1 < iy < q[3] + 1 for q in rects):
                free = (float(ix), float(iy))
                break
        if free:
            break
    assert free, "fixture has no free spot"
    monkeypatch.setattr(G, "tap_pins", lambda P_, tn: [("clk", *free)])
    monkeypatch.setattr(G, "reset_out_pins", lambda P_, tn: [])
    monkeypatch.setattr(G, "strap_pin_sites", lambda P_, tn: [])
    monkeypatch.setattr(G, "reset_spine_pin_sites", lambda P_, tn: [])
    assert C.violations(P, typ) == (1, [])
    P.types[typ].pop("die_ft_bands")
    assert C.violations(P, typ) == (0, [])


def test_clearance_grows_the_pin_box(monkeypatch):
    P, typ = plan(0.5)
    rects = [z["rect"] for z in R.reservation(P, typ)["rectangles_um"] if z["layer"] == "M7"]
    q = rects[0]
    x, y = q[2] + 0.5, (q[1] + q[3]) / 2
    monkeypatch.setattr(G, "tap_pins", lambda P_, tn: [("clk", x, y)])
    monkeypatch.setattr(G, "reset_out_pins", lambda P_, tn: [])
    monkeypatch.setattr(G, "strap_pin_sites", lambda P_, tn: [])
    monkeypatch.setattr(G, "reset_spine_pin_sites", lambda P_, tn: [])
    inside = lambda r: any(z[0] < x < z[2] and z[1] < y < z[3] for z in rects)
    if inside(rects):
        pytest.skip("fixture point lies inside another rect")
    assert C.violations(P, typ, 0.0)[1] == []
    assert len(C.violations(P, typ, 1.0)[1]) == 1


def test_unbuildable_type_is_a_failure_not_a_skip(tmp_path, monkeypatch, capsys):
    P, typ = plan(1.0)
    monkeypatch.setattr(G, "tap_pins", lambda P_, tn: (_ for _ in ()).throw(ValueError("no pins")))
    monkeypatch.setattr(C.schema, "Plan", lambda raw: P)
    monkeypatch.setattr(C.schema, "load", lambda p: {})
    assert C.main(["x.json", "--types", typ]) == 1
    assert "cannot check" in capsys.readouterr().out
