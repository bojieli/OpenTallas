import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from test_kit_resume_auto import kit, put, T0
import kit_resume as kr
from m9_cts_probe import plan


@pytest.fixture
def pair(tmp_path):
    source = kit(tmp_path / "source")
    cfg = source / "config.mk"
    put(cfg, T0, cfg.read_text() + "export MAX_ROUTING_LAYER = M11\n")
    put(source / "macro_place.tcl", T0)
    copy = tmp_path / "copy"
    shutil.copytree(source, copy)
    put(copy / "config.mk", T0 + 900, cfg.read_text().replace("M11", "M9"))
    return source, copy


def test_only_explicit_probe_reuses_cts(pair):
    source, copy = pair
    assert kr.auto_plan(str(copy), "grt") is None
    tool = Path(__file__).with_name("m9_cts_probe.py")
    rec = json.loads(subprocess.check_output([sys.executable, tool, source, copy]))
    assert rec["start"] == "grt"
    assert rec["reused_steps"] == ["synth", "floorplan", "place", "cts"]
    resume = copy / kr.RESUME_FILE
    resume.write_text(json.dumps(rec))
    assert kr.auto_write(str(copy), "grt") is None
    assert json.loads(resume.read_text()) == rec
    assert kr.verify(str(copy)) == []


@pytest.mark.parametrize("change", ["config", "duplicate", "macro", "hook", "odb", "sdc",
                                    "shared", "resume", "stale", "failed", "late", "cap", "leaf"])
def test_refuse(pair, change):
    source, copy = pair
    base = kr.checkpoint(str(copy))["base"]
    if change == "config":
        with (copy / "config.mk").open("a") as f:
            f.write("export PLACE_DENSITY = 0.3\n")
    elif change == "duplicate":
        for k in pair:
            with (k / "config.mk").open("a") as f:
                f.write("export MAX_ROUTING_LAYER = M8\n")
    elif change in ("macro", "hook"):
        put(copy / ("macro_place.tcl" if change == "macro" else "cts_post.tcl"), T0, "changed")
    elif change in ("odb", "sdc"):
        put(copy / base / ("4_cts." + change), T0 + 400, "y")
    elif change == "shared":
        db = copy / base / "4_cts.odb"
        db.unlink()
        db.hardlink_to(source / base / db.name)
    elif change == "resume":
        put(copy / kr.RESUME_FILE, T0)
    elif change == "stale":
        put(copy / base / "5_1_grt.odb", T0)
    elif change == "leaf":
        for k in pair:
            put(k / "private_leaf.tcl", T0)
    elif change == "late":
        put(source / "config.mk", T0 + 900, (source / "config.mk").read_text())
    elif change == "cap":
        put(copy / ".resume_from", T0, "place")
    elif change == "failed":
        put(source / base.replace("/results/", "/logs/") / "4_1_cts.log", T0 + 400, "[ERROR RSZ-0074] boom\n")
    with pytest.raises(ValueError):
        plan(source, copy)
