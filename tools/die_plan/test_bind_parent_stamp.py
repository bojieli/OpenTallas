"""T11 (R42-TRIAGE, KV-AREA-HUB varF): bind_report.json names the parent plan; a wrong parent stops the bind.  No RTL, no container."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B  # noqa: E402

GOOD = "3916d45f3c23a7e1" + "0" * 48
WRONG = "9c35050331811b16" + "0" * 48          # varF: base-lineage plan, not the intended start


def test_parent_check_accepts_the_expected_parent_and_prefixes():
    assert B.parent_stamp_check(GOOD, GOOD) is None
    assert B.parent_stamp_check(GOOD, GOOD[:16]) is None
    assert B.parent_stamp_check(GOOD[:16], GOOD) is None
    assert B.parent_stamp_check(None, None) is None                      # nothing expected: backward compatible


def test_wrong_parent_fails_the_negative_control():
    err = B.parent_stamp_check(WRONG, GOOD)                              # varF: plan_before 9c35..., should be 3916...
    assert err and "wrong lineage" in err and "9c35050331811b16" in err and "3916d45f3c23a7e1" in err
    assert "unknown" in B.parent_stamp_check(None, GOOD)                 # expecting a parent without stating one
    assert B.parent_stamp_check(WRONG[:8], WRONG[:8])                    # too short a stamp proves nothing


def test_bind_main_stops_and_stamps_the_report(tmp_path, monkeypatch, capsys):
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "out"
    monkeypatch.setattr(B, "_seal_gate", lambda who: 0, raising=False)
    rc = B.main(["bind", str(plan), "--out", str(out), "--parent-plan-sha256", WRONG, "--expect-parent-sha256", GOOD])
    assert rc == 2
    rep = json.loads((out / "bind_report.json").read_text())
    assert rep["parent_plan_sha256"] == WRONG and rep["n_errors"] == 1 and rep["errors"][0].startswith("PARENT_PLAN")
    assert "plan_sha256" in rep
    B._GATE_PLAN.pop("parent", None)


def test_stamp_plan_adds_parent_only_when_given():
    B._GATE_PLAN.pop("parent", None)
    assert "parent_plan_sha256" not in B._stamp_plan({"errors": []})
    B._GATE_PLAN["parent"] = GOOD
    try:
        assert B._stamp_plan({"errors": []})["parent_plan_sha256"] == GOOD
    finally:
        B._GATE_PLAN.pop("parent", None)
