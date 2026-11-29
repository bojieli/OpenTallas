"""PRIVATE-PRIORITY-1129: private-spec --priority die|plan reaches ot-run on every heavy stage and the chain; wave specs are unchanged"""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

PRIV = {"private": {"lane": "TOOL-X"}}


def test_priority_args():
    assert KW.priority_args(dict(PRIV, priority="plan")) == ["--priority", "plan"]
    assert KW.priority_args(dict(PRIV, priority="die")) == ["--priority", "die"]
    assert KW.priority_args(dict(PRIV, priority="urgent")) == []
    assert KW.priority_args({"priority": "plan"}) == []                  # a wave spec never carries it


def test_crit_args_keeps_crit_and_adds_priority():
    assert KW.crit_args(dict(PRIV, priority="plan")) == ["--priority", "plan"]
    assert KW.crit_args(dict(PRIV, priority="plan", crit=True)) == ["--priority", "die", "--crit"]
    assert KW.crit_args({}) == []


def test_chain_argv_carries_priority(monkeypatch):
    AP = SimpleNamespace(stage_disk_args=lambda: [], stage_admission_tools=lambda: {}, ADMISSION_BOOTSTRAP="", late_eco_on=lambda: True)
    monkeypatch.setattr(KW, "chain_hosts", lambda sp, host, hub, avoid=(): [host])
    argv = KW.chain_argv(dict(PRIV, priority="plan", ot_run="ot-run"), AP, "/k", "/k/run_kit.sh", "grt", 8, 4, "epyc8", "intel2")
    i = argv.index("--priority")
    assert argv[i + 1] == "plan" and argv.index("--") > i


def test_plan_ok_kept_for_the_chain(monkeypatch):
    monkeypatch.setenv("OT_RUN_PLAN_OK", "1")
    assert KW.chain_env().get("OT_RUN_PLAN_OK") == "1"


def test_place_service_unit_gets_the_plan_marker(monkeypatch):
    """P-PLAN-PRIORITY-PLACE-RC1 (COORD 11-29 urgent): the detached PLACE unit of a --priority plan private kit carries ot-run's plan marker, else ot-run refuses
    `--priority plan` for the type build and the place dies KW_PLACE_RC=1 (TOOL-TAPASSIGN B2_t27, B2_kvt3)"""
    assert KW.plan_priority_env(dict(PRIV, priority="plan")) == ["--setenv=OT_RUN_PLAN_OK=1"]
    assert KW.plan_priority_env(dict(PRIV, priority="die")) == []
    assert KW.plan_priority_env(dict(PRIV)) == [] and KW.plan_priority_env({"priority": "plan"}) == []
    import inspect
    src = inspect.getsource(KW)
    unit = src[src.index('cmd = ["systemd-run", "--user", "--quiet", "--collect", f"--unit={unit}"'):]
    assert "*plan_priority_env(sp)" in unit[:900]                         # the place service command carries it
    # ot-run side: the marker makes the plan priority legal for a non-plan command, and without it the type build is refused
    import subprocess, sys, os
    otrun = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet", "ot-run")
    if os.path.isfile(otrun):
        env = {k: v for k, v in os.environ.items() if not k.startswith("OT_RUN_PLAN")}
        r = subprocess.run([sys.executable, "-I", otrun, "--priority", "plan", "--mem", "1", "--threads", "1", "--dir", "/nonexistent-kw-test", "--", "bash", "-c", "true"],
                           capture_output=True, text=True, env=env, timeout=60)
        assert "--priority plan is for die-plan" in (r.stdout + r.stderr)
