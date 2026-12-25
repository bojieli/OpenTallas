"""ADV-PORT-OVERLAP: two ports on one partition face holding the same (layer, coord) are flagged (WARN, naming the type
and counts); disjoint windows, faces and a widened-then-restored window are the controls."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adv_port_overlap as PO  # noqa: E402


def _plan(win2=(300.0, 330.0), face2="E"):
    """a (type A) drives b and c (type B) over two ports on a's E face: windows 200-230 and win2."""
    t = {"outline_um": [400.0, 400.0]}
    return {"die": {"name": "t", "outline_um": [2000, 2000], "reach_um": 405}, "lanes": [],
            "partition_types": {"A": dict(t), "B": dict(t)},
            "partitions": [{"name": "a", "type": "A", "origin_um": [100.0, 100.0]},
                           {"name": "b", "type": "B", "origin_um": [500.0, 100.0]},
                           {"name": "c", "type": "B", "origin_um": [500.0, 500.0]}],
            "ports": [{"id": "p1", "src": {"part": "a", "bus": "x_o"}, "dst": {"part": "b", "bus": "x_i"}, "width": 8,
                       "face": "E", "window_um": [200.0, 230.0], "layers": ["M6", "M4"]},
                      {"id": "p2", "src": {"part": "a", "bus": "y_o"}, "dst": {"part": "c", "bus": "y_i"}, "width": 8,
                       "face": face2, "window_um": list(win2), "layers": ["M6", "M4"]}]}


def test_disjoint_windows_green():
    out = PO.findings(_plan(), "x.json")
    assert len(out) == 1 and out[0].startswith("# ADV-PORT-OVERLAP") and "WARN" not in out[0], out


def test_same_window_red_names_type_and_counts():
    out = PO.findings(_plan(win2=(200.0, 230.0)), "x.json")
    assert out[0].startswith("WARN ADV-PORT-OVERLAP type A face E: 1 colliding port pair(s), 9 shared"), out
    assert "p1 x p2" in out[0] and "BUILT" in out[0]
    assert out[-1].endswith("1 colliding port pair(s), 9 colliding position(s), 0 port(s) not computed"), out


def test_widen_then_restore():
    raw = _plan()
    assert "WARN" not in PO.findings(raw, "x.json")[0]
    red = copy.deepcopy(raw)
    red["ports"][1]["window_um"] = [200.0, 230.0]          # p2 widened down over p1's window
    assert PO.findings(red, "x.json")[0].startswith("WARN ADV-PORT-OVERLAP type A face E")
    red["ports"][1]["window_um"] = [300.0, 330.0]          # restored
    assert "WARN" not in PO.findings(red, "x.json")[0]


def test_other_face_is_not_a_collision():
    raw = _plan(win2=(200.0, 230.0), face2="N")
    assert "WARN" not in PO.findings(raw, "x.json")[0]


def test_unplaceable_port_is_named_not_clean():
    raw = _plan()
    raw["ports"][1]["window_um"] = [300.0, 301.0]          # 8 pins cannot sit on whole tracks in 1 um
    out = PO.findings(raw, "x.json")
    assert any("p2: pin positions not computed" in x for x in out), out


def test_registered_in_plan_advisory():
    src = (HERE / "plan_advisory.py").read_text()
    assert '("PORT-OVERLAP", "adv_port_overlap")' in src


def test_dst_end_collision_is_on_the_opposite_face():
    """two ports from different sources into one dst partition: only the dst end collides, on the face opposite the port face"""
    raw = _plan(win2=(200.0, 230.0))
    raw["partitions"].append({"name": "a2", "type": "A", "origin_um": [100.0, 500.0]})
    raw["ports"][1].update(src={"part": "a2", "bus": "y_o"}, dst={"part": "b", "bus": "y_i"})
    out = PO.findings(raw, "x.json")
    assert out[0].startswith("WARN ADV-PORT-OVERLAP type B face W: 1 colliding port pair(s), 9 shared"), out
    assert len(out) == 2, out
