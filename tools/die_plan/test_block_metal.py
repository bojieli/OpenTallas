"""block_metal / die_trial abstract-truth gate (DIE-INTEG ABSOBS)."""
import gzip
import json
from types import SimpleNamespace

import pytest

import block_metal as B
import die_trial as D


def plan():
    return SimpleNamespace(name="die", types={"t": dict(module="m", outline_um=[20, 30], hard_cores=[
        dict(origin_um=[1, 2], outline_um=[3, 4], obs_max="M5")])}, parts={"a": dict(type="t")},
        layer_budget={"partition_signal_max": "M7"})


def stand_in(monkeypatch, pins=()):
    monkeypatch.setattr(D.gen_phys, "type_pins", lambda *a: list(pins))
    monkeypatch.setattr(D.gen_phys, "tap_pins", lambda *a: [])
    monkeypatch.setattr(D, "lef_top_layer", lambda *a: None)
    return D.abstract_lef(plan(), "t")[0]


def bmap(layers, size=(20000, 30000)):
    return dict(schema=B.SCHEMA, type="t", odb="x.odb", odb_sha256="0" * 64, size_nm=list(size), origin_nm=[0, 0],
                gap_nm=B.GAP_NM, layers={L: dict(rects=[v for r in rs for v in r]) for L, rs in layers.items()})


def put(tmp_path, m):
    with gzip.open(tmp_path / "t.bm.json.gz", "wt") as fh:
        json.dump(m, fh)


def inside(rects, point):
    x, y = point
    return any(a <= x <= c and b <= y <= d for a, b, c, d in rects)


def test_compact_is_a_superset_and_never_merges_tracks():
    rects = [(0, 100, 500, 140), (600, 100, 900, 140), (0, 180, 500, 220), (2000, 100, 2100, 140), (5, 5, 9005, 9005)]
    out = B.compact(rects, "M8", gap=200)
    assert B.subtract(rects, out) == []
    assert (0, 100, 900, 140) in out and (2000, 100, 2100, 140) in out and (0, 180, 500, 220) in out
    assert (5, 5, 9005, 9005) in out                                   # a wide shape stays one rect
    v = B.compact([(100, 0, 140, 500), (100, 600, 140, 900)], "M9", gap=200)
    assert v == [(100, 0, 140, 900)]                                   # vertical layer: merged along y


def test_subtract():
    left = B.subtract([(0, 0, 100, 100)], [(20, 20, 80, 80)])
    assert B.area_um2(left) == pytest.approx((100 * 100 - 60 * 60) * 1e-6)
    assert B.subtract([(0, 0, 10, 10)], [(0, 0, 5, 10), (5, 0, 10, 10)]) == []


def test_plan_stand_in_fails_the_gate_and_added_obs_passes(monkeypatch):
    text = stand_in(monkeypatch)
    m = bmap({"M4": [(1500, 2500, 2500, 2524)],                        # under the planned core OBS: covered
              "M7": [(10000, 100, 10032, 5000)], "M8": [(100, 10000, 19000, 10040)]})
    before = B.gate(text, m)
    assert not before["ok"] and set(before["uncovered"]) == {"M7", "M8"}
    new, st = B.add_obs(text, m)
    assert st == {"M7": 1, "M8": 1} and B.gate(new, m)["ok"]
    assert new.count("  OBS") == 1 and new.endswith("END LIBRARY\n")
    obs = B.lef_parts(new)[2]
    assert inside(obs["M8"], (5000, 10020)) and inside(obs["M1"], (1, 1)) and "M9" not in obs


