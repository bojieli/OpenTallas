"""block_metal.extract() itself, against a fake `odb` module (a routed block with wire shapes and via boxes): the error for metal
above the last mapped layer, --allow-unmapped, the via-box clause, the output layers of the map and of the raw file, the readers
of M10-M13.  (No openroad needed; the fake models only what extract() calls.)"""
import gzip
import json
import sys
import types

import pytest

import block_metal as B


class Lay:
    def __init__(self, i, name):
        self.i, self.name = i, name

    def getId(self):
        return self.i

    def getName(self):
        return self.name


LAY = {n: Lay(i, n) for i, n in enumerate(["M%d" % k for k in range(1, 15)], 1)}


class Box:
    def __init__(self, layer, x0, y0, x1, y1):
        self.l, self.r = LAY[layer], (x0, y0, x1, y1)

    def getTechLayer(self):
        return self.l

    def xMin(self): return self.r[0]
    def yMin(self): return self.r[1]
    def xMax(self): return self.r[2]
    def yMax(self): return self.r[3]


class Via:
    def __init__(self, i, boxes):
        self.i, self.boxes = i, boxes

    def getId(self):
        return self.i

    def getBoxes(self):
        return self.boxes


class Shape(Box):
    def __init__(self, layer=None, rect=None, via=None, xy=None):
        if via is None:
            super().__init__(layer, *rect)
        self.via, self.xy = via, xy

    def isVia(self):
        return self.via is not None

    def getTechVia(self):
        return self.via

    def getViaXY(self):
        return self.xy


class Net:
    def __init__(self, shapes):
        self.shapes = shapes

    def getSigType(self): return "SIGNAL"
    def getBTerms(self): return []
    def getSWires(self): return []
    def getWire(self): return self


class Obs:
    def __init__(self, layer, r):
        self.b = Box(layer, *r)

    def getBBox(self):
        return self.b


class Block:
    def __init__(self, nets, obs=()):
        self.nets, self.obs = nets, list(obs)

    def getDbUnitsPerMicron(self): return 1000
    def getDieArea(self): return Box("M1", 0, 0, 40000, 40000)
    def getNets(self): return self.nets
    def getInsts(self): return []
    def getObstructions(self): return self.obs
    def getName(self): return "top"


def fake_odb(nets, obs=()):
    m = types.ModuleType("odb")
    blk = Block(nets, obs)
    db = types.SimpleNamespace(getChip=lambda: types.SimpleNamespace(getBlock=lambda: blk), getTech=lambda: None)
    m.dbDatabase = types.SimpleNamespace(create=lambda: db)
    m.read_db = lambda d, path: None

    class Dec:
        END_DECODE, POINT, POINT_EXT, RECT = 0, 1, 2, 3

        def begin(self, w): pass
        def next(self): return self.END_DECODE
    m.dbWireDecoder = Dec

    class Itr:
        def begin(self, w): self.n = list(w.shapes); self.g = False

        def getNextPath(self, path):
            if self.g:
                return False
            self.g = True
            return True

        def getNextShape(self, ps):
            if not self.n:
                return False
            ps.shape = self.n.pop(0)
            return True
    m.dbWirePathItr, m.dbWirePath, m.dbWirePathShape = Itr, lambda: None, lambda: types.SimpleNamespace(shape=None)
    return m


WIRES = [Net([Shape("M8", (1000, 1000, 9000, 1064))]), Net([Shape("M10", (2000, 2000, 9000, 2124))]),
         Net([Shape("M12", (3000, 3000, 9000, 3720))])]
# the only metal above M9: the M10 landing box of a VIAM9_M10 (and its M9 box)
VIA_ONLY = [Net([Shape("M8", (1000, 1000, 9000, 1064))]),
            Net([Shape(via=Via(1, [Box("M9", -32, -32, 32, 32), Box("M10", -62, -62, 62, 62)]), xy=(5000, 5000))])]
ALL = ",".join("M%d" % k for k in range(4, 14))


