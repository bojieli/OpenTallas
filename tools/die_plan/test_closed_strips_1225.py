"""CLOSED-STRIPS 12-25: plan key closed_strips -> no cell and no signal wire in a declared gap, proven in the database."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import closed_strips as CS  # noqa: E402
import gen_phys as G  # noqa: E402
import test_tail_copy_anchor as T  # noqa: E402

STRIP = {"name": "g1", "rect_um": [100.008, 27.0, 108.0, 81.0], "top_layer": "M7"}          # between core_l (.. 100.008) and core_r (108.0 ..)


def plan(**kw):
    t = dict(outline_um=[216.0, 108.0], closed_strips=[dict(STRIP)], clock={}, **kw)
    return t


# ---- plan side ---------------------------------------------------------------------------------------------------------------
def test_a_clean_strip_passes_and_no_key_is_no_strip():
    assert CS.rows("t", plan(), [("l", (0, 27, 100.008, 81)), ("r", (108.0, 27, 208.0, 81))]) == [STRIP]
    assert CS.rows("t", dict(outline_um=[1, 1])) == []


@pytest.mark.parametrize("rect, near", [([100.0, 27.0, 108.0, 81.0], "[99.954, 27.0, 108.0, 81.0]"), ([100.008, 27.1, 108.0, 80.9], "[100.008, 27.0, 108.0, 81.0]")])
def test_off_grid_stops_and_names_the_nearest_covering_rectangle(rect, near):
    t = plan()
    t["closed_strips"][0]["rect_um"] = rect
    with pytest.raises(ValueError, match="off the 0.054 x 0.27 um grid") as e:
        CS.rows("t", t)
    assert near in str(e.value) and "reaches into core" not in str(e.value)
    with pytest.raises(ValueError, match="reaches into core big"):      # growing outwards may never end in a core unsaid
        CS.rows("t", t, [("big", (0, 0, 100.2, 108))])


OBJECTS = {
    "station a": dict(internal_stations=[dict(name="a", regs_um=[[104, 50]])]),
    "feed-through f": dict(ft_slots=[dict(name="f", regs_um=[[1, 1]], bit_sites_um=[[[104, 50], [1, 1]]])]),
    "relay r": dict(relay_sites={"r": [104, 50]}),
    "reset tap": dict(reset=dict(local_taps_um=[[104, 50]])),
}
CLOCKS = {
    "tap k": dict(added_taps=[dict(name="k", xy=[104, 50])]),
    "register bank b": dict(soft_reg_banks=[dict(name="b", bit_sites_um=[[104, 50]])]),
    "clock band w": dict(landing_contract=dict(bands=dict(w=dict(rects_um=[[90, 40, 101, 45]])))),
    "clock band v": dict(landing_contract=dict(bands=dict(v=dict(rect_um=[90, 40, 101, 45])))),
}


@pytest.mark.parametrize("label", list(OBJECTS) + list(CLOCKS))
def test_every_kind_of_plan_object_in_a_strip_stops(label):
    t = plan(**OBJECTS.get(label, {}))
    t["clock"] = CLOCKS.get(label, {})
    with pytest.raises(ValueError, match="holds 1 object.*" + label):
        CS.rows("t", t, objects=CS.plan_objects(t))
    t["closed_strips"][0]["rect_um"] = [100.008, 81.0, 108.0, 94.5]      # beside it: passes
    CS.rows("t", t, objects=CS.plan_objects(t))


def test_pin_tap_and_core_in_a_strip_stop():
    t = plan()
    with pytest.raises(ValueError, match="pin d.3."):
        CS.rows("t", t, objects=CS.plan_objects(t, pins=[dict(name="d[3]", x=104, y=80)]))
    with pytest.raises(ValueError, match="tap clk_t4"):
        CS.rows("t", t, objects=CS.plan_objects(t, taps=[("clk_t4", 104, 80)]))
    with pytest.raises(ValueError, match="reaches into core m"):
        CS.rows("t", t, [("m", (90, 0, 100.1, 108))])
    CS.rows("t", t, [("m", (90, 0, 100.06, 108))])                       # zcheck's 0.06 um


def test_outside_empty_and_double_names_stop_together():
    t = plan()
    t["closed_strips"] = [dict(name="a", top_layer="M5", rect_um=[0, 0, 0, 27.0]), dict(name="a", top_layer="M5", rect_um=[0, 0, 540.0, 27.0])]
    with pytest.raises(ValueError) as e:
        CS.rows("t", t)
    assert str(e.value).count("outside the outline") == 2 and "used twice" in str(e.value)


def test_a_core_without_a_readable_outline_stops(tmp_path):
    with pytest.raises(ValueError, match="outline of 1 core"):
        CS.core_boxes([("u", "m", str(tmp_path / "none.lef"), "", 0, 0, "R0")])


CFG = "export MAX_ROUTING_LAYER = M7\nexport PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\nexport PRE_DETAIL_PLACE_TCL = /work/rel.tcl\n" \
      "export PRE_GLOBAL_ROUTE_TCL = /work/grt_pre.tcl\n"


def test_kit_files_and_a_kit_without_the_key(tmp_path):
    (tmp_path / "config.mk").write_text(CFG)
    assert CS.install(tmp_path, "t", dict(outline_um=[1, 1]), last_hook=G._last_hook) == []
    assert [p.name for p in tmp_path.iterdir()] == ["config.mk"] and (tmp_path / "config.mk").read_text() == CFG
    CS.install(tmp_path, "t", plan(), last_hook=G._last_hook)
    cfg = (tmp_path / "config.mk").read_text().splitlines()
    for var, f, call in CS.HOOKS:
        assert G._last_hook(cfg, var) == f"/work/{f}"
        body = (tmp_path / f).read_text()
        base = re.search(rf"^export {var} = (\S+)", CFG, re.M)
        assert body.rstrip().endswith(call) and (not base or body.index(f"source {base.group(1)}\n") < body.index(call))
    assert "{g1 100.0080 27.0000 108.0000 81.0000 M7}" in (tmp_path / "closed_strips_data.tcl").read_text()


def test_generator_and_schema_know_the_key():
    import schema
    gp = (HERE / "gen_phys.py").read_text()
    i = gp.index("closed_strips.install(")
    assert i > max(gp.rindex(f"    {f}(kd, tn, t)") for f in ("install_place_blockages", "install_rowless_block", "install_reg_chain_even"))   # wraps their hooks
    k = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["closed_strips"]
    assert k["items"]["required"] == ["name", "rect_um", "top_layer"] and k["items"]["additionalProperties"] is False


# ---- database side -----------------------------------------------------------------------------------------------------------
LEF = T._XC_LEF.replace("SIZE 100 BY 100", "SIZE 100 BY 54").replace("0.0 50.0 0.5 50.2", "0.0 30.0 0.5 30.2").replace("0.0 60.0 0.5 60.2", "0.0 40.0 0.5 40.2") \
    .replace("END core_m\n", "  OBS\n" + "".join(f"    LAYER M{k} ;\n      RECT 1 0 100 54 ;\n" for k in range(1, 6)) + "  END\nEND core_m\n")
N = 60


def verilog():
    v = ["module t(input wire clk, input wire d, output wire y);", "  wire " + ", ".join(f"n{k}" for k in range(N + 1)) + ";", f"  assign y = n{N};",
         "  core_m u_l (.a(n1), .clk(clk));", "  core_m u_r (.a(n2), .clk(clk));", "  DFFHQNx1_ASAP7_75t_R s (.CLK(clk), .D(d), .QN(n0));"]
    v += [f"  DFFHQNx1_ASAP7_75t_R f{k} (.CLK(clk), .D(n{k}), .QN(n{k + 1}));" for k in range(N)]
    return "\n".join(v + ["endmodule"]) + "\n"


# cells k even below, odd above the gap: every net runs through or round it
TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7
foreach l {asap7_tech_1x_201209.lef asap7sc7p5t_28_R_1x_220121a.lef} { read_lef $P/lef/$l }
read_lef /work/core_m.lef
read_verilog /work/t.v
link_design t
initialize_floorplan -die_area "0 0 216 108" -core_area "2.16 2.16 213.84 105.84" -site asap7sc7p5t
source $P/openRoad/make_tracks.tcl
set blk [ord::get_db_block]; set u [$blk getDbUnitsPerMicron]
proc put {n x y st} { global blk u; set i [$blk findInst $n]; $i setPlacementStatus PLACED; $i setLocation [expr {round($x*$u)}] [expr {round($y*$u)}]; $i setPlacementStatus $st }
put u_l 0.008 27 FIRM; put u_r 108 27 FIRM
cut_rows -halo_width_x 0 -halo_width_y 0
place_tapcells -master TAPCELL_ASAP7_75t_R -distance 25
set ::env(MIN_ROUTING_LAYER) M2; set ::env(MAX_ROUTING_LAYER) M7
add_global_connection -net VDD -pin_pattern {^VDD$} -power
add_global_connection -net VSS -pin_pattern {^VSS$} -ground
global_connect
set_voltage_domain -name CORE -power VDD -ground VSS
define_pdn_grid -name g -voltage_domains CORE
add_pdn_stripe -grid g -layer M1 -width 0.018 -pitch 0.54 -offset 0 -followpins
add_pdn_stripe -grid g -layer M2 -width 0.018 -pitch 0.54 -offset 0 -followpins
add_pdn_stripe -grid g -layer M5 -width 0.12 -spacing 0.072 -pitch 5.4 -offset 1.5
add_pdn_stripe -grid g -layer M6 -width 0.288 -spacing 0.096 -pitch 5.4 -offset 1.5
add_pdn_connect -grid g -layers {M1 M2}
add_pdn_connect -grid g -layers {M2 M5}
add_pdn_connect -grid g -layers {M5 M6}
pdngen
place_pins -hor_layers M4 -ver_layers M5
for {set k 0} {$k < 60} {incr k} { put f$k [expr {101 + ($k % 6)*1.08}] [expr {($k % 2) ? 83.16 : 21.6}] PLACED }
put s 101 16.2 PLACED
foreach {k x} {0 102.06 1 105.3} {
  set i [odb::dbInst_create $blk [[ord::get_db] findMaster TAPCELL_ASAP7_75t_R] tapx$k]; $i setLocation [expr {round($x*$u)}] [expr {54*$u}]; $i setPlacementStatus FIRM
}
global_connect
source /work/closed_strips_data.tcl
source /work/closed_strips.tcl
@PRE@
if {[catch {@LAY@} e]} { puts "CAUGHT $e"; exit }
@MID@
set S [list [expr {round(100.008*$u)}] [expr {27*$u}] [expr {108*$u}] [expr {81*$u}]]
proc cells {} { global blk S; set n 0; foreach i [$blk getInsts] { if {[[$i getMaster] isBlock] || [string match "*TAPCELL*" [[$i getMaster] getName]]} continue; if {[ot_cs_hit [ot_cs_box [$i getBBox]] $S]} { incr n } }; return $n }
@FLOW@
exit
"""
ROUTE = r"""
foreach l [glob $P/lib/NLDM/*SEQ_RVT_FF*.lib $P/lib/NLDM/*SEQ_RVT_FF*.lib.gz] { read_liberty $l }
source $P/setRC.tcl
global_placement -density 0.5 -skip_io
@DPL@
detailed_placement
check_placement -verbose
puts "CELLS_IN_STRIP [cells]"
set_routing_layers -signal M2-M7
@GRT@
global_route -allow_congestion -guide_file /work/r.guide
detailed_route -droute_end_iter 5 -output_drc /work/drc.rpt
@DRT@
set n 0; set sup 0
foreach net [$blk getNets] {
  if {[$net getSigType] in {POWER GROUND}} { foreach sw [$net getSWires] { foreach b [$sw getWires] { if {[ot_cs_hit [ot_cs_box $b] $S]} { incr sup } } }; continue }
  set w [$net getWire]; if {$w eq "NULL"} continue
  set d [odb::dbWirePathItr]; set sh [odb::dbShape]; set p [odb::dbWirePath]; set q [odb::dbWirePathShape]
  $d begin $w
  while {[$d getNextPath $p]} { while {[$d getNextShape $q]} { set z [$q cget -shape]; if {[ot_cs_hit [list [$z xMin] [$z yMin] [$z xMax] [$z yMax]] $S]} { incr n } } }
}
puts "WIRES_IN_STRIP $n SUPPLY $sup"
set k 0; foreach o [$blk getObstructions] { incr k }
puts "OBS_LEFT $k BLOCKAGES [llength [$blk getBlockages]]"
puts "DRC [expr {[file exists /work/drc.rpt] ? [llength [lsearch -all [split [read [open /work/drc.rpt]] \n] {*violation type*}]] : 0}]"
"""


