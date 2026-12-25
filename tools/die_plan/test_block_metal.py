"""block_metal / die_trial abstract-truth gate (DIE-INTEG ABSOBS)."""
import gzip
import sys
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


# ---- extract() on a fake odb module: the above-mapped-layer guard is exercised through the real function ----------------
class _L:
    def __init__(self, i, n):
        self.i, self.n = i, n

    def getId(self):
        return self.i

    def getName(self):
        return self.n


class _Box:
    def __init__(self, layer, r):
        self.layer, self.r = layer, r

    def getTechLayer(self):
        return self.layer

    xMin = property(lambda s: (lambda: s.r[0]))
    yMin = property(lambda s: (lambda: s.r[1]))
    xMax = property(lambda s: (lambda: s.r[2]))
    yMax = property(lambda s: (lambda: s.r[3]))


class _Shape(_Box):
    def __init__(self, layer, r, via=None):
        super().__init__(layer, r)
        self.via = via

    def isVia(self):
        return self.via is not None

    def getTechVia(self):
        return self.via

    def getViaXY(self):
        return (self.r[0], self.r[1])


class _Via:
    def __init__(self, i, boxes):
        self.i, self.boxes = i, boxes

    def getId(self):
        return self.i

    def getBoxes(self):
        return self.boxes


class _SWire:
    def __init__(self, shapes):
        self.shapes = shapes

    def getWires(self):
        return self.shapes


class _Net:
    def __init__(self, shapes):
        self.shapes = shapes

    def getSigType(self):
        return "SIGNAL"

    def getBTerms(self):
        return []

    def getSWires(self):
        return [_SWire(self.shapes)]

    def getWire(self):
        return None


class _Die:
    def xMin(self): return 0
    def yMin(self): return 0
    def xMax(self): return 100000
    def yMax(self): return 100000


class _Obs:
    def __init__(self, box):
        self.box = box

    def getBBox(self):
        return self.box


class _Block:
    def __init__(self, nets, obs=()):
        self.nets = nets
        self.obs = list(obs)

    def getDbUnitsPerMicron(self): return 1000
    def getDieArea(self): return _Die()
    def getNets(self): return self.nets
    def getInsts(self): return []
    def getObstructions(self): return [_Obs(b) for b in self.obs]
    def getName(self): return "fake"


def fake_odb(shapes_by_net, obs=None):
    import types
    layers = {n: _L(i, n) for i, n in enumerate(["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11", "M12", "M13"])}
    block = _Block([_Net(sh(layers)) for sh in shapes_by_net], obs(layers) if obs else ())

    class Db:
        def getChip(self): return types.SimpleNamespace(getBlock=lambda: block)
        def getTech(self): return None

    class Dec:
        END_DECODE, POINT, POINT_EXT, RECT = 0, 1, 2, 3

    m = types.ModuleType("odb")
    m.dbDatabase = types.SimpleNamespace(create=lambda: Db())
    m.read_db = lambda db, path: db
    m.dbWireDecoder, m.dbWirePathItr, m.dbWirePath, m.dbWirePathShape = Dec, object, object, object
    return m, layers


def run_extract(monkeypatch, tmp_path, shapes, obs=None, **kw):
    m, layers = fake_odb([lambda L, s=shapes: s(L)], obs)
    monkeypatch.setitem(sys.modules, "odb", m)
    f = tmp_path / "x.odb"
    f.write_bytes(b"odb")
    out = tmp_path / "m.bm.json.gz"
    B.extract(str(f), "t", str(out), **kw)
    return B.load_map(str(out))


def test_extract_wire_above_mapped_layer_raises_and_allow_drops_it(monkeypatch, tmp_path):
    wire = lambda L: [_Shape(L["M10"], (0, 0, 5000, 124))]
    with pytest.raises(ValueError, match="above the last mapped layer M9.*M10"):
        run_extract(monkeypatch, tmp_path, wire)
    m = run_extract(monkeypatch, tmp_path, wire, allow_unmapped=True)
    assert "M10" not in m["layers"]


def test_extract_via_box_above_mapped_layer_raises(monkeypatch, tmp_path):
    def via(L):
        v = _Via(1, [_Box(L["M9"], (0, 0, 100, 100)), _Box(L["M10"], (0, 0, 100, 100))])
        return [_Shape(None, (500, 500, 600, 600), via=v)]
    with pytest.raises(ValueError, match="M10"):
        run_extract(monkeypatch, tmp_path, via)


def test_extract_mapped_with_layers_keeps_m10_and_raw_roundtrip(monkeypatch, tmp_path):
    wire = lambda L: [_Shape(L["M10"], (0, 0, 5000, 124)), _Shape(L["M9"], (0, 0, 5000, 80))]
    lays = B.LAYERS + ("M10",)
    m = run_extract(monkeypatch, tmp_path, wire, mapped=lays, raw_path=str(tmp_path / "r.gz"))
    assert "M10" in m["layers"] and "M9" in m["layers"]
    ports, raw = B.load_raw(str(tmp_path / "r.gz"))
    assert set(raw) == set(lays) and len(raw["M10"][0]) == 5


def test_extract_in_range_database_unchanged(monkeypatch, tmp_path):
    m = run_extract(monkeypatch, tmp_path, lambda L: [_Shape(L["M8"], (0, 0, 5000, 80))])
    assert set(m["layers"]) == {"M8"}