def test_added_obs_leaves_pin_access_open(monkeypatch):
    text = stand_in(monkeypatch)
    pins = B.lef_parts(text)[1]["M7"]
    a, b, c, d = pins[0]                                               # a PG stripe pin; block metal under and beside it
    m = bmap({"M7": [(a, b, c, d), (c + 2000, 0, c + 2032, 1000)]})
    new, _ = B.add_obs(text, m)
    obs = B.lef_parts(new)[2]["M7"]
    assert not inside(obs, ((a + c) // 2, (b + d) // 2)) and inside(obs, (c + 2016, 500))
    assert B.gate(new, m)["ok"]
    near = bmap({"M7": [(c + 8, b, c + 40, b + 1000)]})                # within min space of the pin: reported, not fatal
    g = B.gate(text, near)
    assert g["pin_window_um2"]["M7"] > 0


def test_stale_view_of_another_outline_is_refused(monkeypatch):
    text = stand_in(monkeypatch)
    with pytest.raises(ValueError, match="stale view"):
        B.add_obs(text, bmap({"M8": [(0, 0, 40, 40)]}, size=(19000, 30000)))


def test_die_trial_gate_states(monkeypatch, tmp_path):
    text = stand_in(monkeypatch)
    P, smod = plan(), {"t": "m"}
    (tmp_path / "abstracts").mkdir()
    lef = tmp_path / "abstracts" / "m.lef"
    lef.write_text(text)
    assert D.block_metal_check(P, tmp_path, smod, None)["status"] == "UNVERIFIED"
    assert D.block_metal_check(P, tmp_path, smod, None, require=True)["status"] == "FAIL"
    maps = tmp_path / "maps"
    maps.mkdir()
    assert D.block_metal_check(P, tmp_path, smod, maps)["status"] == "UNVERIFIED"
    assert D.block_metal_check(P, tmp_path, smod, maps, require=True)["status"] == "FAIL"
    put(maps, bmap({"M8": [(100, 10000, 19000, 10040)]}))
    r = D.block_metal_check(P, tmp_path, smod, maps)
    assert r["status"] == "FAIL" and r["failed"] == ["t"]
    rec = {}
    lef.write_text(D.block_metal_obs(maps, "t", text, rec))
    assert rec["t"]["block_metal_obs"]["rects"] == {"M8": 1}
    assert D.block_metal_check(P, tmp_path, smod, maps)["status"] == "PASS"
    assert D.block_metal_obs(None, "t", text, {}) == text


def test_apply_rewrites_a_kit_copy(monkeypatch, tmp_path):
    text = stand_in(monkeypatch)
    (tmp_path / "in").mkdir()
    (tmp_path / "in" / "m.lef").write_text(text)
    (tmp_path / "plan.json").write_text(json.dumps(dict(partition_types={"t": dict(module="m")})))
    maps = tmp_path / "maps"
    maps.mkdir()
    put(maps, bmap({"M8": [(100, 10000, 19000, 10040)]}))
    rc = B.main(["apply", "--abstracts", str(tmp_path / "in"), "--plan", str(tmp_path / "plan.json"),
                 "--maps", str(maps), "--out", str(tmp_path / "out")])
    assert rc == 0 and (tmp_path / "in" / "m.lef").read_text() == text
    assert json.loads((tmp_path / "out" / "block_metal.json").read_text())["t"]["status"] == "PASS"
    assert B.main(["cover", "--lef", str(tmp_path / "in" / "m.lef"), str(maps / "t.bm.json.gz")]) == 1
    assert B.main(["cover", "--lef", str(tmp_path / "out" / "m.lef"), str(maps / "t.bm.json.gz")]) == 0


def test_orientations():
    assert B.orient_xy("R0", 3, 5) == (3, 5) and B.orient_xy("R180", 3, 5) == (-3, -5)
    assert B.orient_xy("MX", 3, 5) == (3, -5) and B.orient_xy("MY", 3, 5) == (-3, 5)
    assert B.orient_xy("R90", 3, 5) == (-5, 3) and B.orient_xy("MXR90", 3, 5) == (5, 3)


def test_above_mapped_layers():
    assert B.above_mapped("M10", B.LAYERS) and B.above_mapped("M13", B.LAYERS)
    assert not B.above_mapped("M9", B.LAYERS) and not B.above_mapped("V12", B.LAYERS) and not B.above_mapped("Pad", B.LAYERS)
    assert not B.above_mapped("M12", B.LAYERS + B.UPPER)
    assert B.above_mapped("M13", B.LAYERS + ("M10", "M11", "M12"))


def test_upper_layers_have_direction_and_pitch():
    for L in B.UPPER:
        assert L in B.PITCH
    assert "M12" in B.HORIZ and "M13" not in B.HORIZ and "M10" in B.HORIZ and "M11" not in B.HORIZ
    rs = B.compact([(0, 0, 5000, 360), (6000, 0, 9000, 360)], "M12", 200)
    assert rs == [(0, 0, 5000, 360), (6000, 0, 9000, 360)]
    rs = B.compact([(0, 0, 5000, 360), (5100, 0, 9000, 360)], "M12", 200)
    assert len(rs) == 1 and rs[0][2] == 9000