def run(d, lay="ot_cs_lay gpl", pre="", mid="", flow="", strips="{g1 100.008 27 108 81 M7}"):
    if not shutil.which("docker"):
        pytest.skip("no docker")
    d.mkdir(exist_ok=True)
    (d / "core_m.lef").write_text(LEF)
    (d / "t.v").write_text(verilog())
    (d / "closed_strips_data.tcl").write_text("set ::ot_closed_strips {" + strips + "}\n")
    shutil.copy(HERE / "closed_strips.tcl", d)
    t = TCL
    for k, v in (("PRE", pre), ("LAY", lay), ("MID", mid), ("FLOW", flow)):
        t = t.replace(f"@{k}@", v)
    (d / "t.tcl").write_text(t)
    d.chmod(0o777)
    cmd = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /work/t.tcl; chmod -R a+rwX /work"
    r = subprocess.run(["docker", "run", "--rm", "--memory=6g", "--memory-swap=6g", "-v", f"{d}:/work", "openroad/orfs:asap7lock", "bash", "-lc", cmd],
                       capture_output=True, text=True, timeout=900)
    if r.returncode and "Unable to find image" in r.stderr:
        pytest.skip("image missing")
    return r.stdout + r.stderr


def flow(dpl="", grt="", drt=""):
    return ROUTE.replace("@DPL@", dpl).replace("@GRT@", grt).replace("@DRT@", drt)


