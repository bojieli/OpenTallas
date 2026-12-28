"""A SIGNED record says which checks failed, did not run, or left port hold to the parent; a held sign-off record carries the hold mark.
S81-LEAF-TIMING 12-25: kvi_h was SIGNED with no word about clock FAIL, face_guard FAIL and -72.72 ps at its ports; kvi_v (OT_AUTO_EXPORT=0) carried no mark."""
import os
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff as SO  # noqa: E402
import signoff_profile as SP  # noqa: E402
from test_signoff_profile import rec as base_rec  # noqa: E402


def _rec(**checks):
    r = base_rec(tt=10.0, ff=1.0, verdict="SIGNED")
    r["checks"].update(checks)
    return r


def test_failed_and_unrun_checks_are_named_and_the_verdict_stays():
    r = SP.apply(_rec(clock=dict(verdict="FAIL"), face_guard=dict(verdict="FAIL"), io_hold_parent=dict(verdict="NOT RUN"), drv=dict(verdict="PASS")), "minimal")
    assert r["verdict"] == "SIGNED"
    n = r["not_in_verdict"]
    assert {"clock", "face_guard"} <= set(n["failed"]) and "io_hold_parent" in n["not_run"] and "drv" not in n["failed"] + n["not_run"]
    line = SO.summary_line(r)
    assert "SIGNED" in line and re.search(r"NOT IN THE VERDICT: failed: [^;\]]*clock[^;\]]*face_guard", line)


def test_port_hold_left_to_the_parent_is_said(monkeypatch):
    monkeypatch.setattr(SP, "boundary_hold_metric", lambda rec: (-72.72, "ff"))
    r = SP.apply(_rec(), "minimal")
    assert r["not_in_verdict"]["port_hold_left_to_parent_ps"] == -72.72
    assert "port hold -72.72 ps left to the parent" in SO.summary_line(r)


def test_a_clean_record_says_nothing(monkeypatch):
    monkeypatch.setattr(SP, "boundary_hold_metric", lambda rec: (3.0, "ff"))
    r = _rec()
    r["checks"] = {k: dict(v, verdict="PASS") if isinstance(v, dict) and k not in SP.MINIMAL_GATES else v for k, v in r["checks"].items()}
    r = SP.apply(r, "minimal")
    assert r["not_in_verdict"]["text"] == "" and "NOT IN THE VERDICT" not in SO.summary_line(r)


@pytest.mark.parametrize("env,held", [("0", True), ("1", False), (None, False)])
def test_hold_mark(monkeypatch, env, held):
    monkeypatch.delenv("OT_AUTO_EXPORT", raising=False)
    if env is not None:
        monkeypatch.setenv("OT_AUTO_EXPORT", env)
    r = SO.auto_export_scan_mark(dict(profile="minimal", verdict="SIGNED"))
    assert ((r.get("auto_export") or {}).get("scan") is False) == held


def test_every_enqueued_record_is_marked_before_it_is_written():
    """run and rebind write the record and enqueue it: the mark has to be in the written bytes"""
    s = Path(SO.__file__).read_text()
    w = [m.start() for m in re.finditer(r'\(out / "signoff\.json"\)\.write_text\(json\.dumps\(rec', s)]
    assert len(w) == 3
    for p in w:
        assert "auto_export_scan_mark(rec)" in s[max(0, p - 260):p]
