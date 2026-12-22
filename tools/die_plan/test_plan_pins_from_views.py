"""plan_pins_from_views: effective plan (loader slide), missing/size/shape/outline problems, instance orientation, seam check, indentation, stability.
The effective plan is built with the REAL landing_contract.separate_pins on a SimpleNamespace plan (a full schema.Plan needs a whole die plan);
the tool itself calls load_effective(), which main() resolves at run time, so the tests swap exactly that one function."""
import copy
import json
import os
import sys
import tempfile
from types import SimpleNamespace

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import landing_contract as LC  # noqa: E402
import plan_pins_from_views as M  # noqa: E402

LAYERS = {"M7": {"dir": "V", "pitch_um": 0.064, "offset_um": 0.032}, "M6": {"dir": "H", "pitch_um": 0.064, "offset_um": 0.032}}


def eff_loader(path):
    raw = json.load(open(path))
    P = SimpleNamespace(types=copy.deepcopy(raw["partition_types"]), layers=LAYERS, layer_budget={"partition_signal_max": "M7"})
    for t in sorted(P.types):
        s = LC.separate_pins(P, t)
        if s is not None:
            P.types[t] = s
    P.raw, P.clock = raw, raw.get("clock", {})
    return P


@pytest.fixture(autouse=True)
def _loader(monkeypatch):
    monkeypatch.setattr(M, "load_effective", eff_loader)


def pin(name, x, y, kind="ctl", d="out"):
    return {"name": name, "dir": d, "kind": kind, "layer": "M7", "xy_um": [x, y], "epoch": False}


def plan(types, parts=(), edges=()):
    return {"partition_types": types, "partitions": list(parts), "clock": {"landing_network": {"edges": list(edges)}}}


def ty(w, h, pins, edge=()):
    return {"outline_um": [w, h], "clock": {"landing_contract": {"pins": pins}, "edge_clocks": list(edge)}}


def lef(w, h, pins, extra=""):
    out = "MACRO m\n  SIZE %s BY %s ;\n" % (w, h)
    for n, shapes in pins.items():
        out += "  PIN %s\n    PORT\n" % n
        for r in shapes:
            out += "      LAYER M7 ;\n        RECT %s %s %s %s ;\n" % r
        out += "    END\n  END %s\n" % n
    return out + extra + "END m\n"


def rect(x, y):
    return (x - 0.04, y - 0.216, x + 0.04, y + 0.216)


def run(p, views, extra=(), indent=None):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "v"))
    for t, text in views.items():
        os.makedirs(os.path.join(d, "v", t))
        open(os.path.join(d, "v", t, t + ".lef"), "w").write(text)
    pp = os.path.join(d, "p.json")
    open(pp, "w").write(json.dumps(p, indent=indent, separators=None if indent else (",", ":")))
    rc = M.main([pp, os.path.join(d, "o.json"), "--views", os.path.join(d, "v"), *extra])
    out = json.load(open(os.path.join(d, "o.json"))) if os.path.exists(os.path.join(d, "o.json")) else None
    return rc, out, json.load(open(os.path.join(d, "o.json.pins.receipt.json")))


def simple(view_y=12.576, extra_pin=True):
    p = plan({"t": ty(100.0, 50.0, [pin("a", 2.144, 10.0), pin("b", 2.144, 10.0)] if extra_pin else [pin("a", 2.144, 10.0)])})
    v = lef(100, 50, {"a": [rect(2.144, 10.0)], "b": [rect(2.144, view_y)]})
    return p, {"t": v}


def test_effective_plan_is_compared_and_the_raw_text_is_written_and_stable():
    p, v = simple()
    rc, out, rec = run(p, v)
    assert rc == 0
    got = {q["name"]: q["xy_um"] for q in out["partition_types"]["t"]["clock"]["landing_contract"]["pins"]}
    assert got == {"a": [2.144, 10.0], "b": [2.144, 12.576]}      # raw text now equals the counted block: a second load moves nothing
    # on RAW input (no loader slide) the b pin would look unchanged at 10.0 -> the same pin differs by 2.576 either way, but the loader slid it
    # to 12.304: the effective_old in the receipt proves the comparison used the loaded plan
    eo = [c for c in rec["detail"] if c["name"] == "b"][0]["effective_old"]
    assert eo != [2.144, 10.0] and eo[0] == pytest.approx(2.144, abs=0.1)


def test_a_second_run_on_the_output_changes_nothing():
    p, v = simple()
    d = tempfile.mkdtemp()
    rc, out, _ = run(p, v)
    rc2, out2, rec2 = run(out, v)
    assert rc2 == 0 and rec2["candidates"] == 0 and out2 == out


def test_missing_pin_is_listed_and_nothing_is_written():
    p, v = simple()
    v = {"t": lef(100, 50, {"a": [rect(2.144, 10.0)]})}
    rc, out, rec = run(p, v)
    assert rc == 1 and out is None
    assert any(x.get("name") == "b" and "missing" in x["why"] for x in rec["problems"])


def test_size_mismatch_is_listed_and_nothing_is_written():
    p, v = simple()
    rc, out, rec = run(p, {"t": v["t"].replace("SIZE 100 BY 50", "SIZE 99 BY 50")})
    assert rc == 1 and out is None and "SIZE" in rec["problems"][0]["why"]


def test_pin_with_several_shapes_is_refused_unless_bbox_is_declared():
    p, v = simple()
    two = lef(100, 50, {"a": [rect(2.144, 10.0)], "b": [rect(2.144, 12.0), rect(2.144, 13.0)]})
    rc, out, rec = run(p, {"t": two})
    assert rc == 1 and out is None and "2 shapes" in rec["problems"][0]["why"]
    rc, out, rec = run(p, {"t": two}, ("--multi-shape", "bbox"))
    assert rc == 0
    assert [q for q in out["partition_types"]["t"]["clock"]["landing_contract"]["pins"] if q["name"] == "b"][0]["xy_um"] == [2.144, 12.5]


