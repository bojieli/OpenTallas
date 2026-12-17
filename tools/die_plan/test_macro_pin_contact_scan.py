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
OFF = (200000, 200000, 200100, 200100)               # nowhere near it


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
    def getBoxes(self):
        return [_Rect("M5", (0, 0, 48, 48)), _Rect("M6", (0, 0, 48, 48))]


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
    def xMin(self): return 0
    def yMin(self): return 0


class _ITerm:
    def __init__(self, mterm, net): self.mterm, self.net = mterm, net
    def getMTerm(self): return self.mterm
    def getNet(self): return self.net


class _Inst(_Named):
    def __init__(self, name, master, nets):
        super().__init__(name)
        self.master = master
        self.iterms = [_ITerm(t, nets.get(t.getName())) for t in master.terms]

    def getMaster(self): return self.master
    def getITerms(self): return self.iterms
    def getBBox(self): return _BBox()
    def getOrient(self): return "R0"


class _Net(_Named):
    def __init__(self, name, shapes=None):
        super().__init__(name)
        self.wire = types.SimpleNamespace(shapes=shapes) if shapes is not None else None

    def getWire(self): return self.wire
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
        PATH = 1
        def begin(self, w): pass
        def next(self): return 1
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


def scan(monkeypatch, wire, signal_pins=(PIN,), extra_nets=(), master_block=True, connected=True, sigtype="SIGNAL"):
    """load_odb over one block macro whose pin `clk` sits on net clk_tree; `wire` = the routed shapes of clk_tree (None: unrouted)"""
    geo = [_Rect(ln, r) for ln, r in signal_pins]
    clk = _MTerm("clk", sigtype, geo)
    vdd = _MTerm("VDD", "POWER", [_Rect("M5", (0, 0, 30240, 60))])
    master = _Master("MAC", master_block, [clk, vdd])
    net = _Net("clk_tree", wire)
    inst = _Inst("u_mac", master, {"clk": net} if connected else {})
    monkeypatch.setitem(sys.modules, "odb", fake_odb(_Block([net, *extra_nets], [inst])))
    S, dbu, stats, name = O.load_odb("x.odb")
    return stats


def wire_on(layer, r):
    return [_Rect(layer, r)]


def test_a_wire_that_lands_on_the_pin_reads_as_contact(monkeypatch):
    c = scan(monkeypatch, wire_on("M5", PIN[1]))["macro_pin_contact"]
    assert c["checked"] == 1 and c["open_no_contact"] == 0 and c["connected_pins"] == 1 and c["wired_nets"] == 1


def test_a_wire_far_from_the_pin_is_an_open(monkeypatch):
    """breaks if the hit flag is never set True (every connected pin reads open) or is always True (nothing reads open)"""
    c = scan(monkeypatch, wire_on("M5", OFF))["macro_pin_contact"]
    assert c["checked"] == 1 and c["open_no_contact"] == 1
    assert c["first"] == [dict(inst="u_mac", pin="clk", net="clk_tree")]


def test_a_wire_on_the_wrong_layer_is_an_open(monkeypatch):
    """breaks if the layer match in the overlap test is dropped"""
    c = scan(monkeypatch, wire_on("M6", PIN[1]))["macro_pin_contact"]
    assert c["open_no_contact"] == 1


def test_a_wire_next_to_the_pin_but_not_touching_is_an_open(monkeypatch):
    """breaks if the rectangle overlap test is replaced by `True`: right layer, 1 nm clear of the stub"""
    x0, y0, x1, y1 = PIN[1]
    c = scan(monkeypatch, wire_on("M5", (x1 + 1, y0, x1 + 100, y1)))["macro_pin_contact"]
    assert c["open_no_contact"] == 1


def test_a_wire_abutting_the_pin_counts_as_contact(monkeypatch):
    """zero-gap abutment is contact (<=, not <): pins the boundary of the overlap test"""
    x0, y0, x1, y1 = PIN[1]
    c = scan(monkeypatch, wire_on("M5", (x1, y0, x1 + 100, y1)))["macro_pin_contact"]
    assert c["open_no_contact"] == 0


def test_a_wire_abutting_the_pin_from_the_left_counts_as_contact(monkeypatch):
    x0, y0, x1, y1 = PIN[1]
    c = scan(monkeypatch, wire_on("M5", (x0 - 100, y0, x0, y1)))["macro_pin_contact"]
    assert c["open_no_contact"] == 0
    assert scan(monkeypatch, wire_on("M5", (x0 - 100, y0, x0 - 1, y1)))["macro_pin_contact"]["open_no_contact"] == 1
    c = scan(monkeypatch, wire_on("M5", (x0, y1, x1, y1 + 100)))["macro_pin_contact"]        # abutting the top edge
    assert c["open_no_contact"] == 0
    assert scan(monkeypatch, wire_on("M5", (x0, y0 - 100, x1, y0 - 1)))["macro_pin_contact"]["open_no_contact"] == 1
    assert scan(monkeypatch, wire_on("M5", (x0, y0 - 100, x1, y0)))["macro_pin_contact"]["open_no_contact"] == 0     # abutting the bottom edge


def test_a_via_whose_cut_lands_on_the_pin_is_contact(monkeypatch):
    """the via branch of put(): the via is expanded through via_boxes and each layer box tested"""
    x0, y0, x1, y1 = PIN[1]
    via = _Rect(None, (x0, y0, x0 + 48, y0 + 48), via=_Via("VIA56"))
    via.layer = None
    c = scan(monkeypatch, [via])["macro_pin_contact"]
    assert c["open_no_contact"] == 0
    far = _Rect(None, (OFF[0], OFF[1], OFF[0] + 48, OFF[1] + 48), via=_Via("VIA56"))
    assert scan(monkeypatch, [far])["macro_pin_contact"]["open_no_contact"] == 1


def test_any_rect_of_a_terminal_touching_is_contact(monkeypatch):
    """a terminal with several pin rects is one pin connection: the wire reaching one of them is contact"""
    geo = [_Rect("M5", PIN[1]), _Rect("M5", (50000, 50000, 50048, 50480))]
    clk = _MTerm("clk", "SIGNAL", geo)
    master = _Master("MAC", True, [clk])
    net = _Net("clk_tree", wire_on("M5", PIN[1]))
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
    rc = _main(monkeypatch, tmp_path, wire_on("M5", PIN[1]), "--fail-exit")
    assert rc == 0 and "NO-CONTACT" not in capsys.readouterr().out


# ------------------------------------------------------------------------------------------------ signoff: the record verdict
def report():
    return dict(shapes=1000, shorts=0, short_pairs=0, per_layer={"M5": {}}, sites=[], stats=dict(wired=10, fixed_wired=2))


def stats_with(noc):
    st = dict(wired=10, fixed_wired=2, macro_pin_contact=dict(rule=1, checked=5, open_no_contact=noc, first=[], limit=O.CONTACT_LIMIT))
    return dict(report(), stats=st)


def test_a_contact_open_turns_the_record_verdict_to_fail():
    """breaks if the `noc and "macro_pin: ..."` term is dropped from short_scan_result"""
    r = SO.short_scan_result(stats_with(2), 0, odb_sha256="ab" * 32)
    assert r["verdict"] == "FAIL" and "macro_pin: 2 routed connection(s) have no wire" in r["reason"] and "abutted" in r["reason"]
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
    ss = dict(verdict="PASS", shorts=0, odb_sha256=sha, macro_pin_landing=dict(rule=2))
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
