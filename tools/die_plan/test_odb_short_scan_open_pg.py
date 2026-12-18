"""OPEN-PG 12-17 (REVIEW-R78 P4): a cell pin whose ITerm has no net is not a different-net short against its own supply rail.

hd_lep0N_w base 01914234146b: the 12-08 scanner (9c76f020, no standard-cell pins at all) read 0, the 12-10 scanner (6504cd16, PIN-SHORT-2
cell pins) read 29,676 "M1 VDD vs <open>" on 2 pairs (VDD, VSS).  Cause measured on that database: 21,588 POWER / GROUND ITerms of the
ECO filler / decap cells (FILLER_ECO_*) have no net (inserted after global_connect) and each was filed under the single owner "<open>",
so every filler pin read as a different net from the rail it lies on by design.  Fixed: such a pin is the supply net's metal.

Three layers: the owner rule itself (open_pin_net); load_odb on a fake block (always runs, no OpenROAD); and the real thing, a two-cell
LEF/DEF database scanned in the asap7lock image (skipped only when docker or the image is absent: the first two layers still guard)."""
import importlib.util
import json
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SRC = HERE / "odb_short_scan.py"


def _load(name="odb_short_scan_under_test"):
    spec = importlib.util.spec_from_file_location(name, SRC)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M = _load()


def test_open_pin_net_rule():
    pg = {"POWER": ["VDD"], "GROUND": ["VSS"]}
    assert M.open_pin_net("VDD", "POWER", pg) == "VDD"
    assert M.open_pin_net("VSS", "GROUND", pg) == "VSS"
    assert M.open_pin_net("VPWR", "POWER", pg) == "VDD"          # one supply of that type: the pin is on it
    assert M.open_pin_net("A", "SIGNAL", pg) == "<open>"          # a real unconnected signal pin stays its own owner
    two = {"POWER": ["VDD", "VDDH"], "GROUND": ["VSS"]}
    assert M.open_pin_net("VDDH", "POWER", two) == "VDDH"         # several: by name
    assert M.open_pin_net("VPWR", "POWER", two) is None           # several and no name match: not guessed
    assert M.open_pin_net("VDD", "POWER", {"POWER": [], "GROUND": []}) is None


# ---------------------------------------------------------------- load_odb on a fake block (the wiring, no OpenROAD)
class _Box:
    def __init__(self, layer, r):
        self.layer, self.r = layer, r

    def getTechLayer(self): return _Layer(self.layer)
    def isVia(self): return False
    def xMin(self): return self.r[0]
    def yMin(self): return self.r[1]
    def xMax(self): return self.r[2]
    def yMax(self): return self.r[3]


class _Layer:
    def __init__(self, n): self.n = n
    def getName(self): return self.n
    def getType(self): return "ROUTING"


class _MPin:
    def __init__(self, rects): self.rects = rects
    def getGeometry(self): return [_Box("M1", r) for r in self.rects]


class _MTerm:
    def __init__(self, name, sig, rects): self.name, self.sig, self.rects = name, sig, rects
    def getName(self): return self.name
    def getSigType(self): return self.sig
    def getMPins(self): return [_MPin(self.rects)]


class _Master:
    def __init__(self, terms): self.terms = terms
    def getName(self): return "CELL"
    def isBlock(self): return False
    def getMTerms(self): return self.terms
    def getWidth(self): return 540
    def getHeight(self): return 270


class _Net:
    def __init__(self, name, sig, swires=()):
        self.name, self.sig, self.sw = name, sig, list(swires)

    def getName(self): return self.name
    def getSigType(self): return self.sig
    def getWire(self): return None
    def getSWires(self): return self.sw


class _SWire:
    def __init__(self, rect): self.rect = rect
    def getWires(self): return [_Box("M1", self.rect)]


class _ITerm:
    def __init__(self, mterm, net): self.mterm, self.net = mterm, net
    def getMTerm(self): return self.mterm
    def getNet(self): return self.net


class _Inst:
    def __init__(self, name, master, x, iterms, orient="R0"):
        self.name, self.master, self.x, self.iterms, self.orient = name, master, x, iterms, orient

    def getName(self): return self.name
    def getMaster(self): return self.master
    def getITerms(self): return self.iterms
    def getOrient(self): return self.orient
    def getBBox(self): return types.SimpleNamespace(xMin=lambda: self.x, yMin=lambda: 0)


