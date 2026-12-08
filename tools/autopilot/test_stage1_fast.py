import shutil
import subprocess
from pathlib import Path

import pytest

import kit_resume as KR
import stage1_fast as F


def _kit(tmp_path, name="ot_x__t1"):
    k = tmp_path / name
    (k / "run/results/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = %s\n" % name)
    for h in F.HOOKS:
        (k / h).write_text('puts FULL_%s\n' % h.split(".")[0])
    (k / "pg_macro_reach.tcl").write_text('proc ot_pg_macro_reach {stage {dir /work} {failed_odb ""}} {\n  puts FULL_$stage\n}\n')
    (k / "abstract_exact.py").write_text("x\n")
    return k


def test_apply_skips_only_what_is_not_done(tmp_path):
    k = _kit(tmp_path)
    (k / "run/results/asap7/dp_x/base/3_place.odb").write_text("")
    m = (k / "tap_balance.tcl").stat().st_mtime_ns
    r = F.apply(k)
    assert "tap_balance.tcl" in r["applied"] and "pg_macro_reach.tcl:place" not in r["applied"]
    assert (k / "tap_balance.tcl").stat().st_mtime_ns == m and (k / F.FLAG).is_file()
    assert not (k / "abstract_exact.py").exists()
    assert F.apply(k)["applied"] == []
    F.off(k)
    assert (k / "abstract_exact.py").is_file() and not (k / F.FLAG).exists()


def test_columns_keep_balance_and_stage2_is_untouched(tmp_path):
    r = F.apply(_kit(tmp_path, "col_h9_r2__t1"))
    assert "tap_balance.tcl" not in r["applied"] and "rst_tree.tcl" in r["applied"]
    k = _kit(tmp_path, "ot_y__t1")
    (k / "stage").write_text("2\n")
    assert F.apply(k)["applied"] == []


def test_a_column_never_loses_the_tap_pass(tmp_path):
    r = F.apply(_kit(tmp_path, "col_h9_r1__t1"), balance="skip")
    assert "tap_balance.tcl" in r["applied"] and "tapbal_grt.tcl" not in r["applied"]


def test_resume_hash_ignores_the_guard(tmp_path):
    k = _kit(tmp_path)
    before = KR.norm_text((k / "tap_balance.tcl").read_text())
    F.apply(k)
    assert KR.norm_text((k / "tap_balance.tcl").read_text()) == before


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_guard_runs_in_tcl(tmp_path):
    k = _kit(tmp_path)
    F.apply(k)
    run = lambda env, tcl: subprocess.run(["tclsh"], input=env + tcl, capture_output=True, text=True, check=True).stdout
    on = "set ::env(OT_S1) 1\n"
    src = "source %s\n" % (k / "tap_balance.tcl")
    assert "STAGE1-FAST skip" in run(on, src) and "FULL_" not in run(on, src)
    for env in ("", 'set ::env(OT_S1) ""\n'):          # stage 2 / any other tool: full code
        assert "FULL_tap_balance" in run(env, src)
    tb = "source %s\nputs AFTER\n" % (k / "tapbal_grt.tcl")
    assert "AFTER" not in run(on, tb) and "FULL_" not in run(on, tb)
    assert "exit 0\n}" in (k / "tapbal_grt.tcl").read_text()
    pg = "source %s\not_pg_macro_reach %%s %s\n" % (k / "pg_macro_reach.tcl", k)
    assert "FULL_floorplan" in run(on, pg % "floorplan") and "FULL_" not in run(on, pg % "place")
