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


ARGS = "export GLOBAL_ROUTE_ARGS = -congestion_report_iter_step 5 -verbose -congestion_iterations "


@pytest.fixture
def trio(pair):
    source, low = pair
    for k, count in ((source, 10), (low, 15)):
        cfg = k / "config.mk"
        put(cfg, T0, cfg.read_text() + ARGS + str(count) + "\n")
    high = source.parent / "high"
    shutil.copytree(source, high)
    put(high / "config.mk", T0 + 900, (source / "config.mk").read_text().replace("iterations 10", "iterations 15"))
    return source, low, high


def test_pair15_cli(trio):
    source, low, high = trio
    with pytest.raises(ValueError):
        plan(source, low)
    tool = Path(__file__).with_name("m9_cts_probe.py")
    result = json.loads(subprocess.check_output([sys.executable, tool, source, low, "--pair15-m11", high]))
    assert set(result) == {"M9", "M11"}
    for layer, k in (("M9", low), ("M11", high)):
        rec = result[layer]
        assert rec["start"] == "grt" and rec["reused_steps"] == ["synth", "floorplan", "place", "cts"]
        assert rec["changed"] == (["MAX_ROUTING_LAYER"] if k == low else []) + ["GLOBAL_ROUTE_ARGS"]
        assert rec["pair15"]["iterations"] == 15
        assert rec["pair15"]["copies"] == {"M9": str(low), "M11": str(high)}
        assert rec["pair15"]["layer"] == layer
        assert ("m9_probe" in rec) == (k == low)
        assert not (k / kr.RESUME_FILE).exists()
        (k / kr.RESUME_FILE).write_text(json.dumps(rec))
        assert kr.auto_write(str(k), "grt") is None and kr.verify(str(k)) == []


@pytest.mark.parametrize("arm", [1, 2])
@pytest.mark.parametrize("change", ["iterations", "flag", "stale", "shared", "hook", "duplicate", "layer", "alias"])
def test_pair15_refuse(trio, arm, change):
    from m9_cts_probe import pair15
    source, low, high = trio
    k = trio[arm]
    cfg = k / "config.mk"
    if change == "iterations":
        cfg.write_text(cfg.read_text().replace("iterations 15", "iterations 10"))
    elif change == "flag":
        cfg.write_text(cfg.read_text().replace("step 5", "step 3"))
    elif change == "stale":
        put(k / "run_grt.log", T0)
    elif change == "shared":
        p = Path(kr.checkpoint(str(k))["base"]) / "4_cts.sdc"
        (k / p).unlink()
        (k / p).hardlink_to(source / p)
    elif change == "hook":
        put(k / "cts_post.tcl", T0, "changed")
    elif change == "duplicate":
        for folder in trio:
            f = folder / "config.mk"
            put(f, T0, f.read_text() + ARGS + "10\n")
    elif change == "layer":
        cfg.write_text(cfg.read_text().replace("M11" if arm == 2 else "M9", "M10"))
    elif change == "alias":
        high = low if arm == 1 else source
    with pytest.raises(ValueError):
        pair15(source, low, high)


@pytest.mark.parametrize("index", [0, 1, 2])
def test_pair15_no_symlink_roots(trio, index):
    from m9_cts_probe import pair15
    roots = list(trio)
    alias = roots[index].parent / "alias"
    alias.symlink_to(roots[index], target_is_directory=True)
    roots[index] = alias
    with pytest.raises(ValueError):
        pair15(*roots)


@pytest.mark.parametrize("change", ["symlink", "nested", "hardlink", "include", "eval",
                                    "continuation", "override", "source15", "extra"])
def test_pair15_private_generated_only(trio, change):
    from m9_cts_probe import pair15
    source, low, high = trio
    if change == "symlink":
        (high / "unlisted").symlink_to(source / "macro_place.tcl")
    elif change == "nested":
        high = high.rename(low / "nested")
    elif change == "hardlink":
        (high / "unlisted").hardlink_to(low / "macro_place.tcl")
    else:
        for k in trio:
            cfg = k / "config.mk"
            text = cfg.read_text()
            if change == "source15":
                text = text.replace("iterations 10", "iterations 15")
            elif change == "continuation":
                text = text.replace("= M11\n", "= M11\\\n").replace("= M9\n", "= M9\\\n")
            else:
                text += {"include": "include other.mk\n",
                         "eval": "export X = $(eval $(Y))\n",
                         "override": "override export GLOBAL_ROUTE_ARGS = -verbose\n",
                         "extra": "export OTHER = -congestion_iterations 3\n"}[change]
            put(cfg, T0, text)
    with pytest.raises(ValueError):
        pair15(source, low, high)
