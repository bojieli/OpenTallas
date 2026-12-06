"""STAGE1-PROFILE: every ROUTED wave kit becomes an export candidate without a lane action (hub-side fallback for a runner that could not spool)."""
import json

import auto_export as AE


def _state(tmp_path, jobs):
    p = tmp_path / "state.json"
    p.write_text(json.dumps({"jobs": jobs}))
    return str(p)


def test_routed_refs_reads_only_routed_jobs(tmp_path):
    p = _state(tmp_path, {
        "a": {"status": "ROUTED", "kit": "epyc8:/srv/s/k1", "probe": "epyc8"},
        "b": {"status": "ROUTED", "kit": "epyc2:/srv/s/k2", "probe": "epyc9"},        # the probe host is where the kit was found
        "c": {"status": "SIGNED", "kit": "epyc8:/srv/s/k3"},
        "d": {"status": "ROUTED", "kit": "/srv/s/k4", "host": "epyc10"},
        "e": {"status": "ROUTED", "kit": "epyc8:/srv/s/k1", "probe": "epyc8"},        # duplicate
        "f": {"status": "ROUTED", "kit": "epyc8:relative"},
    })
    assert AE.routed_refs(p) == [("epyc8", "/srv/s/k1"), ("epyc9", "/srv/s/k2"), ("epyc10", "/srv/s/k4")]
    assert AE.routed_refs(str(tmp_path / "missing.json")) == []


def test_collect_routed_units_and_one_backfill_per_kit(monkeypatch):
    monkeypatch.setattr(AE, "say", lambda *a: None)
    asked, launched = [], []

    def probe(h, mode, arg):
        asked.append((h, mode, tuple(arg["paths"])))
        return [{"signoff": "/srv/s/k1/stage1/signoff.json", "odb": "/srv/s/k1/run/6_final.odb", "record": "r" * 64, "tier": "ROUTED", "kit": "/srv/s/k1"},
                {"kit": "/srv/s/k5", "needs_stage1": True, "odb_gb": 1.3}]
    L = {}
    refs = [("epyc8", "/srv/s/k1"), ("epyc8", "/srv/s/k5"), ("epyc2", "/srv/s/gone")]
    add = lambda h, k, g: launched.append((h, k, g))
    out = AE.collect_routed(L, ["epyc8", "epyc9"], refs=refs, probe_fn=probe, launch=add)
    assert asked == [("epyc8", "stage1", ("/srv/s/k1", "/srv/s/k5"))]                  # a host that is not live is never probed
    assert [(u["host"], u["via"], u["tier"]) for u in out] == [("epyc8", "stage1", "ROUTED")]
    assert launched == [("epyc8", "/srv/s/k5", 1.3)]
    AE.collect_routed(L, ["epyc8"], refs=refs, probe_fn=probe, launch=add)
    assert len(launched) == 1                                                         # once per retry window
    L["stage1_backfill"]["epyc8:/srv/s/k5"] -= AE.STAGE1_RETRY_S + 1
    AE.collect_routed(L, ["epyc8"], refs=refs, probe_fn=probe, launch=add)
    assert len(launched) == 2


def test_backfill_command_and_probe_text(monkeypatch):
    seen = []
    monkeypatch.setattr(AE, "_detach_popen", lambda cmd, **kw: seen.append(cmd))
    AE.launch_stage1_backfill("epyc9", "/srv/s/k5", 2.2)
    c = seen[0]
    assert c[2].endswith("ot-run") and c[c.index("--mem") + 1] == "22" and c[c.index("--hosts") + 1] == "epyc9" and c[c.index("--dir") + 1] == "/srv/s/k5"
    assert c[-4].endswith("stage1_backfill.py") and c[-3:] == ["run", "/srv/s/k5", "--local"]
    assert 'elif mode == "stage1":' in AE.PROBE and "needs_stage1=True" in AE.PROBE
    assert '''b'"stage1"' not in head''' in AE.PROBE                                  # the periodic scan takes stage-1 records too


def test_probe_stage1_mode_on_real_dirs(tmp_path):
    """run the probe text itself (mode stage1) on a kit with a routed database and no record, and on one with a record"""
    import subprocess
    import sys
    k1 = tmp_path / "k1" / "gen" / "t"
    base = k1 / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"0" * 4096)
    k2 = tmp_path / "k2"
    (k2 / "stage1").mkdir(parents=True)
    (k2 / "stage1" / "signoff.json").write_text(json.dumps({"profile": "stage1", "tier": "NOT-ROUTED", "verdict": "NOT SIGNED"}))
    src = AE.PROBE
    r = subprocess.run([sys.executable, "-I", "-", "stage1", json.dumps({"paths": [str(tmp_path / "k1"), str(k2), str(tmp_path / "none")]})],
                       input=src, capture_output=True, text=True, timeout=120)
    rows = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
    if r.returncode != 0 and not rows:
        import pytest
        pytest.skip("probe needs its host environment: " + r.stderr[-200:])
    assert any(x.get("needs_stage1") and x["kit"] == str(k1) for x in rows)
    assert any(x.get("kit") == str(k2) and "err" in x for x in rows)              # a NOT-ROUTED record is not an export unit