@pytest.fixture
def run(tmp_path, monkeypatch):
    db = tmp_path / "x.odb"
    db.write_bytes(b"odb")

    def go(nets, *args, raw=False, obs=()):
        monkeypatch.setitem(sys.modules, "odb", fake_odb(nets, obs))
        out, rp = tmp_path / "t.bm.json.gz", tmp_path / "t.raw.gz"
        for f in (out, rp):
            f.unlink(missing_ok=True)
        argv = ["extract", "--odb", str(db), "--type", "t", "--out", str(out)] + list(args) + (["--raw", str(rp)] if raw else [])
        return B.main(argv), out, rp
    return go


def test_default_layers_refuse_metal_above_m9_and_name_the_counts(run):
    with pytest.raises(ValueError) as e:
        run(WIRES)
    s = str(e.value)
    assert "above the last mapped layer M9" in s and "'M10': 1" in s and "'M12': 1" in s and "M8" not in s.split("{")[-1]


def test_error_writes_no_map(run, tmp_path):
    with pytest.raises(ValueError):
        run(WIRES, raw=True)
    assert not (tmp_path / "t.bm.json.gz").exists() and not (tmp_path / "t.raw.gz").exists()


def test_layers_m4_to_m13_map_has_the_upper_metal_and_the_raw_file_too(run):
    rc, out, rp = run(WIRES, "--layers", ALL, raw=True)
    assert rc == 0
    d = B.load_map(out)
    assert B.map_layers(d) == ("M8", "M10", "M12") and B.layer_rects(d, "M10") and all(r[0] >= 2000 and r[2] <= 9000 for r in B.layer_rects(d, "M10"))
    ports, raw = B.load_raw(rp)
    assert list(raw) == ["M%d" % k for k in range(4, 14)]
    assert sum(len(a) for a in raw["M10"]) == 5 and sum(len(a) for a in raw["M12"]) == 5 and sum(len(a) for a in raw["M13"]) == 0


def test_allow_unmapped_drops_the_upper_metal_knowingly(run):
    rc, out, _ = run(WIRES, "--allow-unmapped")
    assert rc == 0
    d = B.load_map(out)
    assert B.map_layers(d) == ("M8",) and "M10" not in d["layers"]


def test_a_via_landing_above_m9_alone_is_counted(run):
    """the `or above_mapped(...)` clause of via_boxes: no wire on M10, only the M10 box of a via"""
    with pytest.raises(ValueError, match="'M10': 1"):
        run(VIA_ONLY)
    rc, out, _ = run(VIA_ONLY, "--layers", ",".join("M%d" % k for k in range(4, 11)))
    assert rc == 0 and B.layer_rects(B.load_map(out), "M10")


def test_the_output_layers_are_the_requested_ones_not_the_fixed_ones(run):
    with pytest.raises(ValueError) as e:                 # M12 is above M10
        run(WIRES, "--layers", "M4,M5,M6,M7,M8,M9,M10")
    assert "'M12': 1" in str(e.value) and "'M10'" not in str(e.value).split("layer M10")[-1]
    rc, out, rp = run(WIRES, "--layers", "M8,M10,M12", raw=True)
    assert rc == 0 and B.map_layers(B.load_map(out)) == ("M8", "M10", "M12") and list(B.load_raw(rp)[1]) == ["M8", "M10", "M12"]


def test_a_routing_obstruction_above_the_mapped_top_is_unmapped_too(run):
    """only an OBS on M10 (no metal above M9): error by default, kept in route_obs with --layers M4..M10, dropped by --allow-unmapped"""
    obs = [Obs("M10", (100, 100, 900, 900))]
    with pytest.raises(ValueError, match="'M10': 1"):
        run(VIA_ONLY[:1], obs=obs)
    rc, out, _ = run(VIA_ONLY[:1], "--layers", ",".join("M%d" % k for k in range(4, 11)), obs=obs)
    assert rc == 0 and B.load_map(out)["route_obs"]["M10"] == [100, 100, 900, 900]
    rc, out, _ = run(VIA_ONLY[:1], "--allow-unmapped", obs=obs)
    assert rc == 0 and "M10" not in B.load_map(out).get("route_obs", {})


# ---- readers: a map / raw file with M10-M13 is read, or refused, never dropped --------------------------------------------

