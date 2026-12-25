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


def test_different_layers_same_coordinate_is_not_a_collision():
    """bit 0 of an M4 and an M5 port sits at 207.48 on both: one coordinate, two layers, two pin sites"""
    raw = _plan(win2=(200.0, 230.0))
    for p in raw["ports"]:
        p["width"] = 1
    raw["ports"][0]["layers"], raw["ports"][1]["layers"] = ["M4"], ["M5"]
    out = PO.findings(raw, "x.json")
    assert len(out) == 1 and "WARN" not in out[0], out
    raw["ports"][1]["layers"] = ["M4"]                      # same layer: now the two collide
    assert PO.findings(raw, "x.json")[0].startswith("WARN ADV-PORT-OVERLAP type A face E")


def test_port_with_only_face_or_only_window_is_skipped():
    raw = _plan(win2=(200.0, 230.0))
    del raw["ports"][1]["window_um"]
    out = PO.findings(raw, "x.json")
    assert len(out) == 1 and out[0].startswith("# ADV-PORT-OVERLAP: 2 ports"), out
    raw = _plan(win2=(200.0, 230.0))
    del raw["ports"][1]["face"]
    out = PO.findings(raw, "x.json")
    assert len(out) == 1 and out[0].startswith("# ADV-PORT-OVERLAP: 2 ports"), out


def test_die_source_port_ends_on_the_port_face():
    """src @die: the dst end sits on the port face itself (not the opposite one)"""
    raw = _plan(win2=(200.0, 230.0))
    for i, bus in ((0, "x_i"), (1, "y_i")):
        raw["ports"][i].update(src={"part": "@die", "bus": "in"}, dst={"part": "b", "bus": bus})
    out = PO.findings(raw, "x.json")
    assert out[0].startswith("WARN ADV-PORT-OVERLAP type B face E: 1 colliding port pair(s), 8 shared"), out
    assert len(out) == 2, out


def test_error_only_case_has_no_collision_and_a_summary():
    raw = _plan()
    raw["ports"][1]["window_um"] = [300.0, 301.0]
    out = PO.findings(raw, "x.json")
    assert len(out) == 2 and out[0].startswith("WARN ADV-PORT-OVERLAP port p2: pin positions not computed ("), out
    assert out[1] == ("WARN ADV-PORT-OVERLAP summary: 2 ports, 0 colliding port pair(s), 0 colliding position(s), "
                      "1 port(s) not computed"), out


def test_more_than_max_lines_groups_are_truncated_summary_last():
    raw = _plan()
    n = PO.MAX_LINES + 2
    raw["partition_types"] = {"B": {"outline_um": [400.0, 400.0]}}
    raw["partitions"], raw["ports"] = [], []
    for i in range(n):
        raw["partition_types"][f"T{i}"] = {"outline_um": [400.0, 400.0]}
        raw["partitions"] += [{"name": f"s{i}", "type": f"T{i}", "origin_um": [100.0, 100.0]},
                              {"name": f"d{i}a", "type": "B", "origin_um": [500.0, 100.0]},
                              {"name": f"d{i}b", "type": "B", "origin_um": [500.0, 500.0]}]
        for j in "ab":
            raw["ports"].append({"id": f"p{i}{j}", "src": {"part": f"s{i}", "bus": f"{j}_o"}, "dst": {"part": f"d{i}{j}", "bus": f"{j}_i"},
                                 "width": 8, "face": "E", "window_um": [200.0, 230.0], "layers": ["M6", "M4"]})
    out = PO.findings(raw, "x.json")
    assert len(out) == PO.MAX_LINES + 1, len(out)
    assert all(x.startswith("WARN ADV-PORT-OVERLAP type T") for x in out[:-1]), out
    assert out[-1].startswith(f"WARN ADV-PORT-OVERLAP summary: {2 * n} ports, {n} colliding port pair(s)"), out[-1]


def test_typeless_partition_is_skipped_before_port_pins(monkeypatch):
    """a scoped PRE keeps every port: a partition without a type is neither printed as 'type None' nor priced"""
    import schema
    raw = _plan(win2=(200.0, 230.0))
    for q in raw["partitions"]:
        if q["name"] in ("a", "b", "c"):
            q["type"] = None
    calls = []
    real = schema.Plan.port_pins
    monkeypatch.setattr(schema.Plan, "port_pins", lambda self, pid: (calls.append(pid), real(self, pid))[1])
    out = PO.findings(raw, "x.json")
    assert calls == [] and len(out) == 1 and "type None" not in out[0] and "WARN" not in out[0], (calls, out)
    raw = _plan(win2=(200.0, 230.0))                       # only the dst partitions out of scope: the typed src end still collides
    raw["partitions"][1]["type"] = raw["partitions"][2]["type"] = None
    out = PO.findings(raw, "x.json")
    assert out[0].startswith("WARN ADV-PORT-OVERLAP type A face E") and "type None" not in " ".join(out), out


def test_near_but_distinct_coordinates_are_not_a_collision():
    """M4 pins 222.504 / 223.272 (and 207.48 / 207.768) are < 1 um apart but are different pin sites"""
    raw = _plan(win2=(200.0, 231.0))
    for p in raw["ports"]:
        p["width"], p["layers"] = 1, ["M4"]
    raw["ports"][0]["window_um"] = [200.0, 230.0]
    out = PO.findings(raw, "x.json")
    assert len(out) == 1 and "WARN" not in out[0], out


def test_untyped_partition_end_is_never_recorded_or_printed():
    """two ports meeting at one untyped dst, and two leaving one untyped src: their pin sites are not reported as 'type None'"""
    raw = _plan(win2=(200.0, 230.0))                       # p1 a->b, p2 a->c, same window
    raw["partitions"][0]["type"] = None                    # untyped common src a: the typed dsts b, c do not collide
    out = PO.findings(raw, "x.json")
    assert len(out) == 1 and "WARN" not in out[0], out
    raw = _plan(win2=(200.0, 230.0))
    raw["partitions"].append({"name": "a2", "type": "A", "origin_um": [100.0, 500.0]})
    raw["ports"][1].update(src={"part": "a2", "bus": "y_o"}, dst={"part": "b", "bus": "y_i"})   # common dst b
    raw["partitions"][1]["type"] = None                    # untyped common dst b: the typed srcs a, a2 do not collide
    out = PO.findings(raw, "x.json")
    assert len(out) == 1 and "WARN" not in out[0], out
