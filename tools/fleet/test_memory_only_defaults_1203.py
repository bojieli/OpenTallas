"""OWNER 12-03: free memory is the only admission criterion: a new host and ot-run's placement apply no load / thread cap"""
import importlib.machinery
import importlib.util
from pathlib import Path

import host_caps

HERE = Path(__file__).resolve().parent


def test_new_host_conf_has_every_non_memory_gate_off():
    s = (HERE / "install_fleet_host.sh").read_text()
    for key in ("LOAD_GATE_FACTOR=0", "LOAD_CAP_FACTOR=0", "THREAD_CAP_FACTOR=0", "CPU_CHARGE=0", "IO_GATE_SOME=0",
                "OT_HEAVY_SHORT_POOL=0", "SMALL_JOB_MAX=1000"):
        assert f'echo "{key}"' in s, key


def test_a_reapplied_cpu_gate_is_reported():
    assert host_caps.CAP_KEYS["CPU_CHARGE"] == "0" and host_caps.CAP_KEYS["IO_GATE_SOME"] == "0"


def test_ot_run_places_without_load_or_thread_caps(monkeypatch):
    for k in ("OT_RUN_THREAD_CAP", "OT_RUN_LOAD_CAP_FACTOR"):
        monkeypatch.delenv(k, raising=False)
    loader = importlib.machinery.SourceFileLoader("otrun_memonly", str(HERE / "ot-run"))
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(mod)
    assert mod.THREAD_CAP == 0 and mod.LOAD_CAP_FACTOR == 0
