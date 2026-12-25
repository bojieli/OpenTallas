"""No OpenROAD dependency. Timings are synthetic sensitivity fixtures."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from tap_seam_search import search  # noqa: E402


def example():
    # a and b launch, c captures. a and b must remain together. Provide
    # TT min/max, FF min/max arrival shifts to every eligible third tap.
    taps = {"L": dict(xy=[0, 0], load=2, box=[0, 0, 1, 0]),
            "R": dict(xy=[8, 0], load=1, box=[8, 0, 8, 0]),
            "C": dict(xy=[4, 0], load=1, box=[4, 0, 4, 0], enabled=True)}
    regs = {"a": dict(group="ab", xy=[0, 0], tap="L", bounds={"C": [2, 5, 2, 6]}),
            "b": dict(group="ab", xy=[1, 0], tap="L", bounds={"C": [1, 4, 3, 7]}),
            "c": dict(group="c", xy=[8, 0], tap="R", bounds={"C": [-5, -2, -9, -5]})}
    return dict(complete_incident_tt_ff=True, taps=taps, regs=regs, radius=4, span=8,
                cap=4, setup_margin=1,
                paths=[["b", "c", 10, -10], [None, "a", 8, 6], ["a", None, 6, 2]])


def test_whole_component_and_external_edges():
    data = example()
    r = search(data)
    assert r["loads"] == {"L": 0, "R": 0, "C": 4}
    assert r["moves"] == [dict(path=0, members=["a", "b", "c"], tap="C",
                               max_um=4, ff_before=-10, ff_lower=-2)]
    assert data == example()


@pytest.mark.parametrize("key,value", [("span", 7), ("radius", 3), ("cap", 3),
                                       ("setup_margin", 2)])
def test_constraints(key, value):
    assert not search(dict(example(), **{key: value}))["moves"]


def test_reset_and_setup_either_side():
    for edge in [["a", None, 5, 9], [None, "a", 20, 5], [None, "c", 5, 20],
                 ["c", None, 20, 8], [None, "a", 10, -1]]:
        d = example()
        d["paths"].append(edge)
        assert not search(d)["moves"]


def test_bad_or_missing_evidence():
    d = example()
    d["regs"]["b"]["bounds"] = {}
    assert not search(d)["moves"]
    d["regs"]["b"]["bounds"]["C"] = [1, float("nan"), 0, 1]
    with pytest.raises(ValueError):
        search(d)
    with pytest.raises(ValueError):
        search(dict(example(), complete_incident_tt_ff=False))
    with pytest.raises(ValueError):
        search(dict(example(), paths=[["a", "b", 2, -4]]))


def test_shared_capacity_and_cumulative_timing():
    d = example()
    for name, row in example()["regs"].items():
        d["regs"][name+"2"] = dict(row, group=row["group"]+"2")
        d["taps"][row["tap"]]["load"] += 1
    d["paths"] += [["b2", "c2", 10, -9], [None, "a2", 8, 6]]
    r = search(d)
    assert len(r["moves"]) == 1 and r["loads"]["C"] == 4
    d["cap"] = 7
    assert len(search(d)["moves"]) == 2
    # Each move alone preserves the margin, both would cost 10 of 9 ps.
    d["paths"].append(["a", "c2", 9, 5])
    assert len(search(d)["moves"]) == 1


def test_landing_geometry_with_synthetic_clock_envelopes():
    # QC328 x_fw_i[423] chain origins rounded to um. Bounds and path
    # slacks are a synthetic activation test, never a timing prediction.
    positions = [(120, 855), (196, 885), (199, 883), (257, 878), (336, 885),
                 (307, 868), (300, 836), (292, 804), (284, 773), (319, 740)]
    taps = {"t45": dict(xy=[237, 845], load=998),
            "t113": dict(xy=[340, 904], load=953),
            "t112": dict(xy=[266, 857], load=924, enabled=True)}
    regs = {str(i): dict(group="launch" if i < 2 else "landing", xy=xy,
                         tap="t45" if i < 2 else "t113", bounds={})
            for i, xy in enumerate(positions)}
    paths = [[str(i), str(i+1), 60, -100 if i == 1 else 30] for i in range(9)]
    d = dict(complete_incident_tt_ff=True, taps=taps, regs=regs, radius=200, span=0,
             cap=1000, setup_margin=20, paths=paths)
    assert not search(d)["moves"]
    for i, row in regs.items():
        row["bounds"]["t112"] = [0, 10, 10, 20] if int(i) < 2 else [-10, 0, -20, -10]
    assert search(d)["loads"] == {"t45": 996, "t113": 945, "t112": 934}
