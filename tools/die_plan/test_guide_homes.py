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
