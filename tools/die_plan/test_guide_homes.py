import json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import guide_homes as GH


class FakeD:
    def __init__(self, cells):
        self.cells = cells


def plan():
    return {"partition_types": {"t": {
        "outline_um": [400.0, 1000.0],
        "contents": [{"inst": "u_a"}, {"inst": "u_b"}],
        "buses": [{"name": "a_o", "width": 100, "face": "N", "window_um": [100, 120], "leaf": "u_a.o"},
                  {"name": "b_o", "width": 10, "face": "S", "window_um": [300, 310], "leaf": "u_b.o"}],
        "hard_cores": [], "reach_homes": []}}}


def cells(inst, x, y, n=400):
    return {(inst, i): ("S", "DFF", x, y, x + 1.0, y + 0.3, f"u_bound.{inst}.r{i}") for i in range(n)}


def test_far_module_gets_guide_near_pins_and_near_module_is_left():
    c = {}
    c.update(cells("u_a", 100.0, 100.0))      # pins at the N face (y=1000): 900 um away
    c.update(cells("u_b", 300.0, 20.0))       # S pins at y=0: home
    p, rep = GH.build(plan(), "t", FakeD(c), fill=0.15, min_dist=200.0)
    g = p["partition_types"]["t"]["placement_guides"]
    assert [x["inst"] for x in g] == ["u_a"]
    b = g[0]["bbox_um"]
    assert 0 <= b[0] < b[2] <= 400 and 0 <= b[1] < b[3] <= 1000
    assert b[3] > 850                              # moved up to the N face
    assert (b[2] - b[0]) * (b[3] - b[1]) >= 400 * 0.27 / 0.15 * 0.99
    assert rep["skipped"][0]["why"] == "home"


def test_idempotent_and_keeps_other_guides():
    c = cells("u_a", 100.0, 100.0)
    pl = plan()
    pl["partition_types"]["t"]["placement_guides"] = [{"inst": "u_z", "bbox_um": [300, 0, 350, 50], "kind": "soft_region"}]
    p1, _ = GH.build(pl, "t", FakeD(c))
    p2, _ = GH.build(json.loads(json.dumps(p1)), "t", FakeD(c))
    assert p1["partition_types"]["t"]["placement_guides"] == p2["partition_types"]["t"]["placement_guides"]
    assert {g["inst"] for g in p1["partition_types"]["t"]["placement_guides"]} == {"u_z", "u_a"}


def test_home_preferred_and_edge_clamped():
    pl = plan()
    pl["partition_types"]["t"]["reach_homes"] = [{"name": "h", "rect_um": [100.0, 800.0, 300.0, 960.0], "buses": ["a_o"]}]
    pl["partition_types"]["t"]["hard_cores"] = [{"inst": "u_bound.u_a.m", "origin_um": [90.0, 880.0], "outline_um": [20.0, 20.0]}]
    c = cells("u_a", 100.0, 100.0, 4000)
    p, rep = GH.build(pl, "t", FakeD(c), fill=0.5, min_dist=100.0)
    b = p["partition_types"]["t"]["placement_guides"][0]["bbox_um"]
    assert b[0] >= 6 and b[2] <= 394 and b[3] <= 994
    assert 100 <= b[0] and b[2] <= 300 and 800 <= b[1] and b[3] <= 960      # inside the home
    assert GH.rect_overlap(b, [85.68, 875.68, 114.32, 904.32]) == 0          # off the hard core
