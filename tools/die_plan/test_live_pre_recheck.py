"""PREGAP 11-29: live_pre_recheck judges a live plan with the current START-SETTLE class; unreadable plans are UNCHECKED, never PASS."""
import json

import live_pre_recheck as L
import plan_gate_pre as G


def _ent(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    return {"plan": str(plan), "src": str(tmp_path), "kit_rtl": {}}


def test_fail_pass_and_unchecked(tmp_path):
    e = _ent(tmp_path)
    v, lines = L.recheck_die("qc", e, check=lambda t, p, sc, ab: ["FAIL START-SETTLE root_settle_cycles 64 < ready bound 1734"])
    assert v == "FAIL" and lines[0].startswith("qc FAIL START-SETTLE")
    v, lines = L.recheck_die("qc", e, check=lambda t, p, sc, ab: ["PASS START-SETTLE root_settle_cycles 1734 >= ready bound 1734"])
    assert v == "PASS"
    v, _ = L.recheck_die("qc", e, check=lambda t, p, sc, ab: ["WARN START-SETTLE check not run: no landing sidecar"])
    assert v == "UNCHECKED"
    v, _ = L.recheck_die("qc", {"plan": str(tmp_path / "gone.json")})
    assert v == "UNCHECKED"
    def boom(*a):
        raise ValueError("x")
    assert L.recheck_die("qc", e, check=boom)[0] == "UNCHECKED"


def test_main_rc_and_hbm_skipped(tmp_path, monkeypatch):
    e = _ent(tmp_path)
    kw = tmp_path / "kw.json"
    kw.write_text(json.dumps({"dies": {"hbm": {"plan": "x"}, "qc": e}}))
    monkeypatch.setattr(G, "check_startsettle", lambda t, p, sc=None, ab=None: ["FAIL START-SETTLE root_settle_cycles 64 < ready bound 1734"])
    out = tmp_path / "o.json"
    assert L.main(["--kit-wave", str(kw), "--json", str(out)]) == 1
    assert list(json.loads(out.read_text())) == ["qc"]
    monkeypatch.setattr(G, "check_startsettle", lambda t, p, sc=None, ab=None: ["PASS START-SETTLE ok"])
    assert L.main(["--kit-wave", str(kw)]) == 0
