"""The supply via ruling (OWNER 2026-12-25): only VDD/VSS vias of the generated standard grid are deck-only; every other narrower cut blocks."""
import copy, importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("supply_via_class", HERE / "supply_via_class.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

TECH = {"VIA45": [["M4", -23, -12, 23, 12], ["M5", -12, -23, 12, 23], ["V4", -12, -12, 12, 12]],
        "VIA23": [["M2", -14, -9, 14, 9], ["M3", -9, -14, 9, 14], ["V2", -9, -9, 9, 9]],
        "VIA56": [["M5", -12, -27, 12, 27], ["M6", -23, -16, 23, 16], ["V5", -12, -16, 12, 16]]}
A45 = dict(name="VIA45_1_2_58_58", block=True, boxes=[["M4", -52, -12, 52, 12], ["M5", -60, -23, 60, 23], ["V4", 17, -12, 41, 12], ["V4", -41, -12, -17, 12]])
A23 = dict(name="VIA23_1_3_36_36", block=True, boxes=[["M2", -50, -9, 50, 9], ["M3", -45, -14, 45, 14], ["V2", 27, -9, 45, 9], ["V2", -9, -9, 9, 9], ["V2", -45, -9, -27, 9]])


def test_the_two_array_definitions_of_the_grid_are_recognised():
    assert S.generated_array(A45, TECH) and S.generated_array(A23, TECH)


@pytest.mark.parametrize("change", [
    dict(block=False), dict(name="VIA45"), dict(name="my_supply_via"), dict(name="VIA45_1_3_58_58"), dict(name="VIA45_1_2_60_58x"), dict(name="VIA46_1_2_58_58"),
    dict(boxes=A45["boxes"][:3]), dict(boxes=A45["boxes"][:3] + [["V4", -43, -12, -17, 12]]), dict(boxes=A45["boxes"][:3] + [["V4", -45, -12, -21, 12]])])
def test_a_definition_that_only_looks_like_the_grid_is_not(change):
    assert S.generated_array(dict(A45, **change), TECH) is False


def test_a_single_technology_via_is_not_an_array():
    assert S.generated_array(dict(name="VIA45_1_1_58_58", block=True, boxes=TECH["VIA45"]), TECH) is False


CUT = [17, -12, 41, 12]
OWN = dict(net="VDD", sig="POWER", special=True, shape="STRIPE", array=True, id=1)
UP = [dict(box=[-60, -400, 60, 400], net="VDD", sig="POWER", kind="strap", id=2), dict(box=[-60, -23, 60, 23], net="VDD", sig="POWER", kind="via", id=1)]
DOWN = [dict(box=[-52, -12, 52, 12], net="VDD", sig="POWER", kind="via", id=1), dict(box=[-46, -12, 46, 12], net="VDD", sig="POWER", kind="via", id=3)]


def J(layer="V4", own=None, up=None, down=None, cut=CUT):
    return S.judge(cut, layer, dict(OWN, **(own or {})), UP if up is None else up, DOWN if down is None else down)[0]


def test_the_grid_via_is_covered():
    assert J() == "COVERED"


# every condition of the ruling, broken alone, must block
@pytest.mark.parametrize("own", [dict(net="rst_n", sig="SIGNAL", special=False), dict(sig="SIGNAL"), dict(sig="CLOCK"), dict(special=False), dict(array=False),
                                 dict(shape="ROUTE"), dict(shape="NONE"), dict(shape="FOLLOWPIN")])
def test_a_signal_via_or_a_hand_made_supply_via_blocks(own):
    assert J(own=own) == "BLOCKS"


def test_a_signal_via_on_a_wide_pin_blocks():
    up = [dict(box=[-108, -300, 108, 300], net="rst_n", sig="SIGNAL", kind="block pin", id=0), dict(box=[-12, -23, 12, 23], net="rst_n", sig="SIGNAL", kind="via", id=1)]
    down = [dict(box=[-23, -12, 23, 12], net="rst_n", sig="SIGNAL", kind="via", id=1), dict(box=[-23, -12, 400, 12], net="rst_n", sig="SIGNAL", kind="wire", id=4)]
    assert J(own=dict(net="rst_n", sig="SIGNAL", special=False, shape="ROUTE", array=False), up=up, down=down, cut=[-12, -12, 12, 12]) == "BLOCKS"


@pytest.mark.parametrize("side", ["up", "down"])
@pytest.mark.parametrize("net,sig", [("VSS", "GROUND"), ("a", "SIGNAL"), ("(open pin)", "SIGNAL")])
def test_metal_of_another_net_at_the_cut_blocks(side, net, sig):
    s = copy.deepcopy(UP if side == "up" else DOWN) + [dict(box=[30, -12, 200, 12], net=net, sig=sig, kind="wire", id=9)]
    assert J(**{side: s}) == "BLOCKS"


def test_an_open_connection_blocks():
    assert J(down=DOWN[:1]) == "BLOCKS"                       # nothing below but the via's own pad
    assert J(down=[]) == "BLOCKS"
    assert J(up=UP[1:]) == "BLOCKS"                           # no strap above
    assert J(down=[dict(d, box=[-52, -12, 30, 12]) for d in DOWN]) == "BLOCKS"     # the cut sticks out of the metal below


def test_a_v2_needs_the_next_via_of_the_stack_above_it():
    own = [dict(box=[-45, -14, 45, 14], net="VDD", sig="POWER", kind="via", id=1)]
    rail = [dict(box=[-50, -9, 50, 9], net="VDD", sig="POWER", kind="via", id=1), dict(box=[-9000, -9, 9000, 9], net="VDD", sig="POWER", kind="special wire", id=7)]
    cut = [-9, -9, 9, 9]
    assert J("V2", None, own + [dict(own[0], box=[-40, -17, 40, 17], id=3)], rail, cut) == "COVERED"
    assert J("V2", None, own, rail, cut) == "BLOCKS"
    assert J("V2", None, own + [dict(own[0], box=[-40, -17, 40, 17], id=3)], rail[:1], cut) == "BLOCKS"
    assert J("V2", dict(array=False), own + [dict(own[0], box=[-40, -17, 40, 17], id=3)], rail, cut) == "BLOCKS"


def test_v5_is_judged_by_its_own_width_and_never_covered():
    own = dict(net="a", sig="SIGNAL", special=False, shape="ROUTE", array=False)
    wire = lambda h: [dict(box=[-400, -h, 400, h], net="a", sig="SIGNAL", kind="wire", id=5), dict(box=[-23, -16, 23, 16], net="a", sig="SIGNAL", kind="via", id=1)]
    down = [dict(box=[-12, -27, 12, 27], net="a", sig="SIGNAL", kind="via", id=1)]
    v5 = [-12, -16, 12, 16]
    assert J("V5", own, wire(16), down, v5) == "LEGAL"        # what the deck wrongly reports
    assert J("V5", own, wire(144), down, v5) == "BLOCKS"
    up = [dict(box=[-400, -144, 400, 144], net="VDD", sig="POWER", kind="strap", id=2)]
    dn = [dict(box=[-60, -27, 60, 27], net="VDD", sig="POWER", kind=k, id=i) for k, i in (("via", 1), ("strap", 6))]
    assert J("V5", None, up, dn, [17, -16, 41, 16]) == "BLOCKS"        # narrow supply V5: the ruling does not name it


def test_width_is_measured_on_the_merged_metal():
    a = [dict(box=[-12, -300, 12, 300], net="a", sig="SIGNAL", kind="wire", id=5)]
    own = dict(net="a", sig="SIGNAL", special=False, shape="ROUTE", array=False)
    c = [-12, -12, 12, 12]
    assert J(own=own, up=a, down=[], cut=c) == "LEGAL"
    assert J(own=own, up=a + [dict(a[0], box=[12, -300, 60, 300])], down=[], cut=c) == "BLOCKS"       # abutting metal widens the wire
    assert J(own=own, up=a + [dict(a[0], box=[36, -300, 60, 300])], down=[], cut=c) == "LEGAL"        # a neighbour track does not


ROW = lambda cls, box, layer="V4": (layer, cls, "why", "v", "POWER", box, "VDD")


def test_markers_are_grid_only_over_covered_cuts():
    rows = [ROW("COVERED", [1000, 1000, 1024, 1024]), ROW("BLOCKS", [5000, 1000, 5024, 1024]), ROW("LEGAL", [9000, 1000, 9024, 1024])]
    m = lambda x, c="V4.M5.AUX.2": dict(category=c, bbox=[x, 1.0, x + .024, 1.024])
    assert S.split_markers([m(1.0)], rows, 1000) == {"V4.M5.AUX.2": dict(grid=1, blocks=0)}
    assert S.split_markers([m(1.0), m(5.0)], rows, 1000)["V4.M5.AUX.2"] == dict(grid=1, blocks=1)
    assert S.split_markers([m(9.0), m(20.0)], rows, 1000)["V4.M5.AUX.2"] == dict(grid=0, blocks=2)       # no narrow cut there, or none at all
    assert S.split_markers([m(1.0, "M5.W.3")], rows, 1000) == {}


def test_no_cut_is_no_verdict_and_one_block_is_enough():
    assert S.summarize([])["verdict"] == "NO-VERDICT"
    assert S.summarize([ROW("COVERED", [0, 0, 1, 1])] * 5)["verdict"] == "COVERED"
    r = S.summarize([ROW("COVERED", [0, 0, 1, 1])] * 5 + [ROW("BLOCKS", [0, 0, 1, 1])])
    assert r["verdict"] == "BLOCKS" and r["blocking"] == 1 and r["rules"]["V4.M5.AUX.2"]["COVERED"] == 5


def test_a_run_that_cannot_read_the_database_is_not_a_pass(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(S, "classify", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no database")))
    assert S.main(["--odb", str(tmp_path / "x.odb"), "--out", str(tmp_path / "o.json")]) == 2
    assert "NO-VERDICT" in capsys.readouterr().out
