"""FLOW-RESUME 12-06: noprog's dead-kit pass plans (and, opted in, launches) the resume of kits that died on a tool / infra cause"""
import json
import os
import shlex
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
import noprog_watchdog as NW  # noqa: E402
import ot_kill_ledger as KL  # noqa: E402
from test_kit_resume import make_kit  # noqa: E402


def setup(monkeypatch, d, mode):
    sd = Path(d) / "state"
    (sd / "policy").mkdir(parents=True)
    monkeypatch.setattr(NW, "STATE_DIR", str(sd))
    monkeypatch.setenv("HOME", str(sd))
    monkeypatch.setenv("OT_HOST_ALIAS", NW.HUB)
    (sd / ".config/ot-run").mkdir(parents=True)
    (sd / ".config/ot-run/held_hosts").write_text("")
    monkeypatch.setenv("NOPROG_FLOW_RESUME", mode)
    monkeypatch.setenv("OT_RT_ROOT", str(Path(d) / "nort"))
    monkeypatch.setattr(KL, "LEDGER", str(Path(d) / "kill.jsonl"))
    return str(sd)


def row(K, unit="oth-ubuntu-1-2"):
    return {"kit": str(K), "gb": 3.5, "limit_gb": 40, "threads": 8, "unit": unit, "stage": "route"}


def test_dead_kit_with_a_kill_is_planned_then_launched_once_when_opted_in(monkeypatch):
    d = tempfile.mkdtemp()
    try:
        sd = setup(monkeypatch, d, "report")
        _, K = make_kit(d, "a")                                              # complete through grt
        assert NW.flow_resume_pass([row(K)], now=1000.0, state_dir=sd) == []    # running: only remembered
        (K / "FAIL_route").write_text("FAIL_route make exit 137 (see run_route.log)\n")
        (K / "run_route.log").write_text("[INFO DRT-0195] Start 2nd optimization iteration.\n    Completing 30% with 900 violations.\nKilled\n")
        out = NW.flow_resume_pass([], now=1900.0, state_dir=sd)             # gone from the live set: looked at once
        assert len(out) == 1 and out[0]["action"] == "resume" and out[0]["start"] == "route" and out[0]["cls"] == "mem-kill" and "launched" not in out[0]
        assert out[0]["cmd"][:2] == ["bash", str(K.parent / "run_kit.sh")] and out[0]["cmd"][-2] == "60"       # 40 GB x 1.5 after a kill
        assert (K / "FAIL_route").exists()                                   # report mode touches nothing
        assert NW.flow_resume_pass([], now=2800.0, state_dir=sd) == []       # not looked at twice
        # opted in: prepared and launched through the host admission
        monkeypatch.setenv("NOPROG_FLOW_RESUME", "act")
        NW.flow_resume_pass([row(K)], now=3000.0, state_dir=sd)
        launched = []
        out = NW.flow_resume_pass([], now=3900.0, state_dir=sd, act=True, launch=lambda k, cmd, mem: launched.append((k, cmd, mem)) or {"pid": 1})
        assert out[0]["launched"] == {"pid": 1} and launched[0][2] == 60 and not (K / "FAIL_route").exists()
        assert json.loads((K / "flow_resume.jsonl").read_text().splitlines()[-1])["why"].startswith("noprog_watchdog dead-kit pass")
        assert len(Path(sd, NW.FLOW_RESUME_ACTIONS).read_text().splitlines()) == 2
    finally:
        shutil.rmtree(d)


def test_deliberate_stop_design_verdict_and_wave_kits_are_left_alone(monkeypatch):
    d = tempfile.mkdtemp()
    try:
        sd = setup(monkeypatch, d, "act")
        launched = []
        go = lambda rows, now: NW.flow_resume_pass(rows, now=now, state_dir=sd, act=True, launch=lambda *a: launched.append(a) or {"pid": 1})
        # stopped by noprog itself (kill ledger says design): no resume
        _, K1 = make_kit(d, "noprog")
        (K1 / "FAIL_route").write_text("FAIL_route make exit 143 (see run_route.log)\n")
        go([row(K1, "oth-ubuntu-5-6")], 1000.0)
        KL.record(who="noprog_watchdog", why="design: no-progress DRT", unit="oth-ubuntu-5-6", target=str(K1), tool="ot-heavy-stop", echo=False, now=1500.0)
        out = go([], 1900.0)
        assert out[0]["action"] == "none" and out[0]["cls"] == "killed-design" and "noprog_watchdog" in out[0]["killed_by"]
        # an unnamed SIGTERM: not automatic
        _, K2 = make_kit(d, "unnamed")
        (K2 / "FAIL_route").write_text("FAIL_route make exit 143 (see run_route.log)\n")
        go([row(K2, "oth-ubuntu-7-8")], 3000.0)
        assert go([], 3900.0)[0]["action"] == "none"
        # a design verdict
        _, K3 = make_kit(d, "design", upto="cts")
        (K3 / "FAIL_POSTCTS").write_text("FAIL_POSTCTS FF structural hold gate: OT_HOLD_GATE FAIL worst -231\n")
        go([row(K3, "oth-ubuntu-9-9")], 5000.0)
        assert go([], 5900.0)[0]["origin"] == "design"
        # a wave item is the wave's
        W = Path(d) / "kit-wave" / "s81" / "x" / "items"
        W.mkdir(parents=True)
        _, K4 = make_kit(str(W), "t1")
        (K4 / "FAIL_route").write_text("FAIL_route make exit 137\n")
        go([row(K4, "oth-ubuntu-3-3")], 7000.0)
        assert go([], 7900.0) == []
        assert not launched
        monkeypatch.setenv("NOPROG_FLOW_RESUME", "off")
        assert go([row(K1)], 9000.0) == []
    finally:
        shutil.rmtree(d)