class _Block:
    def __init__(self, nets, insts): self.nets, self.insts = nets, insts
    def getName(self): return "fake"
    def getDefUnits(self): return 1000
    def getDieArea(self): return types.SimpleNamespace(xMin=lambda: 0, yMin=lambda: 0, xMax=lambda: 2000, yMax=lambda: 1000)
    def getBTerms(self): return []
    def getNets(self): return self.nets
    def getInsts(self): return self.insts


def _fake_odb(block):
    class Tech:
        def findLayer(self, n): return None
        def getLayers(self): return []

    class Db:
        def getChip(self): return types.SimpleNamespace(getBlock=lambda: block)
        def getTech(self): return Tech()

    o = types.ModuleType("odb")
    o.dbDatabase = types.SimpleNamespace(create=lambda: Db())
    o.read_db = lambda db, path: None
    for c in ("dbWirePath", "dbWirePathShape", "dbWirePathItr", "dbWireDecoder"):
        setattr(o, c, type(c, (), {"PATH": 0}))
    return o


def _scan_fake(monkeypatch, vss_pin_y=(230, 270), filler_net_vdd=None):
    """u0 (VDD, VSS connected) and filler f0 (supply ITerms with NO net) side by side under one M1 VDD rail and one VSS rail."""
    vdd, vss = _Net("VDD", "POWER", [_SWire((0, 0, 1080, 40))]), _Net("VSS", "GROUND", [_SWire((0, 230, 1080, 270))])
    mt_vdd, mt_vss = _MTerm("VDD", "POWER", [(0, 0, 540, 40)]), _MTerm("VSS", "GROUND", [(0, 230, 540, 270)])
    master = _Master([mt_vdd, mt_vss])
    u0 = _Inst("u0", master, 0, [_ITerm(mt_vdd, vdd), _ITerm(mt_vss, vss)])
    f0 = _Inst("f0", master, 540, [_ITerm(mt_vdd, filler_net_vdd), _ITerm(mt_vss, None)])
    block = _Block([vdd, vss], [u0, f0])
    monkeypatch.setitem(sys.modules, "odb", _fake_odb(block))
    S, dbu, stats, name = M.load_odb("fake.odb", macro=False)
    return M.scan(S, dbu), stats


def test_unconnected_supply_pins_on_their_own_rail_are_not_shorts(monkeypatch):
    rep, stats = _scan_fake(monkeypatch)
    assert rep["shorts"] == 0, rep["sites"]
    assert stats["open_pg_pins_mapped"] == 2 and stats["open_pg_pins_skipped"] == 0
    assert rep["shapes"] == 2 + 4          # the denominator: 2 rails + 4 cell pins, all examined


def test_supply_pin_on_the_other_rail_is_still_a_short(monkeypatch):
    # control: the filler's (net-less) VDD pin lies on the VSS rail.  Mapped to VDD it overlaps VSS: a real VDD/VSS short.
    vdd, vss = _Net("VDD", "POWER", [_SWire((0, 0, 1080, 40))]), _Net("VSS", "GROUND", [_SWire((0, 230, 1080, 270))])
    mt_vdd = _MTerm("VDD", "POWER", [(0, 230, 540, 270)])           # the pin geometry itself sits on the VSS rail
    master = _Master([mt_vdd])
    f0 = _Inst("f0", master, 540, [_ITerm(mt_vdd, None)])
    monkeypatch.setitem(sys.modules, "odb", _fake_odb(_Block([vdd, vss], [f0])))
    S, dbu, stats, _ = M.load_odb("fake.odb", macro=False)
    rep = M.scan(S, dbu)
    assert rep["shorts"] == 1 and {rep["sites"][0]["a"], rep["sites"][0]["b"]} == {"VDD", "VSS"}


def test_open_signal_pin_still_reads_as_open(monkeypatch):
    vdd = _Net("VDD", "POWER", [_SWire((0, 0, 1080, 40))])
    mt = _MTerm("Y", "SIGNAL", [(0, 0, 540, 40)])                   # an unconnected output pin with VDD metal over it
    f0 = _Inst("f0", _Master([mt]), 0, [_ITerm(mt, None)])
    monkeypatch.setitem(sys.modules, "odb", _fake_odb(_Block([vdd], [f0])))
    S, dbu, stats, _ = M.load_odb("fake.odb", macro=False)
    rep = M.scan(S, dbu)
    assert rep["shorts"] == 1 and {rep["sites"][0]["a"], rep["sites"][0]["b"]} == {"VDD", "<open>"}
    assert stats["open_signal_pins"] == 1


