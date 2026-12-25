"""REVIEW-C 12-16 (PR #100): the macro-pin CONTACT check is tested where it is wired, not only in its judge.

test_macro_pin_contact.py drives judge_contacts() with hand-set `hit` flags, so it agrees with the judge and says nothing about
the scanner that sets them.  Here the real load_odb() / macro_contacts() / put() path runs over a fake `odb` module (a routed net,
a block master with pin metal), then main() --fail-exit, signoff.short_scan_result() and the cached-scan reuse rule are driven
with the record the scan produced.  Each test is written so that breaking the named line of the source turns it red.
    python3 -m pytest -q tools/die_plan/test_macro_pin_contact_scan.py"""
import json
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odb_short_scan as O  # noqa: E402
import signoff as SO  # noqa: E402

PIN = ("M5", (15108, 30000, 15156, 30480))           # the genuine stub, macro-local nm
OFF = (900000, 900000, 900100, 900100)               # nowhere near it
ORIGIN = (100000, 200000)                            # the instance is NOT at the origin: place_rect has to add this
PLACED = (PIN[1][0] + ORIGIN[0], PIN[1][1] + ORIGIN[1], PIN[1][2] + ORIGIN[0], PIN[1][3] + ORIGIN[1])


class _Named:
    def __init__(self, name):
        self.name = name

    def getName(self):
        return self.name

    def getType(self):
        return "ROUTING"


class _Rect:
    def __init__(self, layer, r, via=None):
        self.layer, self.r, self.via = _Named(layer) if layer else None, r, via

    def xMin(self): return self.r[0]
    def yMin(self): return self.r[1]
    def xMax(self): return self.r[2]
    def yMax(self): return self.r[3]
    def isVia(self): return self.via is not None
    def getTechLayer(self): return self.layer
    def getTechVia(self): return self.via
    def getVia(self): return None


class _Via(_Named):
    """a via whose layer boxes sit far from their own origin and differ in x and y, so the lower-left subtraction in via_boxes
    matters: relative to the lowest corner (990, 1990) the M5 cut is (10, 10, 58, 58) and the M6 landing (0, 0, 68, 68)"""
    def getBoxes(self):
        return [_Rect("M5", (1000, 2000, 1048, 2048)), _Rect("M6", (990, 1990, 1058, 2058))]


class _MPin:
    def __init__(self, geo): self.geo = geo
    def getGeometry(self): return self.geo


class _MTerm(_Named):
    def __init__(self, name, sig, geo):
        super().__init__(name)
        self.sig, self.pins = sig, [_MPin(geo)]

    def getSigType(self): return self.sig
    def getMPins(self): return self.pins


class _Master(_Named):
    def __init__(self, name, block, terms):
        super().__init__(name)
        self.block, self.terms = block, terms

    def isBlock(self): return self.block
    def getMTerms(self): return self.terms
    def getObstructions(self): return []
    def getWidth(self): return 30240
    def getHeight(self): return 60480


class _BBox:
    def __init__(self, origin): self.o = origin
    def xMin(self): return self.o[0]
    def yMin(self): return self.o[1]


class _ITerm:
    def __init__(self, mterm, net): self.mterm, self.net = mterm, net
    def getMTerm(self): return self.mterm
    def getNet(self): return self.net


class _Inst(_Named):
    def __init__(self, name, master, nets, origin=ORIGIN, orient="R0"):
        super().__init__(name)
        self.master, self.origin, self.orient = master, origin, orient
        self.iterms = [_ITerm(t, nets.get(t.getName())) for t in master.terms]

    def getMaster(self): return self.master
    def getITerms(self): return self.iterms
    def getBBox(self): return _BBox(self.origin)
    def getOrient(self): return self.orient


class _Net(_Named):
    def __init__(self, name, shapes=None):
        super().__init__(name)
        self.wire = types.SimpleNamespace(shapes=shapes, length=lambda: 1) if shapes is not None else None

    def getWire(self): return self.wire
    def getSigType(self): return "SIGNAL"
    def getSWires(self): return []


class _Block:
    def __init__(self, nets, insts):
        self.nets, self.insts = nets, insts

    def getNets(self): return self.nets
    def getInsts(self): return self.insts
    def getBTerms(self): return []
    def getDefUnits(self): return 1000
    def getName(self): return "blk"
    def getDieArea(self): return types.SimpleNamespace(xMin=lambda: 0, yMin=lambda: 0, xMax=lambda: 1000000, yMax=lambda: 1000000)


