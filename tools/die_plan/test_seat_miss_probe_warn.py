"""COORD 11-29 seat_miss UNKNOWN: hard fail for sign-off / route kits; a private probe_only kit (goal <= grt) whose failing seat keys are all
UNKNOWN gets a typed WARN recorded in the lint (DEAD / CONFLICT still fail)"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_gen_lint as KGL  # noqa: E402
import seat_match as SM  # noqa: E402


def _scan(keys):
    return lambda kit: {"n": len(keys), "keys": keys, "dead": {}, "conflict": {}, "hint": {}}


def test_unknown_only_warns_for_probe_and_fails_otherwise(monkeypatch):
    monkeypatch.setattr(SM, "kit_scan", _scan({"a": "UNKNOWN", "b": "OK"}))
    assert SM.kit_lines("k")[0].startswith("SEAT-MISS WARN") and "UNKNOWN fails" in SM.kit_lines("k")[0]
    w = SM.kit_lines("k", unknown_warn=True)
    assert len(w) == 1 and w[0].startswith(SM.UNKNOWN_PROBE_WARN) and "1 of 2" in w[0]


def test_dead_still_fails_on_probe(monkeypatch):
    monkeypatch.setattr(SM, "kit_scan", _scan({"a": "UNKNOWN", "b": "DEAD-REG"}))
    assert SM.kit_lines("k", unknown_warn=True)[0].startswith("SEAT-MISS WARN")


def _lint(tmp_path, monkeypatch, line, probe):
    monkeypatch.setattr(SM, "kit_lines", lambda kd, unknown_warn=False: [line] if (unknown_warn or not line.startswith(SM.UNKNOWN_PROBE_WARN)) else [])
    return KGL.lint(tmp_path, yosys=False, probe_only=probe)


def test_lint_probe_warn_is_not_an_issue(tmp_path, monkeypatch):
    rec = _lint(tmp_path, monkeypatch, SM.UNKNOWN_PROBE_WARN + " probe-only: 1 of 2 ...", True)
    sm = rec["checks"]["seat_miss"]
    assert sm["verdict"] == "WARN" and sm["n_errors"] == 0 and sm["probe_only"] is True and sm["warnings"]
    assert not any(i.startswith("seat_miss") for i in rec["issues"])


def test_lint_unknown_fails_without_probe(tmp_path, monkeypatch):
    rec = _lint(tmp_path, monkeypatch, "SEAT-MISS WARN 0 of 2 ...; 1 UNKNOWN key(s) not judged (UNKNOWN fails; first: a)", False)
    assert rec["checks"]["seat_miss"]["verdict"] == "FAIL" and any(i.startswith("seat_miss") for i in rec["issues"])
