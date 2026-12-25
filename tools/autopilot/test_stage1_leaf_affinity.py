"""LEAF-AFF-DEFER / LEAF-AFF-LIMIT 12-08: leaf_affinity is not run in stage 1, is time-limited when it runs, and is settable on resume."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import stage1_fast as F
import stage1_resume as R

TCL = Path(__file__).resolve().parents[1] / "die_plan" / "leaf_affinity.tcl"


def _kit(tmp_path, name="ot_x__t1", extra=""):
    k = tmp_path / name
    (k / "run/results/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = %s\n%s" % (name, extra))
    (k / "leaf_affinity.tcl").write_text("puts FULL_AFFINITY\n")
    return k


def test_stage1_defers_affinity_on_columns_too(tmp_path):
    for name in ("ot_x__t1", "col_h9_r1__t1"):
        k = _kit(tmp_path, name)
        assert "leaf_affinity.tcl" in F.apply(k)["applied"]
        assert "STAGE1-FAST skip leaf_affinity.tcl" in (k / "leaf_affinity.tcl").read_text()


def test_affinity_kept_when_asked_or_needed_or_done_or_stage2(tmp_path):
    for i, extra in enumerate(("export OT_LEAF_AFFINITY = 1\n", "export OT_S81_RCK_AM_COHORT = 1\n")):
        assert "leaf_affinity.tcl" not in F.apply(_kit(tmp_path, "ot_k%d" % i, extra))["applied"]
    k = _kit(tmp_path, "ot_done")
    (k / "run/results/asap7/dp_x/base/4_cts.odb").write_text("")
    assert "leaf_affinity.tcl" not in F.apply(k)["applied"]
    k = _kit(tmp_path, "ot_s2")
    (k / "stage").write_text("2\n")
    assert F.apply(k)["applied"] == []


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_guard_only_inside_stage1(tmp_path):
    k = _kit(tmp_path)
    F.apply(k)
    run = lambda env: subprocess.run(["tclsh"], input=env + "source %s\nputs AFTER\n" % (k / "leaf_affinity.tcl"), capture_output=True, text=True, check=True).stdout
    on = run("set ::env(OT_S1) 1\n")
    assert "FULL_AFFINITY" not in on and "AFTER" in on
    assert "FULL_AFFINITY" in run("")


def _limit_block():
    s = TCL.read_text()
    a = s.index("proc la_env")
    b = s.index("set la_um [la_env")
    return s[a:b]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_time_limit_proc(tmp_path):
    def run(env, body):
        return subprocess.run(["tclsh"], input=env + _limit_block() + body, capture_output=True, text=True, check=True).stdout.split()
    assert run("", "puts $la_max_s\nputs [la_late x]\n") == ["3600", "0"]
    out = run("set ::env(OT_LEAF_AFF_MAX_S) 1\n", "set la_t0 [expr {[clock seconds] - 5}]\nputs [la_late groups]\nputs [la_late split]\n")
    assert out[:3] == ["OT_LEAF_AFF", "TIME_LIMIT", "1"] and out[-2:] == ["1", "1"] and out.count("TIME_LIMIT") == 1
    assert run("set ::env(OT_LEAF_AFF_MAX_S) 0\n", "set la_t0 0\nputs [la_late x]\n") == ["0"]
    assert run("set ::env(OT_S81_RCK_AM_COHORT) 1\n", "puts $la_max_s\n") == ["0"]


def test_every_work_loop_checks_the_limit():
    s = TCL.read_text()
    for where in ("registers", "data_pins", "async_pins", "pairs", "successors",
                  "leaf_fanout", "discovery", "groups", "group_commit", "split", "report_pairs"):
        assert re.search(r"^\s*la_checkpoint %s$" % where, s, re.M), where


def test_set_accepts_the_variable_at_cts_and_not_after():
    assert R.check_sets(["OT_LEAF_AFFINITY=0"], "cts") == ([("OT_LEAF_AFFINITY", "0", "cts")], [])
    assert R.check_sets(["OT_LEAF_AFF_MAX_S=600"], "place")[0]
    assert R.check_sets(["OT_LEAF_AFFINITY=0"], "grt")[1]


def test_stage2_cts_installs_the_limited_copy_once(tmp_path):
    k = tmp_path / "k"
    k.mkdir()
    f = k / "leaf_affinity.tcl"
    f.write_text("# GENERATED-COPY of tools/die_plan/leaf_affinity.tcl\nputs OLD\n")
    assert R.bound_leaf_affinity(k) and "OT_LEAF_AFF_MAX_S" in f.read_text()
    assert "puts OLD" in Path(str(f) + ".pre_limit").read_text()
    assert not R.bound_leaf_affinity(k)
    f.write_text("hand written\n")
    assert not R.bound_leaf_affinity(k) and f.read_text() == "hand written\n"