def num(log, key):
    m = re.search(key + r" (\d+)", log)
    assert m, log[-4000:]
    return int(m.group(1))


def test_route_keeps_cells_and_wires_out_and_lets_the_supply_through(tmp_path):
    log = run(tmp_path / "on", flow=flow("ot_cs_lay dpl", "ot_cs_lay grt", "ot_cs_remove"))
    assert "stage=gpl: 1 strip(s) closed" in log and "stage=grt: 1 strip(s) closed" in log and "had opened" not in log, log[-4000:]
    assert "2 tap / endcap cell(s) kept" in log                                    # and check_placement above accepted them
    assert num(log, "CELLS_IN_STRIP") == 0 and num(log, "WIRES_IN_STRIP") == 0 and num(log, "SUPPLY") > 0
    assert num(log, "OBS_LEFT") == 0 and num(log, "BLOCKAGES") > 0 and num(log, "DRC") == 0
    log = run(tmp_path / "off", lay="", flow=flow())                              # red control: without the strip the gap is used
    assert num(log, "CELLS_IN_STRIP") + num(log, "WIRES_IN_STRIP") > 0


BREAK = {
    "one layer": "proc ot_cs_test_hook {} { foreach o [[ord::get_db_block] getObstructions] { if {[[[$o getBBox] getTechLayer] getName] eq {M4}} { odb::dbObstruction_destroy $o } } }",
    "one piece": "proc ot_cs_test_hook {} { odb::dbObstruction_destroy [lindex [[ord::get_db_block] getObstructions] 3] }",
    "the cells": "proc ot_cs_test_hook {} { odb::dbBlockage_destroy [lindex [[ord::get_db_block] getBlockages] 0] }",
}