def test_pin_outside_the_outline_is_refused():
    p, v = simple()
    rc, out, rec = run(p, {"t": lef(100, 50, {"a": [rect(2.144, 10.0)], "b": [rect(2.144, 60.0)]})})
    assert rc == 1 and out is None and "outside the outline" in rec["problems"][0]["why"]


def test_type_without_view_is_counted_but_named_type_without_view_is_a_problem():
    p, v = simple()
    p["partition_types"]["u"] = ty(10, 10, [])
    rc, out, rec = run(p, v)
    assert rc == 0 and rec["no_view"] == ["u"]
    rc, out, rec = run(p, v, ("--types", "u"))
    assert rc == 1


def test_indented_plan_text_is_edited_too():
    p, v = simple()
    rc, out, rec = run(p, v, indent=2)
    assert rc == 0 and rec["written"] == 1


def test_output_must_be_a_new_file():
    d = tempfile.mkdtemp()
    f = os.path.join(d, "p.json")
    open(f, "w").write("{}")
    assert M.main([f, f, "--views", d]) == 2


# ---------------------------------------------------------------------------------------------- orientation and the seam
def seam_plan(orient_b, a_y, b_y, b_view_y):
    types = {"A": ty(100.0, 50.0, [pin("o", 95.0, a_y)]), "B": ty(100.0, 50.0, [pin("i", 5.0, b_y)])}
    parts = [{"name": "a", "type": "A", "orient": "R0", "origin_um": [0, 0]}, {"name": "b", "type": "B", "orient": orient_b, "origin_um": [100, 0]}]
    edges = [{"id": "e", "kind": "ctl", "src": {"part": "a", "bus": "o"}, "dst": {"part": "b", "bus": "i"}}]
    views = {"A": lef(100, 50, {"o": [rect(95.0, a_y)]}), "B": lef(100, 50, {"i": [rect(5.0, b_view_y)]})}
    return plan(types, parts, edges), views


def test_mirrored_instance_frame_is_the_types_own_frame():
    # B is MX: own y 10 is die y 40.  A's pin sits at die y 40, so the pair meets in the plan; the counted block of B has the pin at own y 10
    # (unchanged) -> still meets.  Moving B's own y to 40 would put it at die y 10: LOST.  An R0-only (frame-blind) check cannot tell.
    p, v = seam_plan("MX", 40.0, 10.0, 10.0)
    rc, out, rec = run(p, v, ("--tol", "0.1"))
    assert rc == 0 and rec["seam"]["meet_before"] == 1
    p, v = seam_plan("MX", 40.0, 10.0, 40.0)
    rc, out, rec = run(p, v, ("--lost-pairs", "write-and-list"))
    assert rec["seam"]["meet_before"] == 1 and rec["seam"]["meet_after"] == 0 and rec["seam"]["lost_edges"][0]["edge"] == "e"
    assert rec["seam"]["lost_edges"][0]["offset_after_um"] == pytest.approx(30.0, abs=0.1)
    # the same numbers with B R0: own y 40 is die y 40 -> the move is a no-loss one
    p, v = seam_plan("R0", 40.0, 10.0, 40.0)
    p["partition_types"]["A"]["clock"]["landing_contract"]["pins"][0]["xy_um"] = [95.0, 10.0]
    v["A"] = lef(100, 50, {"o": [rect(95.0, 10.0)]})
    rc, out, rec = run(p, v, ("--lost-pairs", "write-and-list"))
    assert rec["seam"]["meet_before"] == 1


def test_lost_pair_is_left_out_not_written_by_default():
    p, v = seam_plan("R0", 10.0, 10.0, 12.0)
    rc, out, rec = run(p, v)
    assert rec["seam"]["lost_after"] == 0 and len(rec["left_out"]) == 1 and rec["left_out"][0]["lost_edge"] == "e"
    assert rc == 0 and rec["written"] == 0
    assert out["partition_types"]["B"]["clock"]["landing_contract"]["pins"][0]["xy_um"] == [5.0, 10.0]


def test_unstable_write_is_refused():
    """a loader that moves a written pin again: write -> load -> not at the counted position."""
    p, v = simple()
    o = M.load_effective
    def bad(path):
        P = o(path)
        for q in P.types["t"]["clock"]["landing_contract"]["pins"]:
            if q["name"] == "b" and q["xy_um"][1] == 12.576:
                q["xy_um"] = [2.144, 14.0]
        return P
    M.load_effective = bad
    try:
        rc, out, rec = run(p, v)
    finally:
        M.load_effective = o
    assert rc == 1 and out is None and "not at the counted position" in rec["problems"][0]["why"]


def test_raw_text_is_written_even_when_the_loader_already_slid_the_pin_onto_the_counted_site():
    p, v = simple()
    d = tempfile.mkdtemp()
    f = os.path.join(d, "p.json")
    open(f, "w").write(json.dumps(p))
    ey = [q for q in eff_loader(f).types["t"]["clock"]["landing_contract"]["pins"] if q["name"] == "b"][0]["xy_um"][1]
    assert ey != 10.0
    rc, out, rec = run(p, {"t": lef(100, 50, {"a": [rect(2.144, 10.0)], "b": [rect(2.144, ey)]})})
    assert rc == 0 and rec["written"] == 1                      # raw 10.0 -> the counted site; otherwise a neighbour's write would re-slide it
    assert [q for q in out["partition_types"]["t"]["clock"]["landing_contract"]["pins"] if q["name"] == "b"][0]["xy_um"][1] == round(ey, 6)
