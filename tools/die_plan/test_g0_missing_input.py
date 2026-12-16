"""G0-MISSING-INPUT-1216 (KV-HUBC 12-16): a plan placed outside its source tree crashed G0 (check.py) on a missing plan-relative input
(census_rows_v32.tsv.gz) with no verdict.  A missing input is a FAIL verdict with the path, in g0_report.json and on stdout."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check as G0  # noqa: E402


def _outside_plan(tmp_path):
    """tiny plan copied OUT of its tree, declaring a census whose rows are plan-relative (../census/..., as the KV plan does)"""
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["census"] = [{"rows": "../census/census_rows_v32.tsv.gz", "map": "census_map.json"}]
    d = tmp_path / "outside" / "work"
    d.mkdir(parents=True)
    p = d / "plan.json"
    p.write_text(json.dumps(raw))
    return p


def test_missing_census_rows_is_a_fail_verdict_not_a_crash(tmp_path, capsys):
    p = _outside_plan(tmp_path)
    out = tmp_path / "g0"
    rc = G0.main([str(p), "--out", str(out), "--quiet"])
    rep = json.loads((out / "g0_report.json").read_text())
    assert rc == 1 and rep["verdict"] == "FAIL"
    msgs = [i["msg"] for i in rep["findings"] if i["level"] == "ERROR" and i["check"] == "census"]
    assert any("census_rows_v32.tsv.gz" in m and "outside its tree" in m for m in msgs), msgs
    assert "G0 FAIL" in capsys.readouterr().out


def test_any_missing_input_crash_is_a_fail_verdict(tmp_path, monkeypatch, capsys):
    p = _outside_plan(tmp_path)

    def run(*_a, **_k):
        raise FileNotFoundError(2, "No such file or directory", str(tmp_path / "outside" / "x" / "landing_r8.json"))
    monkeypatch.setattr(G0, "run", run)
    out = tmp_path / "g0b"
    rc = G0.main([str(p), "--out", str(out), "--quiet"])
    rep = json.loads((out / "g0_report.json").read_text())
    assert rc == 1 and rep["verdict"] == "FAIL" and rep["findings"][0]["check"] == "input_missing"
    assert "landing_r8.json" in rep["summary"]["missing_input"]
    assert "G0 FAIL: 1 errors (missing input" in capsys.readouterr().out


def test_an_os_error_after_the_verdict_does_not_overwrite_it(tmp_path, monkeypatch):
    """only reading inputs is guarded: a BrokenPipe while printing (check.py plan | head) is not turned into 'input not found'"""
    p = _outside_plan(tmp_path)

    def verdict(*_a, **_k):
        raise BrokenPipeError(32, "Broken pipe")
    monkeypatch.setattr(G0, "run", lambda *a, **k: (None, {}))
    monkeypatch.setattr(G0, "_verdict", verdict)
    out = tmp_path / "g0c"
    try:
        G0.main([str(p), "--out", str(out), "--quiet"])
        raise AssertionError("BrokenPipeError swallowed")
    except BrokenPipeError:
        pass
    assert not (out / "g0_report.json").exists()