@pytest.mark.parametrize("what", list(BREAK))
def test_a_strip_left_open_in_the_database_stops(tmp_path, what):
    log = run(tmp_path / "x", pre=BREAK[what])
    assert "CAUGHT OT_CLOSED_STRIP FAIL: stage=gpl, still open in the database" in log, log[-3000:]


INSIDE = {
    "core g1:u_l": "put u_l 1.008 27 FIRM",
    "fixed cell g1:f7": "put f7 102.6 54 FIRM",
    "pin g1:y": "foreach p [[$blk findBTerm y] getBPins] { odb::dbBPin_destroy $p }; set p [odb::dbBPin_create [$blk findBTerm y]]; "
                "odb::dbBox_create $p [[ord::get_db_tech] findLayer M5] {*}[lmap v {104 50 104.1 50.5} {expr {round($v*$u)}}]; $p setPlacementStatus FIRM",
}


@pytest.mark.parametrize("what", list(INSIDE))
def test_an_object_inside_stops_before_placement(tmp_path, what):
    log = run(tmp_path / "x", pre=INSIDE[what])
    assert "CAUGHT OT_CLOSED_STRIP FAIL: 1 object(s) inside a closed strip: " + what in log, log[-3000:]


def test_a_hook_that_clears_layers_is_repaired_and_named(tmp_path):
    wipe = "foreach o [$blk getObstructions] { if {[[[$o getBBox] getTechLayer] getName] eq {M7}} { odb::dbObstruction_destroy $o } }\nset own [odb::dbObstruction_create $blk [[ord::get_db_tech] findLayer M3] 0 0 500 500]\n"
    log = run(tmp_path / "x", mid=wipe + "ot_cs_lay grt\not_cs_remove\nputs \"OBS_LEFT [llength [$blk getObstructions]]\"")
    assert "stage=grt: another hook had opened g1:M7; laid again" in log and "stage=grt: 1 strip(s) closed" in log, log[-3000:]
    assert num(log, "OBS_LEFT") == 1                                               # someone else's obstruction stays


