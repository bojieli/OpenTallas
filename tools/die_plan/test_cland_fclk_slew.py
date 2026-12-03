"""TOOL-CLANDLIB/slew 12-03: forwarded clocks at hard clock-landing macro pins -- static precheck from plan lengths, fail-closed
post-CTS slew check, wiring into cts_post.tcl / gen_phys / the kit flow refresh.
    python3 -m pytest -q tools/die_plan/test_cland_fclk_slew.py"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import cland_fclk_slew as S

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "autopilot"))
needs_tclsh = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh")

LEF = """MACRO m
  SIZE 40.0 BY 200.0 ;
  PIN fclk
    DIRECTION INPUT ;
    PORT
      LAYER M4 ;
        RECT  0 99.0 0.1 101.0 ;
    END
  END fclk
END m
"""


def kit(tmp_path, x=300.0, orient="R0", config="export X = 1\n"):
    k = tmp_path / "k"
    (k / "macros").mkdir(parents=True)
    (k / "macros" / "m.lef").write_text(LEF)
    slots = {"buses": {"a": {"form": "hard_child", "port": "d", "instance": "u.u_cland_a", "master": "m", "clock_pin": "fclk",
                             "clock_port": "fclk_in_a"},
                       "a_start": {"form": "hard_child", "port": "start", "instance": "u.u_cland_a", "master": "m",
                                   "clock_port": "fclk_in_a"}}}
    (k / "land_slots.json").write_text(json.dumps(slots))
    (k / "io.tcl").write_text("place_pin -pin_name fclk_in_a -layer M7 -location {10.0 0.0} -pin_size {0.032 0.768}\n")
    (k / "macro_place.tcl").write_text(f"place_macro -macro_name {{u.u_cland_a}} -location {{{x} 100.0}} -orientation {orient} -exact\n")
    (k / "config.mk").write_text(config)
    return k, slots


def test_plan_measures_port_to_macro_pin_once_per_cland_and_flags_the_long_bare_net(tmp_path):
    k, _ = kit(tmp_path)
    (r,) = S.plan(k)
    assert r["len_um"] == pytest.approx(290.05 + 200.0, abs=0.1)
    assert S.long_rows([r]) == [r]
    assert S.placed_xy(0, 0, 40, 200, "MY", 0, 100) == (40, 100) and S.placed_xy(0, 0, 40, 200, "R90", 0, 100) == (100, 0)
    assert S.bare_slew(110) < 100 and 430 < S.bare_slew(275) < 520      # measured 82 / 476 ps


def test_emit_ships_the_check_and_refuses_a_cts_recipe_without_the_long_wire_repair(tmp_path):
    k, slots = kit(tmp_path)
    log = []
    S.emit(slots, k, log=log.append)
    assert (k / S.HOOK).is_file() and "needs CTS long-wire repair" in log[0]
    k2, slots2 = kit(tmp_path / "b", config="export CTS_ARGS = -sink_clustering_enable\n")
    with pytest.raises(ValueError, match="repair_clock_nets"):
        S.emit(slots2, k2, log=log.append)
    k3, slots3 = kit(tmp_path / "c", x=20.0, config="export CTS_ARGS = -sink_clustering_enable\n")
    (k3 / "macro_place.tcl").write_text("place_macro -macro_name {u.u_cland_a} -location {20.0 -90.0} -orientation R0 -exact\n")
    S.emit(slots3, k3, log=log.append)                                  # short net: nothing depends on the repair
    assert S.cts_repairs("export CTS_ARGS = -repair_clock_nets -x\n") and S.cts_repairs("")
    assert S.emit({"buses": {}}, tmp_path / "none") == []


def run_check(tmp_path, slew, env=""):
    f = tmp_path / "t.tcl"
    f.write_text(f"""source {HERE / S.HOOK}
namespace eval ord {{ proc get_db_block {{}} {{ return blk }} }}
proc ot_cfs_pins {{b}} {{ return {{{{u/fclk it fclk_in_a}}}} }}
proc ot_cfs_propagate {{}} {{ return {{}} }}
proc ot_cfs_restore {{c}} {{}}
proc estimate_parasitics {{args}} {{}}
proc ot_cfs_slew {{n}} {{ return {{{slew}}} }}
{env}
if {{[catch {{ot_cfs_check}} e]}} {{ puts "ERR $e" }} else {{ puts "OK $e" }}
""")
    return subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout


@needs_tclsh
def test_post_cts_check_is_fail_closed_at_the_place_limit(tmp_path):
    assert "ERR OT_CLAND_FCLK_SLEW_FAIL 1 of 1" in run_check(tmp_path, "538.4")
    assert "OK 1" in run_check(tmp_path, "132.4")
    assert "ERR OT_CLAND_FCLK_SLEW_FAIL" in run_check(tmp_path, "")                              # unread slew fails too
    assert "ERR OT_CLAND_FCLK_SLEW_FAIL" in run_check(tmp_path, "132.4", "set ::env(OT_PLACE_MAX_TRANSITION) 100")
    assert "OK 1" in run_check(tmp_path, "538.4", "set ::env(OT_CLAND_FCLK_SLEW_CHECK) 0")


@needs_tclsh
def test_parse_report_slews(tmp_path):
    f = tmp_path / "p.tcl"
    f.write_text(f"source {HERE / S.HOOK}\nputs [ot_cfs_parse_slew {{u/fclk ^ 461.59:461.59 v 12.00:470.10}}]\nputs x[ot_cfs_parse_slew {{}}]x\n")
    assert subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout.split() == ["470.10", "xx"]


def test_cts_post_checks_after_the_pg_connect_and_gen_phys_emits(tmp_path):
    post = (HERE / "cts_post.tcl").read_text()
    assert post.index("uplevel #0 [list source [file join $cp_dir pg_connect.tcl]]") < post.index("uplevel #0 ot_cfs_check")
    gen = (HERE / "gen_phys.py").read_text()
    assert 0 < gen.index("cland_fclk_slew.emit(land_slots, kd)") - gen.index("cland_fclk_target.emit(P, tn, land_slots") < 600


def test_flow_refresh_adds_the_check_to_an_older_hard_landing_kit_before_cts(tmp_path):
    import kit_flow_refresh as K
    k, _ = kit(tmp_path)
    post = (HERE / "cts_post.tcl").read_text()
    a = post.index(K.CFS_CHK[0])
    b = post.index(K.CFS_CHK[1]) + len(K.CFS_CHK[1])
    (k / "cts_post.tcl").write_text(post[:a] + post[b:] + "# kit's own line\n")
    rec = {"replaced": []}
    assert K.patch_cland_slew(str(k), str(HERE.parents[1]), rec)
    assert (k / "cts_post.tcl").read_text() == post + "# kit's own line\n" and (k / S.HOOK).is_file()
    assert not K.patch_cland_slew(str(k), str(HERE.parents[1]), rec)                              # idempotent
    (k / "cts_post.tcl").write_text(post[:a] + post[b:])
    built = k / "run/results/asap7/d/base"
    built.mkdir(parents=True)
    (built / "4_cts.odb").write_text("x")
    assert not K.patch_cland_slew(str(k), str(HERE.parents[1]), rec)                              # CTS already built
    (built / "4_cts.odb").unlink()
    (k / "land_slots.json").write_text('{"buses": {}}')
    assert not K.patch_cland_slew(str(k), str(HERE.parents[1]), rec)                              # no hard landing