LEF = """MACRO m
  SIZE 40.000 BY 40.000 ;
  OBS
  END
END m
"""


def umap(layers=("M8", "M10", "M12")):
    return dict(schema=B.SCHEMA, type="t", odb="x", odb_sha256="0" * 64, size_nm=[40000, 40000], origin_nm=[0, 0], gap_nm=B.GAP_NM,
                layers={L: dict(rects=[5000, 5000, 6000, 5200]) for L in layers})


def test_add_obs_and_gate_read_the_upper_layers_by_default():
    text, st = B.add_obs(LEF, umap())
    assert set(st) == {"M8", "M10", "M12"} and "LAYER M12 ;" in text
    g = B.gate(LEF, umap())
    assert not g["ok"] and set(g["uncovered"]) == {"M8", "M10", "M12"}
    assert B.gate(text, umap())["ok"]


def test_explicit_layers_that_leave_map_metal_unread_refuse():
    for fn in (B.add_obs, B.gate):
        with pytest.raises(ValueError, match=r"\['M10', 'M12'\]"):
            fn(LEF, umap(), layers=B.LAYERS)
    assert B.gate(LEF, umap(("M8",)), layers=B.LAYERS)["uncovered"]          # an M4-M9 map still works with M4-M9


def test_load_raw_reads_every_file_layer_and_refuses_a_missing_one(tmp_path):
    hdr = dict(ports=[], classes=list(B.CLASSES), layers={"M6": [5, 0, 0, 0], "M10": [0, 5, 0, 0]}, itemsize=4)
    import array
    p = tmp_path / "r.gz"
    with gzip.open(p, "wb") as fh:
        b = json.dumps(hdr).encode()
        fh.write(len(b).to_bytes(8, "little") + b)
        fh.write(array.array("i", [1, 2, 3, 4, 0]).tobytes() + array.array("i", [6, 7, 8, 9, 1]).tobytes())
    _, raw = B.load_raw(p)
    assert list(raw) == ["M6", "M10"] and list(raw["M10"][1]) == [6, 7, 8, 9, 1] and list(raw["M6"][0]) == [1, 2, 3, 4, 0]
    assert list(B.load_raw(p, layers=("M10",))[1]) == ["M10"]
    with pytest.raises(ValueError, match="M4"):
        B.load_raw(p, layers=("M4",))


def test_die_trial_bay_columns_use_the_map_layers(tmp_path, monkeypatch):
    import die_trial as D
    import clock_bay_openings as BO
    seen = {}
    monkeypatch.setattr(D, "BAY_MAPS", {"t": "bm"}, raising=False)
    monkeypatch.setattr(BO, "Columns", lambda m, blk, n=2: seen.setdefault("blk", blk))
    with gzip.open(tmp_path / "t.bm.json.gz", "wt") as fh:
        json.dump(umap(), fh)
    D.bay_columns(str(tmp_path))
    assert set(seen["blk"]) == {"M8", "M10", "M12"}


def test_layer_tables_agree_with_the_stack13_tech_lef():
    """direction, pitch and pin clearance of M4-M13 against physical/common_flow/stack13/stack13.lef (the source of the numbers)"""
    import os
    import re
    lef = open(os.path.join(os.path.dirname(__file__), "..", "..", "physical", "common_flow", "stack13", "stack13.lef")).read()
    for n in range(4, 14):
        L = "M%d" % n
        blk = re.search(r"(?ms)^LAYER %s\s*$(.*?)^END %s\s*$" % (L, L), lef).group(1)
        assert (re.search(r"DIRECTION (\w+)", blk).group(1) == "HORIZONTAL") == (L in B.HORIZ), L
        assert round(float(re.search(r"PITCH ([\d.]+)", blk).group(1)) * 1000) == B.PITCH[L], L
        sp = re.search(r"SPACING ([\d.]+)", blk)
        mn = round(float(sp.group(1)) * 1000) if sp else round(float(re.search(r"WIDTH 0\.0 ([\d.]+)", blk).group(1)) * 1000)
        assert B.PIN_CLEAR_NM[L] == mn, (L, mn)