def test_ambiguous_supply_pin_is_skipped_and_counted_not_guessed(monkeypatch):
    nets = [_Net("VDD", "POWER", [_SWire((0, 0, 1080, 40))]), _Net("VDDH", "POWER")]
    mt = _MTerm("VPWR", "POWER", [(0, 0, 540, 40)])
    f0 = _Inst("f0", _Master([mt]), 0, [_ITerm(mt, None)])
    monkeypatch.setitem(sys.modules, "odb", _fake_odb(_Block(nets, [f0])))
    S, dbu, stats, _ = M.load_odb("fake.odb", macro=False)
    assert stats["open_pg_pins_skipped"] == 1 and stats["open_pg_pins_mapped"] == 0
    assert M.scan(S, dbu)["shorts"] == 0


# ---------------------------------------------------------------- the real database API (asap7lock image)
IMAGE = "openroad/orfs:asap7lock"
OR_BIN = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"

LEF = """VERSION 5.8 ;
UNITS
  DATABASE MICRONS 1000 ;
END UNITS
MANUFACTURINGGRID 0.001 ;
LAYER M1
  TYPE ROUTING ;
  DIRECTION HORIZONTAL ;
  PITCH 0.054 ;
  WIDTH 0.018 ;
  SPACING 0.018 ;
END M1
LAYER V1
  TYPE CUT ;
END V1
LAYER M2
  TYPE ROUTING ;
  DIRECTION VERTICAL ;
  PITCH 0.054 ;
  WIDTH 0.018 ;
  SPACING 0.018 ;
END M2
SITE core
  CLASS CORE ;
  SIZE 0.054 BY 0.27 ;
END core
MACRO CELL
  CLASS CORE ;
  ORIGIN 0 0 ;
  SIZE 0.54 BY 0.27 ;
  SITE core ;
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M1 ;
        RECT 0 0 0.54 0.04 ;
    END
  END VDD
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M1 ;
        RECT 0 0.23 0.54 0.27 ;
    END
  END VSS
END CELL
END LIBRARY
"""


def _def(f0_orient):
    return """VERSION 5.8 ;
DESIGN top ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 2000 1000 ) ;
COMPONENTS 2 ;
 - u0 CELL + PLACED ( 0 0 ) N ;
 - f0 CELL + PLACED ( 540 %s ) %s ;
END COMPONENTS
SPECIALNETS 2 ;
 - VDD ( u0 VDD ) + USE POWER + ROUTED M1 40 ( 0 20 ) ( 1080 20 ) ;
 - VSS ( u0 VSS ) + USE GROUND + ROUTED M1 40 ( 0 250 ) ( 1080 250 ) ;
END SPECIALNETS
END DESIGN
""" % ("0", f0_orient)


def _docker_ready():
    if not shutil.which("docker"):
        return False
    r = subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True)
    return r.returncode == 0


needs_image = pytest.mark.skipif(not _docker_ready(), reason="docker image %s absent: the fake-block tests above still guard the owner rule" % IMAGE)


def _run_real(tmp_path, orient, script=SRC):
    (tmp_path / "t.lef").write_text(LEF)
    (tmp_path / "t.def").write_text(_def(orient))
    (tmp_path / "mk.tcl").write_text("read_lef /w/t.lef\nread_def /w/t.def\nwrite_db /w/t.odb\n")
    base = ["docker", "run", "--rm", "--network", "none", "-v", "%s:/w" % tmp_path, "-v", "%s:/t:ro" % Path(script).parent]
    subprocess.run(base + [IMAGE, OR_BIN, "-no_init", "-exit", "/w/mk.tcl"], check=True, capture_output=True)
    r = subprocess.run(base + ["-e", "OT_SHORT_SCAN_ARGS=/w/t.odb --out /w/o.json --allow-unrouted", IMAGE, OR_BIN, "-no_init", "-python",
                               "-exit", "/t/" + Path(script).name], capture_output=True, text=True)
    return json.loads((tmp_path / "o.json").read_text()), r.stdout


@needs_image
def test_real_database_unconnected_filler_on_rail_reads_zero(tmp_path):
    rep, out = _run_real(tmp_path, "N")
    assert rep["shapes"] == 6                       # 2 rails + 4 cell pins really examined
    assert rep["stats"]["cell_pin_shapes"] == 4 and rep["stats"]["open_pg_pins_mapped"] == 2
    assert rep["shorts"] == 0, out


@needs_image
def test_real_database_filler_flipped_onto_wrong_rail_is_a_short(tmp_path):
    rep, out = _run_real(tmp_path, "FS")            # flipped: its VDD pin lands on the VSS rail
    assert rep["shorts"] >= 1 and {"VDD", "VSS"} <= {rep["sites"][0]["a"], rep["sites"][0]["b"]}, out