def _dead(tmp_path, monkeypatch, goal="route", stage="5_2_route", upto="grt", limit=48):
    sd = setup(monkeypatch, tmp_path, "act")
    _, K = make_kit(str(tmp_path), "dead", upto=upto)
    r = dict(row(K), stage=stage, limit_gb=limit)
    NW.flow_resume_pass([r], now=1000, state_dir=sd)
    (K / "FAIL_route").write_text("FAIL_route make exit 137")
    if goal:
        (K / f"run_{goal}.log").write_text("make[1]: *** [Makefile:499: do-3_3_place_gp] Error 247")
    return K


def _refusal(K):
    out = NW.flow_resume_pass([], now=1900, act=True, launch=lambda *a: pytest.fail("unapproved resume"))
    assert out[0]["action"] == "none"
    assert (K / "FAIL_route").exists() and not (K / "flow_resume.jsonl").exists()
    return out[0]["why"]


@pytest.mark.parametrize("goal,stage,upto", [
    ("place", "3_3_place_gp", "floorplan"),   # E7 S81 pv3d0d4d97
    ("route", "3_1_place_gp_skip_io", "floorplan"),  # route runner interrupted in placement
    ("route", "5_2_route", "floorplan"),     # placement checkpoint no longer reusable
    ("unknown", "5_2_route", "grt"),
    ("route", "unknown", "grt"),
    ("route", "5_unrecognized", "grt"),
    ("", "5_2_route", "grt"),
])
def test_never_promote_bad_goal_or_resume_across_placement(tmp_path, monkeypatch, goal, stage, upto):
    assert _refusal(_dead(tmp_path, monkeypatch, goal, stage, upto))


def test_legacy_usage_sample_is_not_a_memory_request(tmp_path, monkeypatch):
    K = _dead(tmp_path, monkeypatch, limit=0)
    assert "memory" in _refusal(K)


@pytest.mark.parametrize("source", ["local", "hub", "unreachable", "localhost"])
def test_hold_refuses_before_preparing(tmp_path, monkeypatch, source):
    K = _dead(tmp_path, monkeypatch)
    if source != "localhost":
        monkeypatch.setenv("OT_HOST_ALIAS", "epyc7")
    if source in ("local", "localhost"):
        Path(NW.STATE_DIR, ".config/ot-run/held_hosts").write_text(("epyc7" if source == "local" else "localhost") + " MEM-GUARD\n")

    def policy(*a, **kw):
        if source == "unreachable":
            raise OSError("hub offline")
        return "epyc7 DISK-LATENCY\n" if source == "hub" else ""
    monkeypatch.setattr(NW.subprocess, "check_output", policy)
    assert "held" in _refusal(K)


def test_scan_does_not_launch_even_with_opt_in(tmp_path, monkeypatch):
    K = _dead(tmp_path, monkeypatch)
    monkeypatch.setattr(NW, "scan", lambda **kw: ([], []))
    monkeypatch.setattr(NW, "flow_resume_launch", lambda *a: pytest.fail("report scan launched"))
    monkeypatch.setattr(NW.time, "time", lambda: 1900)
    NW.main(["scan"])
    rec = json.loads(Path(NW.STATE_DIR, NW.FLOW_RESUME_ACTIONS).read_text())
    assert rec["mode"] == "report" and "launched" not in rec
    assert (K / "FAIL_route").exists() and not (K / "flow_resume.jsonl").exists()


@pytest.mark.parametrize("host", ["epyc7", "intel2"])
def test_resume_uses_pinned_hub_scheduler_and_declared_memory(tmp_path, monkeypatch, host):
    K = _dead(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_HOST_ALIAS", host)
    monkeypatch.setenv("OT_RUN_INCLUDE_HELD", "1")
    monkeypatch.setattr(NW.subprocess, "check_output", lambda *a, **kw: "epyc4 DRAIN")
    calls = []
    monkeypatch.setattr(NW.subprocess, "Popen", lambda argv, **kw: calls.append((argv, kw)) or type("P", (), {"pid": 1}))
    out = NW.flow_resume_pass([], now=1900, act=True)
    assert out[0]["launched"]["pid"] == 1
    (argv, kw), = calls
    assert "OT_RUN_INCLUDE_HELD" not in kw["env"]
    if host == "epyc7":
        assert argv[0] == "ssh" and argv[-2] == NW.HUB
        argv = shlex.split(argv[-1])
    assert any(x.endswith("/ot-run") for x in argv)
    assert argv[argv.index("--hosts")+1] == ("localhost" if host == NW.HUB else host)
    assert "--strict-host" in argv and "--no-spill" in argv
    assert argv[argv.index("--mem")+1] == argv[-2] == "72"
    assert argv[argv.index("--dir")+1] == str(K)
    assert argv[argv.index("--")+1:] == out[0]["cmd"]


def test_checkpoint_removed_during_hold_lookup_refuses_before_any_write(tmp_path, monkeypatch):
    K = _dead(tmp_path, monkeypatch)

    def prune_checkpoint(host):
        next(K.rglob("3_place.odb")).unlink()
        return ""
    monkeypatch.setattr(NW, "_resume_hold", prune_checkpoint)
    assert "resume stage changed from route to place" in _refusal(K)