def fake_odb(block):
    class Itr:
        def begin(self, w): self.left = list(w.shapes)
        def getNextPath(self, path):
            first, self.left_paths = getattr(self, "left_paths", True), False
            return bool(first and self.left)
        def getNextShape(self, pshape):
            if not self.left:
                return False
            pshape.shape = self.left.pop(0)
            return True

    class Dec:
        PATH, END_DECODE, RECT = 1, 2, 3
        def begin(self, w): self.ops = iter((self.PATH, self.END_DECODE))
        def next(self): return next(self.ops)
        def getWireType(self): return "FIXED"

    mod = types.ModuleType("odb")
    mod.dbDatabase = types.SimpleNamespace(create=lambda: types.SimpleNamespace(
        getChip=lambda: types.SimpleNamespace(getBlock=lambda: block),
        getTech=lambda: types.SimpleNamespace(getLayers=lambda: [], findLayer=lambda n: None)))
    mod.read_db = lambda db, path: None
    mod.dbWirePath = types.SimpleNamespace
    mod.dbWirePathShape = types.SimpleNamespace
    mod.dbWirePathItr = Itr
    mod.dbWireDecoder = Dec
    return mod


def scan(monkeypatch, wire, signal_pins=(PIN,), extra_nets=(), master_block=True, connected=True, sigtype="SIGNAL", orient="R0"):
    """load_odb over one block macro whose pin `clk` sits on net clk_tree; `wire` = the routed shapes of clk_tree (None: unrouted)"""
    geo = [_Rect(ln, r) for ln, r in signal_pins]
    clk = _MTerm("clk", sigtype, geo)
    vdd = _MTerm("VDD", "POWER", [_Rect("M5", (0, 0, 30240, 60))])
    master = _Master("MAC", master_block, [clk, vdd])
    net = _Net("clk_tree", wire)
    inst = _Inst("u_mac", master, {"clk": net} if connected else {}, orient=orient)
    monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net, *extra_nets], [inst])))
    S, dbu, stats, name = O.load_odb("x.odb")
    return stats


def wire_on(layer, r):
    return [_Rect(layer, r)]


def test_a_wire_that_lands_on_the_pin_reads_as_contact(monkeypatch):
    c = scan(monkeypatch, wire_on("M5", PLACED))["macro_pin_contact"]
    assert c["checked"] == 1 and c["open_no_contact"] == 0 and c["connected_pins"] == 1 and c["wired_nets"] == 1


def test_a_wire_far_from_the_pin_is_an_open(monkeypatch):
    """breaks if the hit flag is never set True (every connected pin reads open) or is always True (nothing reads open)"""
    c = scan(monkeypatch, wire_on("M5", OFF))["macro_pin_contact"]
    assert c["checked"] == 1 and c["open_no_contact"] == 1
    assert c["first"] == [dict(inst="u_mac", pin="clk", net="clk_tree")]


def test_a_wire_on_the_wrong_layer_is_an_open(monkeypatch):
    """breaks if the layer match in the overlap test is dropped"""
    c = scan(monkeypatch, wire_on("M6", PLACED))["macro_pin_contact"]
    assert c["open_no_contact"] == 1


def test_a_non_metal_pin_geometry_is_not_a_pin_to_reach(monkeypatch):
    """breaks if macro_contacts' `startswith("M")` pin-layer filter is dropped: a pin that also carries a V5 (cut) rectangle,
    reached only on that rectangle, is still an open -- the metal rectangle is what a wire must land on"""
    cut = (PIN[1][0] + 5000, PIN[1][1], PIN[1][2] + 5000, PIN[1][3])
    cut_placed = (cut[0] + ORIGIN[0], cut[1] + ORIGIN[1], cut[2] + ORIGIN[0], cut[3] + ORIGIN[1])
    c = scan(monkeypatch, wire_on("V5", cut_placed), signal_pins=(PIN, ("V5", cut)))["macro_pin_contact"]
    assert c["checked"] == 1 and c["open_no_contact"] == 1
    c = scan(monkeypatch, wire_on("V5", cut_placed), signal_pins=(("V5", cut),))["macro_pin_contact"]
    assert c["checked"] == 0