def test_top_layer_leaves_the_layers_above_open(tmp_path):
    """also: a wire crosses above top_layer in a real route, none runs through below it"""
    q = 'foreach o [$blk getObstructions] { dict set L [[[$o getBBox] getTechLayer] getName] 1 }; puts "LAYERS [lsort [dict keys $L]]"'
    assert "LAYERS M2 M3 M4 M5" in run(tmp_path / "x", mid=q, strips="{g1 100.008 27 108 81 M5}")


def test_a_long_strip_is_laid_and_proven_in_seconds(tmp_path):
    """400 um of strip with a rail every 0.27 um and a via row on it: the work grows with the length, not with its square"""
    f = tmp_path / "t.tcl"
    f.write_text("source %s\nset c {}\nfor {set y 0} {$y < 1600000} {incr y 1080} { lappend c [list -10 $y 40000 [expr {$y+216}]]; foreach x {900 9000 20000} { lappend c [list $x [expr {$y+100}] [expr {$x+300}] [expr {$y+500}]] } }\n" % (HERE / "closed_strips.tcl") +
                 "set t [clock milliseconds]; set r [ot_cs_sub {0 0 34560 1600000} $c]; set a 0; foreach b $r { lassign $b p q s e; set a [expr {$a+($s-$p)*($e-$q)}] }\n"
                 "puts \"AREA $a LEFT [llength [ot_cs_sub {0 0 34560 1600000} [concat $c $r]]] MS [expr {[clock milliseconds]-$t}]\"\n")
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=120, check=True).stdout
    n = 1600000 // 1080 + 1                                                    # rails; the last one has its via row cut at the end
    rails = sum(min(1600000, 1080 * k + 216) - 1080 * k for k in range(n)) * 34560
    vias = sum(max(0, min(1600000, 1080 * k + 500) - min(1600000, 1080 * k + 216)) for k in range(n)) * 900
    assert int(re.search(r"AREA (\d+)", out).group(1)) == 34560 * 1600000 - rails - vias and "LEFT 0 " in out
    assert int(re.search(r"MS (\d+)", out).group(1)) < 15000, out


