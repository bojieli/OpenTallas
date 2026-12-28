"""PINEDGE (DIE-S81 12-26): landing pins that a grown outline left inside the block are named, as a warning."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402
import plan_gate_pre as P  # noqa: E402


def plan(tmp_path, pins, outline=(1000.0, 500.0), name="t1"):
    f = tmp_path / "p.json"
    f.write_text(json.dumps({"partition_types": {name: {"outline_um": list(outline), "clock": {"landing_contract": {"pins": pins}}}}}))
    return f


def pin(n, x, y):
    return {"port": n, "xy_um": [x, y]}


def test_pins_on_the_edge_are_silent(tmp_path):
    assert P.pinedge_findings(plan(tmp_path, [pin("a", 0.1, 200), pin("b", 1000, 200), pin("c", 400, 4.9), pin("d", 400, 495.0)])) == []


def test_one_line_per_type_and_edge(tmp_path):
    f = P.pinedge_findings(plan(tmp_path, [pin("e1", 928.7, 200), pin("e2", 920, 210), pin("n", 400, 480), pin("w", 6, 200), pin("s", 300, 9), pin("ok", 0, 9)]))
    assert [x.split(":")[0] for x in f] == [f"WARN PINEDGE t1 {e}" for e in ("east", "north", "south", "west")]
    assert "2 landing pin(s) 71.3..80 um inside the 1000x500 outline, e.g. e2 at (920, 210)" in f[0]
    assert "1 landing pin(s) 20 um" in f[1]


def test_outside_is_not_ours_and_an_unreadable_pin_is_named(tmp_path):
    assert P.pinedge_findings(plan(tmp_path, [pin("o", -30, 200)])) == []
    f = P.pinedge_findings(plan(tmp_path, [{"port": "x"}, {"port": "y", "xy_um": [1]}, "z"]))
    assert f == ["WARN PINEDGE-UNCHECKED t1: 3 landing pin(s) without a readable xy_um"]
    (tmp_path / "p.json").write_text("{")
    assert P.pinedge_findings(tmp_path / "p.json")[0].startswith("WARN PINEDGE-UNCHECKED ")


def test_the_gate_runs_it_and_it_never_blocks(tmp_path, monkeypatch):
    assert "PINEDGE" in P.CLASSES and "PINEDGE" in GP.REPORT_ONLY and "PINEDGE" not in GP.SKIP_IN_BLOCK
    f = plan(tmp_path, [pin("e1", 900, 200)])
    on = P._check_unscoped(tmp_path, f, skip=[c for c in P.CLASSES if c != "PINEDGE"])
    assert [x for x in on if "PINEDGE" in x and x.startswith("WARN ")] and not [x for x in on if x.startswith("FAIL ") and "PINEDGE" in x]
    assert not [x for x in P._check_unscoped(tmp_path, f, skip=list(P.CLASSES)) if "PINEDGE" in x]