def test_a_wire_next_to_the_pin_but_not_touching_is_an_open(monkeypatch):
    """breaks if the rectangle overlap test is replaced by `True`: right layer, 1 nm clear of the stub"""
    x0, y0, x1, y1 = PLACED
    c = scan(monkeypatch, wire_on("M5", (x1 + 1, y0, x1 + 100, y1)))["macro_pin_contact"]
    assert c["open_no_contact"] == 1


def test_a_wire_abutting_the_pin_counts_as_contact(monkeypatch):
    """zero-gap abutment is contact (<=, not <): pins the boundary of the overlap test"""
    x0, y0, x1, y1 = PLACED
    c = scan(monkeypatch, wire_on("M5", (x1, y0, x1 + 100, y1)))["macro_pin_contact"]
    assert c["open_no_contact"] == 0


def test_a_wire_abutting_the_pin_from_the_left_counts_as_contact(monkeypatch):
    x0, y0, x1, y1 = PLACED
    c = scan(monkeypatch, wire_on("M5", (x0 - 100, y0, x0, y1)))["macro_pin_contact"]
    assert c["open_no_contact"] == 0
    assert scan(monkeypatch, wire_on("M5", (x0 - 100, y0, x0 - 1, y1)))["macro_pin_contact"]["open_no_contact"] == 1
    c = scan(monkeypatch, wire_on("M5", (x0, y1, x1, y1 + 100)))["macro_pin_contact"]        # abutting the top edge
    assert c["open_no_contact"] == 0
    assert scan(monkeypatch, wire_on("M5", (x0, y0 - 100, x1, y0 - 1)))["macro_pin_contact"]["open_no_contact"] == 1
    assert scan(monkeypatch, wire_on("M5", (x0, y0 - 100, x1, y0)))["macro_pin_contact"]["open_no_contact"] == 0     # abutting the bottom edge


def test_a_via_whose_cut_lands_on_the_pin_is_contact(monkeypatch):
    """the via branch of put(): the via is expanded through via_boxes, whose boxes are taken relative to the via's lower-left
    corner (990, 1990), then placed at the shape's own corner.  The cut is 48 x 48 nm and the pin 48 x 48: only the exact offsets
    (10, 10) land on it.  Breaks if the x or the y subtraction, the placement, or the layer of the via box is wrong."""
    pin = ("M5", (50000, 50000, 50048, 50048))
    via = lambda x, y: _Rect(None, (x, y, x + 68, y + 68), via=_Via("VIA56"))        # noqa: E731
    def run(v):
        geo = [_Rect(*pin)]
        master = _Master("MAC", True, [_MTerm("clk", "SIGNAL", geo)])
        net = _Net("clk_tree", [v])
        monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net], [_Inst("u", master, {"clk": net}, origin=(0, 0))])))
        return O.load_odb("x.odb")[2]["macro_pin_contact"]["open_no_contact"]
    assert run(via(49990, 49990)) == 0               # M5 cut at (50000, 50000)..(50048, 50048): on the pin
    assert run(via(49990 + 5, 49990)) == 0           # still overlaps by 43 nm
    assert run(via(49990, 49990 + 60)) == 1          # the y offset moved it off the pin
    assert run(via(49990 + 60, 49990)) == 1          # the x offset moved it off the pin
    assert run(via(49990 + 1000, 49990 + 2000)) == 1  # the raw, un-subtracted box position is not where the cut is


def test_any_rect_of_a_terminal_touching_is_contact(monkeypatch):
    """a terminal with several pin rects is one pin connection: the wire reaching one of them is contact"""
    geo = [_Rect("M5", PIN[1]), _Rect("M5", (50000, 50000, 50048, 50480))]
    clk = _MTerm("clk", "SIGNAL", geo)
    master = _Master("MAC", True, [clk])
    net = _Net("clk_tree", wire_on("M5", PLACED))
    monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net], [_Inst("u", master, {"clk": net})])))
    c = O.load_odb("x.odb")[2]["macro_pin_contact"]
    assert c["checked"] == 1 and c["open_no_contact"] == 0        # one terminal, several rects: any rect touching is contact


def test_an_unrouted_net_is_skipped_not_failed(monkeypatch):
    """breaks if cwired.add is dropped from the net loop, or the unrouted skip is removed"""
    c = scan(monkeypatch, None)["macro_pin_contact"]
    assert c["checked"] == 0 and c["open_no_contact"] == 0 and c["connected_pins"] == 1 and c["wired_nets"] == 0


