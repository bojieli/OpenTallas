import json
import pytest
import qc_pub_latency as L


def w(tmp_path, d):
    p = tmp_path / "l.json"
    p.write_text(json.dumps(d))
    return p


def test_both_shapes(tmp_path):
    full = w(tmp_path, {"summary": {"passed": 1922, "failed": 0, "unobserved": 0, "verdict": "PASS"}, "lanes": []})
    assert L.latency_totals(full, 1922) == dict(passed=1922, failed=0, verdict="PASS", unobserved=0)
    probe = w(tmp_path, {"passed": 5, "fail": 0, "unobserved": 1917, "verdict": "INCOMPLETE"})
    assert L.latency_totals(probe)["passed"] == 5


def test_not_full_pass_and_missing_fields_name_the_file(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    with pytest.raises(ValueError, match="not a full PASS"):
        L.latency_totals(w(tmp_path, {"passed": 5, "fail": 0, "unobserved": 1917, "verdict": "INCOMPLETE"}), 1922)
    monkeypatch.delenv("OT_LATENCY_STRICT")
    assert L.latency_totals(w(tmp_path, {"passed": 5, "fail": 0, "unobserved": 1917, "verdict": "INCOMPLETE"}), 1922)["unobserved"] == 1917   # advisory
    with pytest.raises(ValueError, match="no passed/failed/verdict"):
        L.latency_totals(w(tmp_path, {"lanes": []}))
