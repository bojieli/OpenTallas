"""rows_qc_seams: idempotent, binds the demand file by sha, upgrades the superseded ideal-clock file, refuses a foreign one."""
import json
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_qc_seams as R  # noqa: E402


def tree(tmp_path):
    (tmp_path / "physical/die_plan/qwen_compute/plan_of_record").mkdir(parents=True)
    return tmp_path


def plan(hd=None):
    c = {"ring_hold": {"sender_ps": -85}}
    if hd:
        c["hold_demand"] = hd
    return {"clock": c}


def run(tmp_path, p):
    t = tree(tmp_path)
    pin, pout = t / "physical/die_plan/qwen_compute/plan_of_record/in.json", t / "out.json"
    pin.write_text(json.dumps(p))
    rc = R.main([str(pin), str(pout), str(t / "rep.json"), "--tree", str(t), "--no-tools"])
    return rc, (json.loads(pout.read_text()) if pout.exists() else None)


def test_bind_idempotent_and_installed(tmp_path):
    rc, out = run(tmp_path, plan())
    assert rc == 0
    rh, hd = out["clock"]["ring_hold"], out["clock"]["hold_demand"]
    assert rh["monitor_write_edge"] == "fall" and rh["monitor_edge_types"] == sorted(R.MON_TYPES)
    f = tmp_path / "physical/die_plan/qwen_compute/plan_of_record" / hd["file"]
    assert R.sha256(f) == hd["sha256"] and hd["sha256"] not in R.SUPERSEDED
    rc2, out2 = run(tmp_path / "again", out)
    assert rc2 == 0 and out2 == out


def test_superseded_file_is_upgraded_foreign_refused(tmp_path):
    old = dict(source="die_sta", file="qc_seams_1205/hold_demand_die_sta.json", sha256=next(iter(R.SUPERSEDED)),
               gate_json_sha256="a" * 64, tool_sha256="b" * 64)
    rc, out = run(tmp_path / "a", plan(old))
    assert rc == 0 and out["clock"]["hold_demand"]["sha256"] != old["sha256"]
    rc, _ = run(tmp_path / "b", plan(dict(old, sha256="c" * 64)))
    assert rc == 1


def test_no_ring_hold_refused(tmp_path):
    rc, _ = run(tmp_path, {"clock": {}})
    assert rc == 1