def test_a_power_pin_is_not_judged(monkeypatch):
    """breaks if the POWER/GROUND filter in macro_contacts is removed"""
    c = scan(monkeypatch, wire_on("M5", OFF), sigtype="POWER")["macro_pin_contact"]
    assert c["connected_pins"] == 0 and c["checked"] == 0


def test_a_standard_cell_is_not_judged(monkeypatch):
    """breaks if the isBlock() filter in macro_contacts is removed"""
    c = scan(monkeypatch, wire_on("M5", OFF), master_block=False)["macro_pin_contact"]
    assert c["connected_pins"] == 0 and c["checked"] == 0


def test_an_unconnected_pin_is_not_judged(monkeypatch):
    c = scan(monkeypatch, wire_on("M5", OFF), connected=False)["macro_pin_contact"]
    assert c["connected_pins"] == 0


def test_the_limit_is_carried_in_the_result(monkeypatch):
    """the abutted-die limit is part of the record, not only a comment"""
    c = scan(monkeypatch, wire_on("M5", OFF))["macro_pin_contact"]
    assert c["limit"] == O.CONTACT_LIMIT and "ABUTTED" in O.CONTACT_LIMIT


# ------------------------------------------------------------------------------------------------ placement: orientation and origin
PIN2 = ("M5", (2000, 10000, 2048, 10480))            # near the left and bottom of the 30240 x 60480 master: every mirror moves it clear of itself
# where PIN2 lands on an instance at ORIGIN (100000, 200000) for each orientation, computed by hand from the LEF orientation rules
# (x, y are master-frame; w = 30240, h = 60480), NOT by calling place_rect
PLACED_BY_ORIENT = {
    "R0": (102000, 210000, 102048, 210480),
    "R180": (128192, 250000, 128240, 250480),
    "MX": (102000, 250000, 102048, 250480),
    "MY": (128192, 210000, 128240, 210480),
    "R90": (150000, 202000, 150480, 202048),
    "R270": (110000, 228192, 110480, 228240),
    "MXR90": (110000, 202000, 110480, 202048),
    "MYR90": (150000, 228192, 150480, 228240),
}


@pytest.mark.parametrize("orient", sorted(PLACED_BY_ORIENT))
def test_the_pin_is_placed_by_the_instance_origin_and_orientation(monkeypatch, orient):
    """breaks if place_rect drops the origin, or gets any one orientation's transform wrong: the wire sits exactly on the placed
    pin of THIS orientation and must read as contact, while the same wire on another orientation's pin must read as open"""
    here = PLACED_BY_ORIENT[orient]
    c = scan(monkeypatch, wire_on("M5", here), signal_pins=(PIN2,), orient=orient)["macro_pin_contact"]
    assert c["open_no_contact"] == 0 and c["checked"] == 1
    for other, rect in PLACED_BY_ORIENT.items():
        if not (rect[0] <= here[2] and here[0] <= rect[2] and rect[1] <= here[3] and here[1] <= rect[3]):     # a rect that does not touch this pin
            assert scan(monkeypatch, wire_on("M5", rect), signal_pins=(PIN2,), orient=orient)["macro_pin_contact"]["open_no_contact"] == 1, (orient, other)


# ------------------------------------------------------------------------------------------------ abutment: the report-only class
def two_macros(monkeypatch, gap, wire):
    """macros A and B, the same master, side by side: B's pin starts `gap` nm right of the end of A's pin (0 = abutting).  Both are
    connected to net clk_tree.  A third macro C, far away, is connected to the same net; `wire` is where the routed wire is."""
    pinA = ("M5", (30000, 30000, 30048, 30480))
    master = _Master("MAC", True, [_MTerm("clk", "SIGNAL", [_Rect(*pinA)])])
    net = _Net("clk_tree", wire)
    a = _Inst("u_a", master, {"clk": net}, origin=(0, 0))
    b = _Inst("u_b", master, {"clk": net}, origin=(48 + gap, 0))
    c = _Inst("u_c", master, {"clk": net}, origin=(500000, 0))
    monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net], [a, b, c])))
    return O.load_odb("x.odb")[2]


C_PIN = (530000, 30000, 530048, 30480)               # macro C's pin, where the wire lands


