"""Codex R17 12-07: a kit stays held from generation through route, stage-1 record and export."""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_input_holder as H


def kit(tmp_path, odb_age=None, record_age=None, cfg_age=100):
    k = tmp_path / "claude" / "L" / "gen" / "u"
    base = k / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    now = time.time()
    (k / "config.mk").write_text("x")
    os.utime(k / "config.mk", (now - cfg_age * 3600,) * 2)
    if odb_age is not None:
        (base / "6_final.odb").write_text("x")
        os.utime(base / "6_final.odb", (now - odb_age * 3600,) * 2)
    if record_age is not None:
        (k / "stage1").mkdir()
        (k / "stage1" / "signoff.json").write_text(json.dumps(dict(tier="ROUTED")))
        os.utime(k / "stage1" / "signoff.json", (now - record_age * 3600,) * 2)
    return k


def test_held_until_record_and_export(tmp_path):
    k = kit(tmp_path, odb_age=1)
    assert list(H.route_kits(roots=[str(tmp_path)])) == [str(k)]


def test_record_then_release_after_the_export_window(tmp_path):
    assert H.keep_kit(str(kit(tmp_path / "a", odb_age=8, record_age=1)), time.time())
    assert not H.keep_kit(str(kit(tmp_path / "b", odb_age=8, record_age=7)), time.time())


def test_new_kit_held_old_idle_kit_not(tmp_path):
    assert H.keep_kit(str(kit(tmp_path / "a", cfg_age=1)), time.time()) == "new kit"
    assert not H.keep_kit(str(kit(tmp_path / "b", odb_age=60)), time.time())
