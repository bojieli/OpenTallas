"""FLEET-R3 12-03: the die-class static PRE sizes its worker pools to the idle cores of the host it is admitted on"""
import os
import subprocess

import pytest

import publish_gate as PG


@pytest.mark.parametrize("load,want", [(0.0, 48), (60.0, 36), (95.0, 16), (400.0, 16)])
def test_threads_follow_idle_cores(tmp_path, monkeypatch, load, want):
    seen = {}
    monkeypatch.setattr(os, "sched_getaffinity", lambda pid: set(range(96)))
    monkeypatch.setattr(os, "getloadavg", lambda: (load, load, load))
    monkeypatch.delenv("OT_HEAVY_UNIT", raising=False)

    def run(command, env=None, **kw):
        seen.update(command=command, env=env)
        return subprocess.CompletedProcess(command, 0)
    monkeypatch.setattr(PG.subprocess, "run", run)
    assert PG._admit_static_host("", str(tmp_path / "w"), "48", "60") == 0
    assert seen["env"]["OT_HEAVY_THREADS"] == str(want)
    assert seen["env"]["OT_HEAVY_PRIO"] == "die"
    assert seen["command"][seen["command"].index("--mem") + 1] == str(72 + 4 * want)
