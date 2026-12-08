"""FLOW-RESUME 12-06: noprog's dead-kit pass plans (and, opted in, launches) the resume of kits that died on a tool / infra cause"""
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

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
    monkeypatch.setenv("NOPROG_FLOW_RESUME", mode)
    monkeypatch.setenv("OT_RT_ROOT", str(Path(d) / "nort"))
    monkeypatch.setattr(KL, "LEDGER", str(Path(d) / "kill.jsonl"))
    return str(sd)


def row(K, unit="oth-ubuntu-1-2"):
    return {"kit": str(K), "gb": 40.0, "threads": 8, "unit": unit, "stage": "route"}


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
        out = NW.flow_resume_pass([], now=3900.0, state_dir=sd, launch=lambda k, cmd, mem: launched.append((k, cmd, mem)) or {"pid": 1})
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
        go = lambda rows, now: NW.flow_resume_pass(rows, now=now, state_dir=sd, launch=lambda *a: launched.append(a) or {"pid": 1})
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
