"""COORD 12-23 (CLOSURE-SVC-LO arm_M-W1b on intel3): private-spec --host judged ot-run --status = scratch2's 42 GB although the work dir is on /srv/opentallas-scratch3 (265 GB).
_drain_cleared_by_output_disk judges the disk of the output dir with ot-run's own dir_free (nearest existing ancestor, same function as ot-run's drain_state), against the SAME admit
cap; a full target disk still refuses, and any failure leaves the status verdict standing."""
import argparse
import importlib
import os
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
KW = importlib.import_module("kit_wave")

S3 = "/srv/opentallas-scratch3/claude/CLOSURE-SVC-LO/lane1222/arm_M-W1b"
CFG = {"dies": {"qwen_kvsys": {"gen_host_min_free_gb": {"intel3": 90}}}}


def fake_otrun(tmp_path, body):
    p = tmp_path / "ot-run"
    p.write_text(body)
    return str(p)


def args(**kw):
    return argparse.Namespace(host="intel3", die="qwen_kvsys", item="kv3_pc", work=kw.get("work", S3), lane="CLOSURE-SVC-LO")


@pytest.fixture(autouse=True)
def caps(monkeypatch):
    hd = types.SimpleNamespace(draining_from_status=lambda *a, **k: set(), load_caps=lambda: {"intel3": 90}, draining=lambda c, f: {h: (v, c[h]) for h, v in f.items() if v is not None and c.get(h) and v < c[h]})
    monkeypatch.setattr(KW, "_host_drain", lambda: hd)


def with_free(monkeypatch, tmp_path, free):
    monkeypatch.setattr(KW, "OT_RUN", fake_otrun(tmp_path, f"def dir_free(h, d):\n    assert d == {S3!r}\n    return {free!r}\n"))


def test_a_work_dir_on_a_disk_with_room_clears_the_status_verdict(monkeypatch, tmp_path):
    with_free(monkeypatch, tmp_path, 265)
    assert KW._drain_cleared_by_output_disk(args(), CFG, "hub", {"intel3"}) == {"intel3"}


def test_a_full_target_disk_still_refuses(monkeypatch, tmp_path):
    with_free(monkeypatch, tmp_path, 42)                               # scratch2's 42 GB under the 90 GB cap: the work dir's disk is full
    assert KW._drain_cleared_by_output_disk(args(), CFG, "hub", {"intel3"}) == set()


def test_the_die_cap_is_the_same_cap_as_the_status_check(monkeypatch, tmp_path):
    with_free(monkeypatch, tmp_path, 120)
    cfg = {"dies": {"qwen_kvsys": {"gen_host_min_free_gb": {"intel3": 200}}}}     # a die cap above the free space keeps the host draining
    assert KW._drain_cleared_by_output_disk(args(), cfg, "hub", {"intel3"}) == set()


def test_probe_failure_unknown_free_no_dir_or_unloadable_otrun_leave_the_status_verdict(monkeypatch, tmp_path):
    with_free(monkeypatch, tmp_path, None)
    assert KW._drain_cleared_by_output_disk(args(), CFG, "hub", {"intel3"}) == set()           # unknown free
    monkeypatch.setattr(KW, "OT_RUN", fake_otrun(tmp_path, "def dir_free(h, d):\n    raise OSError('ssh')\n"))
    assert KW._drain_cleared_by_output_disk(args(), CFG, "hub", {"intel3"}) == set()           # probe error
    monkeypatch.setattr(KW, "OT_RUN", str(tmp_path / "missing"))
    assert KW._drain_cleared_by_output_disk(args(), CFG, "hub", {"intel3"}) == set()           # ot-run not loadable
    with_free(monkeypatch, tmp_path, 265)
    monkeypatch.delenv("OT_RUN_SCRATCH_ROOT", raising=False)
    assert KW._drain_cleared_by_output_disk(args(work=None), CFG, "hub", {"intel3"}) == set()  # no output dir known


def test_the_judged_dir_is_the_dir_the_job_is_created_in_with_and_without_work(monkeypatch):
    from test_kit_wave import cfg as kcfg
    c = kcfg()
    sp = KW.spec_for(c, "qwen_kvsys", "kv3_pc", "intel3")
    monkeypatch.setenv("OT_RUN_SCRATCH_ROOT", "/srv/opentallas-scratch3")            # must NOT move the judged path
    judged = KW._output_dir_for_drain(args(work=None), c, "L1")
    assert judged == f"{sp['root']}/private/L1"
    created = f"{KW.private_work_dir(sp['root'], 'L1')}/kv3_pc_0101000000"           # what private_spec builds for sp['work'] (same function)
    assert os.path.dirname(created) == judged and not judged.startswith("/srv/opentallas-scratch3")
    assert KW._output_dir_for_drain(args(work="/srv/opentallas-scratch3/claude/L1/w"), c, "L1") == "/srv/opentallas-scratch3/claude/L1/w"     # --work as given


def test_private_spec_builds_its_work_with_the_same_function():
    src = (HERE / "kit_wave.py").read_text()
    assert '''sp["work"] = work or f"{private_work_dir(sp['root'], lane)}/{item}_{stamp}"''' in src
    assert "OT_RUN_SCRATCH_ROOT" not in src[src.index("def _output_dir_for_drain"):src.index("def _drain_cleared_by_output_disk")]


def test_private_spec_cmd_uses_the_override():
    src = (HERE / "kit_wave.py").read_text()
    assert "_dr = _dr - _drain_cleared_by_output_disk(a, cfg, hub, _dr)" in src
