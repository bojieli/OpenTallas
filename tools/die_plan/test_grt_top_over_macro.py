"""M5 over macros in the global route (S81-CAPC5R 12-25): OpenROAD closes the highest routing layer over a macro that is blocked on
the layer below (GlobalRouter.cpp layerIsBlocked), so a kit with top layer M5 had no M5 over an SRAM blocked on M1..M4.
grt_top_over_macro.tcl (opt-in per kit) keeps it open.  The cases with the real router are opt-in, like the PG flow test:
    OT_DPG_REAL=1 python3 -m pytest -q tools/die_plan/test_grt_top_over_macro.py      (on a build host)"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
HOOK = Path(os.environ.get("OT_TOPOPEN_HOOK", HERE / "grt_top_over_macro.tcl"))     # a mutated copy for the control runs
IMAGE = os.environ.get("OT_DPG_IMAGE", "openroad/orfs:asap7lock")


SIX = ("ot_s81sl_cap_ed", "ot_s81sl_cap_ld", "ot_s81sl_cap_tr", "ot_s81sl_cap_rt", "ot_s81ph_hq_pk2", "ot_s81ph_native_sel_hist_bank")
OTHERS = ("dsdv_eng_rr_e_hw16", "ot_s81sl_capc5r", "ot_s81sl_cap_rt2", "ot_s81sl_cap", "s81sl_cap_rt", "OT_S81SL_CAP_RT", "ot_s81sl_cap_*", "")


def _hooks(d, design="ot_s81sl_cap_rt", **kw):
    import core_flow
    d.mkdir()
    cfg = core_flow.apply(d, core_flow.binding(250.0, 202.5), design, rc_cal=False, grt_pre_extra=("/work/drv.tcl",), **kw)
    return cfg, (d / "grt_pre_core.tcl").read_text().splitlines(), (d / "grt_post_core.tcl").read_text().splitlines()


def test_off_by_default_and_outermost_when_named(tmp_path):
    cfg0, pre0, post0 = _hooks(tmp_path / "a")
    assert not (tmp_path / "a" / "grt_top_over_macro.tcl").exists()
    assert not [x for x in pre0 + post0 if "topopen" in x or "top_over_macro" in x]
    cfg1, pre1, post1 = _hooks(tmp_path / "b", grt_top_over_macro=True)
    assert (tmp_path / "b" / "grt_top_over_macro.tcl").is_file()
    assert pre1 == pre0 + ["source /work/grt_top_over_macro.tcl", "ot_topopen_on"]
    assert post1 == post0 + ["ot_topopen_off"]
    assert cfg1 == cfg0


def test_the_kit_generator_takes_exactly_the_six_named_cores(tmp_path):
    import core_flow
    assert core_flow.top_over_macro_cores() == SIX
    for i, c in enumerate(SIX):
        assert _hooks(tmp_path / f"s{i}", design=c, grt_top_over_macro=True)[1][-1] == "ot_topopen_on"
    for i, c in enumerate(OTHERS):
        with pytest.raises(SystemExit, match="approved for"):
            _hooks(tmp_path / f"o{i}", design=c, grt_top_over_macro=True)
        assert not (tmp_path / f"o{i}" / "grt_pre_core.tcl").exists()
        _hooks(tmp_path / f"d{i}", design=c)                      # without the option every core builds as before


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
def test_the_hook_itself_refuses_a_seventh_core():
    def on(core):
        # a named core gets past the check to the first database call, which plain tclsh does not have
        env = {k: v for k, v in os.environ.items() if k != "DESIGN_NAME"}
        if core is not None:
            env["DESIGN_NAME"] = core
        return subprocess.run(["tclsh"], input="source {%s}\nputs [catch {ot_topopen_on} e]:$e\n" % HOOK, env=env, capture_output=True, text=True).stdout
    for c in SIX:
        assert "ord::get_db_block" in on(c)
    for c in OTHERS + (None,):
        assert "is not one of the approved cores" in on(c)


LEF = """VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
MACRO blk
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 30 BY 30 ;
  OBS
    LAYER M1 ; RECT 0 0 30 30 ;
    LAYER M2 ; RECT 0 0 30 30 ;
    LAYER M3 ; RECT 0 0 30 30 ;
    LAYER M4 ; RECT 0 0 30 30 ;
  END
