"""STAGE1-PROFILE: a stage-1 kit's chain ends at the routed record (ROUTED, exit 0): no timing sign-off, no routed LEC."""
import json
import sys
from pathlib import Path

import pytest

import signoff_chain as C
import autopilot as AP


def _kit(tmp_path, stage="1", tier="ROUTED", record=True):
    k = tmp_path / "kit"
    base = k / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"odb")
    (k / "signoff.py").write_text("")
    (k / "run_kit.sh").write_text("")
    if stage is not None:
        (k / "stage").write_text(stage + "\n")
    return k


def _runner(k, tier="ROUTED", write=True, calls=None):
    def run(cmd, **kw):
        (calls if calls is not None else []).append([str(c) for c in cmd])
        if write and "stage1" not in [str(c) for c in cmd]:          # the physical runner writes the record itself
            d = k / "stage1"
            d.mkdir(exist_ok=True)
            (d / "signoff.json").write_text(json.dumps(dict(profile="stage1", tier=tier, reasons=["short_scan: FAIL shorts 2"] if tier != "ROUTED" else [])))
        elif "stage1" in [str(c) for c in cmd]:                       # chain fallback: signoff.py stage1 --out <dir>
            d = Path(cmd[cmd.index("--out") + 1])
            d.mkdir(parents=True, exist_ok=True)
            (d / "signoff.json").write_text(json.dumps(dict(profile="stage1", tier=tier)))
        return 0
    return run


def _receipt(k):
    return json.loads(max(k.glob("autopilot_chain_*.json"), key=lambda p: p.stat().st_mtime).read_text())


def test_stage1_kit_detection(tmp_path):
    k = _kit(tmp_path)
    assert C.stage1_kit(k, {}) and not C.stage1_kit(k, {"OT_STAGE": "2"})
    (k / "stage").write_text("2\n")
    assert not C.stage1_kit(k, {}) and C.stage1_kit(k, {"OT_STAGE": "1"})
    (k / "stage").unlink()
    assert not C.stage1_kit(k, {})                 # a kit from before the profile keeps the full chain


def test_chain_ends_routed_without_signoff_or_lec(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    k = _kit(tmp_path)
    calls = []
    rc = C.continue_kit(k, k / "run_kit.sh", "route", 8, 2, run=_runner(k, calls=calls), late=False, refresh=None, so_tool=None,
                        toolcheck=None, reuse_check=None)
    r = _receipt(k)
    assert rc == 0 and r["verdict"] == "ROUTED" and r["stage"] == 1 and r["tier"] == "ROUTED" and r["signoff"].endswith("stage1/signoff.json")
    assert not any("lec.py" in " ".join(c) for c in calls) and not any(c[2:3] == ["run"] for c in calls)


@pytest.mark.parametrize(("override", "expected"), [(None, "docker"), ("podman", "podman")])
def test_chain_makes_the_record_when_the_runner_did_not(tmp_path, monkeypatch, override, expected):
    monkeypatch.delenv("OT_STAGE", raising=False)
    if override is None:
        monkeypatch.delenv("SIGNOFF_DOCKER", raising=False)
    else:
        monkeypatch.setenv("SIGNOFF_DOCKER", override)
    k = _kit(tmp_path)
    calls = []
    runner = _runner(k, write=False, calls=calls)

    def run(cmd, **kw):
        if cmd[2:3] == ["stage1"]:
            assert kw["env"]["SIGNOFF_DOCKER"] == expected
        return runner(cmd, **kw)

    rc = C.continue_kit(k, k / "run_kit.sh", "route", 8, 2, run=run, late=False, refresh=None, so_tool=None,
                        toolcheck=None, reuse_check=None)
    assert rc == 0 and _receipt(k)["verdict"] == "ROUTED"
    assert any(c[2:3] == ["stage1"] and "--base" in c for c in calls)


def test_chain_not_routed_is_a_failure_with_reasons(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    k = _kit(tmp_path)
    rc = C.continue_kit(k, k / "run_kit.sh", "route", 8, 2, run=_runner(k, tier="NOT-ROUTED"), late=False, refresh=None, so_tool=None,
                        toolcheck=None, reuse_check=None)
    r = _receipt(k)
    assert rc == 1 and r["verdict"] == "NOT_ROUTED" and "short_scan" in r["reason"]


def test_autopilot_classifies_stage1_as_routed_never_infra():
    cls, kind, why = AP.classify({"stage1": {"tier": "ROUTED", "drc": 3, "path": "/k/stage1/signoff.json"}, "goal": "route"}, {})
    assert (cls, kind) == ("ROUTED", "stage1") and why.startswith("STAGE1 ROUTED (router DRC 3")
    cls, kind, why = AP.classify({"stage1": {"tier": "NOT-ROUTED", "reasons": ["short_scan: FAIL shorts 2"]}, "goal": "route"}, {})
    assert (cls, kind) == ("STRUCTURAL", "routed-not-signed") and "short_scan" in why
    assert "s1_records" in AP.PROBE_CLASSIFY if hasattr(AP, "PROBE_CLASSIFY") else True

def test_restores_live_stage1_adapter_for_frozen_runner(tmp_path, monkeypatch):
    import signoff_chain as chain

    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "stage").write_text("1\n")
    runner = tmp_path / "run_kit.sh"
    frozen = r'if [ -n "\$OT_S1" ]; then \$M grt SKIP_INCREMENTAL_REPAIR=1; fi' + "\n"
    runner.write_text(frozen)
    monkeypatch.delenv("OT_STAGE", raising=False)

    with chain.stage1_admission_runner(kit, runner, "route") as active:
        adapter = Path(active)
        assert adapter != runner
        assert adapter.parent == runner.parent
        assert "grt SKIP_INCREMENTAL_REPAIR=1 OT_GRT_NONPORT_HOLD=0;" in adapter.read_text()
        assert runner.read_text() == frozen
    assert not adapter.exists()

    monkeypatch.setenv("OT_STAGE", "2")
    with chain.stage1_admission_runner(kit, runner, "route") as active:
        assert active == runner


def test_kit_signoff_bind_is_advisory_in_stage1_only(tmp_path, monkeypatch):
    import signoff_chain as SC
    monkeypatch.delenv("OT_STAGE", raising=False)
    monkeypatch.delenv("OT_STAGE1_STRICT", raising=False)
    assert SC.kit_signoff_bind_advisory(tmp_path)
    (tmp_path / "stage").write_text("2\n")
    assert not SC.kit_signoff_bind_advisory(tmp_path)