def test_extract_obstruction_above_mapped_top_is_unmapped_and_mapped_with_layers(monkeypatch, tmp_path):
    ok = lambda L: [_Shape(L["M8"], (0, 0, 5000, 80))]
    obs = lambda L: [_Box(L["M10"], (0, 0, 9000, 9000))]
    with pytest.raises(ValueError, match="above the last mapped layer M9.*M10"):
        run_extract(monkeypatch, tmp_path, ok, obs)
    m = run_extract(monkeypatch, tmp_path, ok, obs, allow_unmapped=True)
    assert "M10" not in m["route_obs"]
    m = run_extract(monkeypatch, tmp_path, ok, obs, mapped=B.LAYERS + ("M10",))
    assert m["route_obs"]["M10"] == [0, 0, 9000, 9000]


LEF_NO_M3 = """MACRO t
  SIZE 20 BY 30 ;
  PIN p
    PORT
      LAYER M3 ;
        RECT 6.000 6.000 6.020 7.000 ;
    END
  END p
  OBS
    LAYER M8 ;
      RECT 0.000 0.000 1.000 1.000 ;
  END
END t
END LIBRARY
"""


def test_m3_is_mapped_for_the_halo_check_but_never_written_as_obs():
    # DIE-S81 12-23 (PR-REVIEW-4: the old test sat inside the blanket and proved nothing): an abstract WITHOUT an M3 blanket,
    # a map with M3 far from the pin: add_obs must still write no M3 (CHECK_ONLY); with the layer asked for it is written
    assert "M3" in B.LAYERS and "M3" in B.CHECK_ONLY and B.PITCH["M3"] == 36
    m = bmap({"M3": [(10000, 10000, 10040, 14000)], "M8": [(6000, 6000, 12000, 6040)]})
    new, st = B.add_obs(LEF_NO_M3, m)
    assert "M3" not in st and "M8" in st and "M3" not in B.lef_parts(new)[2]
    new3, st3 = B.add_obs(LEF_NO_M3, m, layers=("M3", "M8"))
    assert st3.get("M3") == 1 and B.lef_parts(new3)[2]["M3"] == [(10000, 10000, 10040, 14000)]


def test_m3_pin_window_is_one_min_spacing():
    # a map M3 rect 10 nm from the abstract's M3 pin is cut back by the 18 nm pin window; one 30 nm away is kept whole
    assert B.PIN_CLEAR_NM["M3"] == 18
    m = bmap({"M3": [(6030, 6000, 6070, 7000), (6040, 6000, 6080, 7000), (6100, 6000, 6140, 7000)]})
    new, st = B.add_obs(LEF_NO_M3, m, layers=("M3",))
    obs = B.lef_parts(new)[2]["M3"]
    assert (6100, 6000, 6140, 7000) in obs                          # clear of the window: whole
    assert all(r[0] >= 6038 for r in obs if r[0] < 6100)             # pin right edge 6020 + 18: nothing inside the window
    assert not any(r[0] < 6038 and r[2] > 6020 for r in obs)


def test_gate_checks_m3_covered_ok_uncovered_red():
    # DIE-S81 12-23 (COORD): gate() now reads M3 from the map: a map M3 rect inside the abstract's M3 OBS passes, one outside fails
    lef = LEF_NO_M3.replace("RECT 0.000 0.000 1.000 1.000 ;", "RECT 0.000 0.000 1.000 1.000 ;\n    LAYER M3 ;\n      RECT 10.000 10.000 10.100 14.000 ;")
    covered = bmap({"M3": [(10000, 10000, 10040, 14000)]})
    uncovered = bmap({"M3": [(15000, 10000, 15040, 14000)]})
    assert B.gate(lef, covered)["ok"]
    bad = B.gate(lef, uncovered)
    assert not bad["ok"] and set(bad["uncovered"]) == {"M3"}


def test_m3_residue_writes_only_the_uncovered_part_and_the_gate_then_passes():
    # DIE-HEAD 12-23 (kit 2h): the abstract's M3 OBS is coarse; real M3 sticks out of it by slivers.  residue=True writes just those, off writes nothing
    lef = LEF_NO_M3.replace("RECT 0.000 0.000 1.000 1.000 ;", "RECT 0.000 0.000 1.000 1.000 ;\n    LAYER M3 ;\n      RECT 10.000 10.000 10.100 14.000 ;")
    m = bmap({"M3": [(10000, 10000, 10110, 14000)], "M8": [(6000, 6000, 12000, 6040)]})        # 10 nm sliver sticks out on the right of the OBS rect
    assert not B.gate(lef, m)["ok"]
    off, st_off = B.add_obs(lef, m)
    assert "M3" not in st_off and not B.gate(off, m)["ok"]                                       # default unchanged: no M3 written, gate still red
    on, st_on = B.add_obs(lef, m, residue=True)
    assert st_on["M3"] == 1 and B.lef_parts(on)[2]["M3"][-1] == (10101, 10000, 10110, 14000)    # the sliver (the OBS grown 1 nm, as gate() reads it), not the whole rect
    assert B.gate(on, m)["ok"]


def test_m3_residue_writes_nothing_when_the_blanket_covers_and_never_touches_explicit_layers():
    lef = LEF_NO_M3.replace("RECT 0.000 0.000 1.000 1.000 ;", "RECT 0.000 0.000 1.000 1.000 ;\n    LAYER M3 ;\n      RECT 10.000 10.000 10.100 14.000 ;")
    m = bmap({"M3": [(10000, 10000, 10040, 14000)]})
    assert B.add_obs(lef, m, residue=True)[1] == {}
    m2 = bmap({"M3": [(10000, 10000, 10110, 14000)]})
    new, st = B.add_obs(lef, m2, layers=("M3",), residue=True)                                    # an explicit layers list keeps its old meaning (whole rects)
    assert (10000, 10000, 10110, 14000) in B.lef_parts(new)[2]["M3"]            # not cut back by the existing OBS
