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
