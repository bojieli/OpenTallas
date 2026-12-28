"""LANDING-SHIELD: a named clock / START wire that is missing, open, or not between two grounded wires stops the die kit."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_shield_check as L  # noqa: E402

RULE = {"rule": {"width_nm": 62, "centre_to_centre_signal_to_shield_nm": 248, "shield_net": "VSS"},
        "nets": [{"net": "v", "seam": "a/b", "main_layer": "M11", "gap_um": [10.0, 200.0]},
                 {"net": "h", "seam": "c/d", "main_layer": "M10", "gap_um": [10.0, 200.0]}]}


def wire(c, lo=9000, hi=201000):
    return [c - 31, lo, c + 31, hi]


def flip(s):
    return [s[1], s[0], s[3], s[2]]


def good():
    v, g = wire(50000), [wire(50000 - 248), wire(50000 + 248)]
    return {"dbu_per_um": 1000, "nets": {"v": [["M11", *v], ["M9", 49980, 8000, 50020, 9100]], "h": [["M10", *flip(v)]]},
            "near": {"v": [["VSS", "M11", *s] for s in g], "h": [["VSS", "M10", *flip(s)] for s in g]}}


def bad(s, rule=RULE):
    return [x for x in L.judge(rule, s) if x.startswith("FAIL")]


def test_a_shielded_wire_passes_on_both_layers():
    assert bad(good()) == []


def test_shield_in_pieces_that_touch_and_a_tie_pad_pass():
    s = good()
    s["near"]["v"] = [["VSS", "M11", *wire(49752, 9000, 90000)], ["VSS", "M11", *wire(49752, 90000, 201000)], ["VSS", "M11", *wire(50248)],
                      ["VSS", "M11", 50248 - 90, 60000, 50248 + 90, 60220]]
    assert bad(s) == []


@pytest.mark.parametrize("net", ["v", "h"])
@pytest.mark.parametrize("case", ["missing", "empty", "one_side", "short_shield", "open_wire", "wrong_layer", "foreign_wire", "wrong_owner", "wide", "far_shield"])
def test_every_fault_is_a_fail(net, case):
    s, ly, f = good(), {"v": "M11", "h": "M10"}[net], {"v": list, "h": flip}[net]
    if case == "missing":
        del s["nets"][net]
    elif case == "empty":
        s["nets"][net] = []
    elif case == "one_side":
        s["near"][net].pop()
    elif case == "short_shield":
        s["near"][net][0] = ["VSS", ly, *f(wire(49752, 9000, 199900))]
    elif case == "open_wire":
        s["nets"][net] = [[ly, *f(wire(50000, 9000, 100000))], [ly, *f(wire(50000, 100050, 201000))]]
    elif case == "wrong_layer":
        s["nets"][net] = [["M9" if net == "v" else "M8", *f(wire(50000))]]
    elif case == "foreign_wire":
        s["near"][net].append(["data[3]", ly, *f(wire(50124, 50000, 60000))])
    elif case == "wrong_owner":
        s["near"][net][1][0] = "VDD"
    elif case == "wide":
        s["nets"][net] = [[ly, *f([49900, 9000, 50100, 201000])]]
    elif case == "far_shield":
        s["near"][net][1] = ["VSS", ly, *f(wire(50372))]
    x = bad(s)
    assert x and all(f"LANDING-SHIELD {net} " in z for z in x)


def test_a_landing_that_drops_out_is_listed_not_judged():
    r = copy.deepcopy(RULE)
    r["nets"][0]["drops_out_when"] = "the station comes"
    s = good()
    del s["nets"]["v"]
    x = L.judge(r, s)
    assert bad(s, r) == [] and len(x) == 1 and x[0].startswith("LIST LANDING-SHIELD v:")


@pytest.mark.parametrize("gap", [[100.0, 10.0], [60.0, 60.0], [10.0]])
def test_a_reversed_or_empty_gap_is_unusable_input(gap, tmp_path):
    r = copy.deepcopy(RULE)
    r["nets"][0]["gap_um"] = gap
    s = good()
    s["near"]["v"] = []                                                          # bare wire: it must not print PASS
    with pytest.raises(ValueError, match="lo < hi"):
        L.judge(r, s)
    a, b = tmp_path / "r.json", tmp_path / "s.json"
    a.write_text(json.dumps(r))
    b.write_text(json.dumps(s))
    assert L.main([str(a), str(b)]) == 2


@pytest.mark.parametrize("net", ["v", "h"])
@pytest.mark.parametrize("second", [100000, 90000])
def test_a_wire_that_changes_track_inside_the_gap_fails(net, second):
    s, ly, f = good(), {"v": "M11", "h": "M10"}[net], {"v": list, "h": flip}[net]
    halves = [(50000, 9000, 100000), (52000, second, 201000)]                    # tracks 2 um apart, spans abut or overlap
    s["nets"][net] = [[ly, *f(wire(*h))] for h in halves]
    s["near"][net] = [["VSS", ly, *f(wire(c + d, lo, hi))] for c, lo, hi in halves for d in (-248, 248)]
    x = bad(s)
    assert len(x) == 1 and f"LANDING-SHIELD {net} " in x[0] and "changes track" in x[0]


def test_exit_codes(tmp_path):
    def run(rule, s):
        a, b = tmp_path / "r.json", tmp_path / "s.json"
        a.write_text(json.dumps(rule))
        b.write_text(json.dumps(s))
        return L.main([str(a), str(b)])
    s = good()
    assert run(RULE, s) == 0
    s["near"]["h"] = []
    assert run(RULE, s) == 1
    assert run(dict(RULE, nets=[]), good()) == 2
    assert run(dict(RULE, nets=RULE["nets"] + RULE["nets"][:1]), good()) == 2