def test_two_macros_whose_pins_abut_are_not_an_open_on_a_net_wired_to_a_third(monkeypatch):
    """the re-review's case: A and B abut on net clk_tree, the wire reaches only C.  Before: open_no_contact 2 and a FAIL."""
    c = two_macros(monkeypatch, 0, wire_on("M5", C_PIN))["macro_pin_contact"]
    assert c["open_no_contact"] == 0 and c["abutted_unjudged"] == 2 and c["checked"] == 1      # C judged and touched; A, B reported only


def test_macros_whose_pins_do_not_touch_are_still_an_open(monkeypatch):
    """1 nm apart is not abutment: A and B are opens again.  Breaks if the overlap test in mark_abutted is loosened"""
    c = two_macros(monkeypatch, 1, wire_on("M5", C_PIN))["macro_pin_contact"]
    assert c["open_no_contact"] == 2 and c["abutted_unjudged"] == 0


def test_abutment_on_another_layer_is_not_abutment(monkeypatch):
    """pin metal on M5 against pin metal on M6 is not contact in this check: the layer is part of the key"""
    pinA, pinB = ("M5", (30000, 30000, 30048, 30480)), ("M6", (30048, 30000, 30096, 30480))
    ma = _Master("MA", True, [_MTerm("clk", "SIGNAL", [_Rect(*pinA)])])
    mb = _Master("MB", True, [_MTerm("clk", "SIGNAL", [_Rect(*pinB)])])
    net = _Net("clk_tree", wire_on("M5", (900000, 900000, 900100, 900100)))
    insts = [_Inst("u_a", ma, {"clk": net}, origin=(0, 0)), _Inst("u_b", mb, {"clk": net}, origin=(0, 0))]
    monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net], insts)))
    c = O.load_odb("x.odb")[2]["macro_pin_contact"]
    assert c["open_no_contact"] == 2 and c["abutted_unjudged"] == 0


def test_two_pins_of_one_instance_are_not_abutment(monkeypatch):
    """a macro's own two terminals on the same net are not joined to another macro"""
    geo1, geo2 = [_Rect("M5", (30000, 30000, 30048, 30480))], [_Rect("M5", (30048, 30000, 30096, 30480))]
    master = _Master("MAC", True, [_MTerm("clk", "SIGNAL", geo1), _MTerm("clk2", "SIGNAL", geo2)])
    net = _Net("clk_tree", wire_on("M5", (900000, 900000, 900100, 900100)))
    monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net], [_Inst("u", master, {"clk": net, "clk2": net}, origin=(0, 0))])))
    c = O.load_odb("x.odb")[2]["macro_pin_contact"]
    assert c["open_no_contact"] == 2 and c["abutted_unjudged"] == 0


def test_a_wire_that_reaches_an_abutted_pin_is_contact_not_unjudged(monkeypatch):
    """an abutted pin the wire also reaches is judged (hit), not hidden in the report-only count"""
    c = two_macros(monkeypatch, 0, wire_on("M5", (30000, 30000, 30047, 30480)) + wire_on("M5", C_PIN))["macro_pin_contact"]
    assert c["open_no_contact"] == 0 and c["abutted_unjudged"] == 1 and c["checked"] == 2


def test_the_judge_counts_abutted_pins_and_never_fails_them():
    p = dict(inst="a", pin="clk", rects=[PIN], hit=False, abutted=True)
    v = O.judge_contacts({"n": [p, dict(p, inst="b", abutted=False)]}, {"n"})
    assert v["abutted_unjudged"] == 1 and v["open_no_contact"] == 1 and v["checked"] == 1 and v["first"][0]["inst"] == "b"


def test_main_reports_the_abutted_class_and_does_not_fail_on_it(monkeypatch, tmp_path, capsys):
    stats = two_macros(monkeypatch, 0, wire_on("M5", C_PIN))
    S = O.Shapes()
    S.add("M5", 0, 0, 100, 100, S.owner("n"))
    stats.update(nets=10, wired=10)
    monkeypatch.setattr(O, "load_odb", lambda *a, **k: (S, 1000, stats, "blk"))
    rc = O.main([str(tmp_path / "x.odb"), "--out", str(tmp_path / "o.json"), "--fail-exit"])
    out = capsys.readouterr().out
    assert rc == 0 and "ABUTTED-UNJUDGED blk: 2" in out and "REPORT-ONLY" in out