END blk
END LIBRARY
"""

CASE = r"""# small real global route: 40 vertical nets cross a macro blocked on M1..M4 with M5 as top layer.
# CASE: off | on | on_plant | on_inc | leak   (leak: M5 blocked over the whole die row, the closed layer opened behind the hook)
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef [lindex [glob $P/asap7_tech_1x*.lef] 0]; read_lef [lindex [glob $P/asap7sc7p5t_*_R_1x*.lef] 0]; read_lef $::env(W)/mac.lef
set b [odb::dbBlock_create [odb::dbChip_create [ord::get_db] [ord::get_db_tech]] t]; set t [ord::get_db_tech]
$b setDefUnits 1000; set u [$t getDbUnitsPerMicron]
set die [odb::Rect]; $die init 0 0 [expr {60*$u}] [expr {60*$u}]; $b setDieArea $die; $b setCoreArea $die
source /OpenROAD-flow-scripts/flow/platforms/asap7/openRoad/make_tracks.tcl
set db [ord::get_db]; set inv [$db findMaster INVx1_ASAP7_75t_R]; set mac [$db findMaster blk]
proc put {m n x y} { global b u; set i [odb::dbInst_create $b $m $n]; $i setOrigin [expr {round($x*$u)}] [expr {round($y*$u)}]; $i setPlacementStatus PLACED; return $i }
put $mac u_m 15 15
for {set k 0} {$k<40} {incr k} {
  set x [expr {20+0.54*$k}]; set a [put $inv a$k $x 4.32]; set c [put $inv c$k $x 54.0]
  set n [odb::dbNet_create $b n$k]; [$a findITerm Y] connect $n; [$c findITerm A] connect $n
}
set C $::env(CASE); set mx0 [expr {15*$u}]; set mx1 [expr {45*$u}]
if {$C eq "on_plant"} { odb::dbObstruction_create $b [$t findLayer M5] $mx0 $mx0 [expr {30*$u}] $mx1 }
if {$C eq "leak"} { odb::dbObstruction_create $b [$t findLayer M5] 0 [expr {20*$u}] [expr {60*$u}] [expr {40*$u}] }
set ::env(MIN_ROUTING_LAYER) M2; set ::env(MAX_ROUTING_LAYER) M5
set_routing_layers -signal M2-M5 -clock M2-M5
source $::env(HOOK)
if {$C ne "off"} { ot_topopen_on }
if {$C eq "leak"} { set_global_routing_layer_adjustment M7 0.0; set_global_routing_layer_adjustment M6 0.0; set_routing_layers -signal M2-M7 -clock M2-M7 }
global_route -allow_congestion -congestion_iterations 10
if {$C eq "on_inc"} {
  global_route -start_incremental
  for {set k 0} {$k<20} {incr k} { set i [$b findInst a$k]; $i setOrigin [expr {round((41.0+0.54*$k)*$u)}] [expr {round(4.32*$u)}] }
  global_route -end_incremental -allow_congestion
}
set g [$b getGCellGrid]; set gx [$g getGridX]; set gy [$g getGridY]; set L [$t findLayer M5]
foreach s {L R} { set ff($s) 0; set nn($s) 0 }
for {set i 0} {$i<[llength $gx]} {incr i} { for {set j 0} {$j<[llength $gy]} {incr j} {
  set x [expr {[lindex $gx $i]/double($u)}]; set y [expr {[lindex $gy $j]/double($u)}]
  if {$x<17||$x>42||$y<17||$y>42||abs($x-30)<2} continue
  set s [expr {$x<30?"L":"R"}]; incr nn($s); if {[$g getCapacity $L $i $j]-[$g getUsage $L $i $j]<=0} { incr ff($s) }
} }
puts "RESULT full_left [expr {100.0*$ff(L)/$nn(L)}] full_right [expr {100.0*$ff(R)/$nn(R)}]"
if {$C ne "off"} { ot_topopen_off }
puts "RESULT max [$b getMaxRoutingLayer]"
exit
"""


def _docker_ok():
    if os.environ.get("OT_DPG_REAL") != "1" or not shutil.which("docker"):
        return False
    try:
        return subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True, timeout=60).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


real = pytest.mark.skipif(not _docker_ok(), reason="opt-in: OT_DPG_REAL=1 with docker and the %s image" % IMAGE)


def _route(tmp_path, case):
    (tmp_path / "mac.lef").write_text(LEF)
    (tmp_path / "case.tcl").write_text(CASE)
    shutil.copyfile(HOOK, tmp_path / "hook.tcl")
    tmp_path.chmod(0o755)
    r = subprocess.run(["docker", "run", "--rm", "--network", "none", "--cpus=2", "--memory=6g", "-u", "%d:%d" % (os.getuid(), os.getgid()),
                        "-e", "HOME=/tmp", "-e", "W=/t", "-e", "HOOK=/t/hook.tcl", "-e", "CASE=" + case, "-e", "DESIGN_NAME=ot_s81sl_cap_rt", "-v", "%s:/t:ro" % tmp_path, IMAGE,
                        "bash", "-lc", "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /t/case.tcl"],
                       capture_output=True, text=True, timeout=600)
    out = r.stdout + r.stderr
    m = re.search(r"RESULT full_left (\S+) full_right (\S+)", out)
    assert m, out[-2000:]
    top = re.search(r"RESULT max (\d+)", out)
    return r.returncode, float(m.group(1)), float(m.group(2)), top and int(top.group(1)), out


@real
def test_router_closes_the_top_layer_without_the_hook(tmp_path):
    # the reason for the hook; when this turns red the router no longer has the rule and the hook can go
    rc, left, right, top, _ = _route(tmp_path, "off")
    assert (rc, left, right, top) == (0, 100.0, 100.0, 5)


@real
@pytest.mark.parametrize("case", ["on", "on_inc"])
def test_top_layer_open_also_after_an_incremental_route(tmp_path, case):
    rc, left, right, top, out = _route(tmp_path, case)
    assert (rc, left, right, top) == (0, 0.0, 0.0, 5)
    assert "OT_TOPOPEN off: 0 guides above M5" in out


@real
def test_a_really_blocked_layer_stays_closed(tmp_path):
    rc, left, right, top, _ = _route(tmp_path, "on_plant")
    assert (rc, left, right, top) == (0, 100.0, 0.0, 5)


@real
def test_a_guide_above_the_top_layer_stops_the_step(tmp_path):
    rc, _, _, _, out = _route(tmp_path, "leak")
    assert rc != 0
    assert re.search(r"OT_TOPOPEN: [1-9]\d* guides above M5", out)
