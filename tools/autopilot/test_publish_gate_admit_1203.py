"""FLEET-R3 12-03: publish-chain jobs declare their measured disk and the dry gen admits past the load caps"""
import os
import subprocess

import publish_gate as PG


def test_static_pre_declares_measured_disk(tmp_path, monkeypatch):
    seen = {}
    monkeypatch.delenv("OT_HEAVY_UNIT", raising=False)
    monkeypatch.delenv("OT_HEAVY_DISK_GB", raising=False)
    monkeypatch.setattr(PG.subprocess, "run", lambda c, env=None, **k: (seen.update(env=env), subprocess.CompletedProcess(c, 0))[1])
    assert PG._admit_static_host("", str(tmp_path / "w"), "16", "60") == 0
    assert seen["env"]["OT_HEAVY_DISK_GB"] == "8"


def test_dry_gen_runs_crit():
    src = open(PG.__file__).read()
    body = src[src.index("def dry_gen("):src.index("PGO.seal(jd, p.returncode)")]
    assert 'env={"OT_RUN_CRIT": "1", **os.environ}' in body