# ------------------------------------------------------------------------------------------------ main(): the exit code
def _main(monkeypatch, tmp_path, wire, *flags):
    stats = scan(monkeypatch, wire)
    S = O.Shapes()
    S.add("M5", 0, 0, 100, 100, S.owner("n"))
    stats.update(nets=10, wired=10)
    monkeypatch.setattr(O, "load_odb", lambda *a, **k: (S, 1000, stats, "blk"))
    return O.main([str(tmp_path / "x.odb"), "--out", str(tmp_path / "o.json")] + list(flags))


def test_main_exits_1_on_a_contact_open_with_fail_exit(monkeypatch, tmp_path, capsys):
    """breaks if `noc` is dropped from the --fail-exit expression"""
    rc = _main(monkeypatch, tmp_path, wire_on("M5", OFF), "--fail-exit")
    out = capsys.readouterr().out
    assert rc == 1 and "ODB_SHORT_SCAN NO-CONTACT blk: 1 of 1" in out and "NO-CONTACT LIMIT" in out


def test_main_exits_0_without_fail_exit_but_still_says_so(monkeypatch, tmp_path, capsys):
    rc = _main(monkeypatch, tmp_path, wire_on("M5", OFF))
    assert rc == 0 and "NO-CONTACT" in capsys.readouterr().out


def test_main_exits_0_when_the_wire_reaches_the_pin(monkeypatch, tmp_path, capsys):
    rc = _main(monkeypatch, tmp_path, wire_on("M5", PLACED), "--fail-exit")
    assert rc == 0 and "NO-CONTACT" not in capsys.readouterr().out


# ------------------------------------------------------------------------------------------------ signoff: the record verdict
def report():
    return dict(scanner_version=SO.SHORT_SCAN_SCANNER_VERSION, shapes=1000, shorts=0, short_pairs=0, per_layer={"M5": {}}, sites=[], stats=dict(wired=10, fixed_wired=2))


def stats_with(noc):
    st = dict(wired=10, fixed_wired=2, macro_pin_contact=dict(rule=1, checked=5, open_no_contact=noc, first=[], limit=O.CONTACT_LIMIT))
    return dict(report(), stats=st)


def test_a_contact_open_turns_the_record_verdict_to_fail():
    """breaks if the `noc and "macro_pin: ..."` term is dropped from short_scan_result"""
    r = SO.short_scan_result(stats_with(2), 0, odb_sha256="ab" * 32)
    assert r["verdict"] == "FAIL" and "macro_pin: 2 routed connection(s) have no wire" in r["reason"] and "abutted pins are report-only" in r["reason"]
    assert r["macro_pin_contact"]["open_no_contact"] == 2


def test_no_contact_open_leaves_the_record_pass_and_keeps_the_evidence():
    """breaks if macro_pin_contact is dropped from the PASS record copy (the reuse rule would then never accept the scan)"""
    r = SO.short_scan_result(stats_with(0), 0, odb_sha256="ab" * 32)
    assert r["verdict"] == "PASS" and r["macro_pin_contact"]["rule"] == 1 and r["macro_pin_contact"]["checked"] == 5


def test_the_fail_record_keeps_the_contact_evidence():
    """breaks if macro_pin_contact is dropped from the FAIL record copy"""
    assert SO.short_scan_result(stats_with(3), 0, odb_sha256="ab" * 32)["macro_pin_contact"]["open_no_contact"] == 3


# ------------------------------------------------------------------------------------------------ the cached-scan reuse rule
def _cached(tmp_path, contact):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"routed")
    sha = SO._sha_file(odb)
    (tmp_path / "stage1").mkdir(exist_ok=True)
    ss = dict(verdict="PASS", shorts=0, odb_sha256=sha, macro_pin_landing=dict(rule=2), scanner_version=SO.SHORT_SCAN_SCANNER_VERSION)
    if contact is not None:
        ss["macro_pin_contact"] = contact
    (tmp_path / "stage1" / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), checks=dict(short_scan=ss))))
    return SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb)))


def test_a_scan_from_before_the_contact_check_is_not_reused(tmp_path):
    """breaks if the `macro_pin_contact rule == 1` term is dropped from the reuse rule"""
    assert "short_scan" not in _cached(tmp_path, None)


def test_a_scan_with_another_contact_rule_is_not_reused(tmp_path):
    assert "short_scan" not in _cached(tmp_path, dict(rule=O.CONTACT_RULE + 1))


def test_a_scan_with_the_current_contact_rule_is_reused(tmp_path):
    assert "short_scan" in _cached(tmp_path, dict(rule=O.CONTACT_RULE))