def test_no_top_layer_stops():
    t = plan()
    del t["closed_strips"][0]["top_layer"]
    with pytest.raises(ValueError, match="g1: no top_layer"):
        CS.rows("t", t)


def _views(d, a="M5", b="M7"):
    """two cores of 100 x 54 um: full boxes up to M5 / up to b; a thin M8 wire of core b is no blocked layer"""
    out = []
    for inst, top, x in (("u_l", a, 0.008), ("u_r", b, 108.0)):
        obs = "".join(f"    LAYER M{k} ;\n      RECT 0 0 100 54 ;\n" for k in range(1, int(top[1:]) + 1)) + "    LAYER M8 ;\n      RECT 0 1 100 2 ;\n"
        (d / f"{inst}.lef").write_text(f"MACRO m_{inst}\n  SIZE 100 BY 54 ;\n  PIN a\n  END a\n  OBS\n{obs}  END\nEND m_{inst}\n")
        out.append((inst, f"m_{inst}", str(d / f"{inst}.lef"), "", x, 27.0, "R0"))
    return out


def test_the_neighbours_layers_are_printed_and_a_difference_is_marked(tmp_path, capsys):
    (tmp_path / "config.mk").write_text(CFG)
    m = _views(tmp_path)
    CS.install(tmp_path, "t", plan(), m, last_hook=G._last_hook)
    out = capsys.readouterr().out
    assert "CLOSED_STRIPS MARK g1: closed up to M7; u_l blocks up to M5, u_r blocks up to M7; both block up to M5" in out
    t = plan()
    t["closed_strips"][0]["top_layer"] = "M5"
    CS.install(tmp_path, "t", t, m, last_hook=G._last_hook)
    out = capsys.readouterr().out
    assert "MARK" not in out and "g1: closed up to M5; u_l blocks up to M5, u_r blocks up to M7" in out
    CS.install(tmp_path, "t", t, m[:1], last_hook=G._last_hook)                  # the outline on the other side: the one core counts
    assert "MARK" not in capsys.readouterr().out
    CS.install(tmp_path, "t", t, [], last_hook=G._last_hook)
    assert "MARK g1: closed up to M5; no core beside it; both block up to unknown" in capsys.readouterr().out


CROSS = {"M7": 0, "M5": 1}


@pytest.mark.parametrize("top", list(CROSS))
def test_wires_cross_above_top_layer_only(tmp_path, top):
    """20 nets from the left to the right of the gap over both cores, on M6 at the least: with the gap closed up to M5 they cross it"""
    pre = r"""
for {set k 0} {$k < 20} {incr k} {
  set n [odb::dbNet_create $blk x$k]
  foreach {s px} {i 60.0 o 160.0} {
    set bt [odb::dbBTerm_create $n x${k}_$s]; $bt setIoType [expr {$s eq "i" ? "INPUT" : "OUTPUT"}]
    set p [odb::dbBPin_create $bt]; set y [expr {round((43.2 + ($k % 4)*1.024 + ($k / 4)*5.4)/0.064)*0.064}]   ;# between the M6 straps
    odb::dbBox_create $p [[ord::get_db_tech] findLayer M6] {*}[lmap v [list $px $y [expr {$px+1}] [expr {$y+0.032}]] {expr {round($v*$u)}}]; $p setPlacementStatus FIRM
  }
}
"""
    log = run(tmp_path / "x", pre=pre, strips="{g1 100.008 27 108 81 %s}" % top, flow=flow("ot_cs_lay dpl", "ot_cs_lay grt", "ot_cs_remove")
              .replace("set n 0; set sup 0", "set n 0; set sup 0; set low 0").replace("{ incr n }", "{ incr n; set tl [$z getTechLayer]; if {$tl ne {NULL} && [$tl getRoutingLevel] <= 5} { incr low } }")
              .replace('puts "WIRES_IN', 'puts "LOW $low"; puts "WIRES_IN'))
    assert num(log, "LOW") == 0 and (num(log, "WIRES_IN_STRIP") >= 20) == bool(CROSS[top]), log[-3000:]
    assert num(log, "DRC") == 0
