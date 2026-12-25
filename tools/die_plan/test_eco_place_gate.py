"""ECO PLACE GATE (TOOLFIX 12-25): nk_t4 placed 38 hold-pad cells off the rows (DPL-0004, 344 overlaps) and the flow went on to route.
tools/die_plan/eco_place_gate.tcl::ot_eco_place_gate must stop it (exit 1, 'ECO PLACE GATE FAIL') before detailed_route.

1. EXECUTED in `openroad -no_init -exit` on a tiny db built here (3 inverters, 37 rows, VDD/VSS global connect): legal + PG-connected new cell -> OK;
   off-row / overlap / outside-the-core cell -> FAIL, non-zero exit; a new cell with unconnected power/ground -> FAIL naming it.
   Skips (named reason) without an openroad binary or the asap7 platform dir (OT_PDK_ASAP7 or ~/.local/opentallas-pdk-asap7-platform/asap7).
2. every wired script sources the gate and calls it BEFORE its first route command; the loader snippet is executed (found -> OK, missing -> FAIL).
"""
import os, re, shutil, subprocess, tempfile
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / "tools/die_plan/eco_place_gate.tcl"
PDK = Path(os.environ.get("OT_PDK_ASAP7", os.path.expanduser("~/.local/opentallas-pdk-asap7-platform/asap7")))
T = "physical/die_plan/s81/cores/holdeco_1030/"
WIRED = [T + p for p in ("dsfd_rstg/holdeco_eco_tail.tcl", "ot_s81c_attn_hcore/eco1_tail.tcl", "ot_s81c_attn_hcore/eco2_tail.tcl", "ot_s81sl_ve_m/eco1_tail.tcl",
                         "ot_s81sl_vq/eco1_tail.tcl", "ot_s81sl_vq/eco2_tail.tcl", "ot_s81sl_vq/eco3_tail.tcl")] + [
    "physical/die_plan/qwen_compute/cores/legacy/hold_1s.tcl", "tools/closure_loop/hold_eco.tcl", "physical/s81_pq_return_delay/frozen/hold_eco.tcl",
    "physical/hbm_w2_rb_station_20261006/ff_eco/hold_eco.tcl", "physical/hbm_accel_die_views/common/post_route_hold_eco.tcl",
    "physical/hbm_result_relay_hold_20261007/patch.tcl", "physical/s81_ph_views/capture/startup_pin_patch.tcl", "physical/s81_ph_views/gather/root_selective_patch.tcl"]
ROUTE = re.compile(r"(^|[;{\[ \t])(detailed_route|global_route\s+-(?!start_incremental))")
VERILOG = """module top(input a, output y);
wire n1, n2;
INVx1_ASAP7_75t_R u0(.A(a), .Y(n1));
INVx1_ASAP7_75t_R u1(.A(n1), .Y(n2));
INVx1_ASAP7_75t_R u2(.A(n2), .Y(y));
endmodule
"""
need_or = pytest.mark.skipif(shutil.which("openroad") is None or not (PDK / "lef").is_dir(), reason="no openroad binary or no asap7 platform dir (OT_PDK_ASAP7)")


def run_or(body, env=None):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "t.v").write_text(VERILOG)
        (d / "t.tcl").write_text(f"""
read_lef {PDK}/lef/asap7_tech_1x_201209.lef
read_lef {PDK}/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_liberty [lindex [glob {PDK}/lib/NLDM/*INVBUF_RVT_TT*] 0]
read_verilog {d}/t.v
link_design top
initialize_floorplan -die_area {{0 0 10 10}} -core_area {{0 0 10 10}} -site asap7sc7p5t
set blk [ord::get_db_block]
set vdd [odb::dbNet_create $blk VDD]; $vdd setSigType POWER; $vdd setSpecial
set vss [odb::dbNet_create $blk VSS]; $vss setSigType GROUND; $vss setSpecial
add_global_connection -net VDD -pin_pattern {{^VDD$}} -power
add_global_connection -net VSS -pin_pattern {{^VSS$}} -ground
set k 0
foreach i [$blk getInsts] {{ $i setLocation [expr {{54*(40+$k*10)}}] 0; $i setPlacementStatus PLACED; incr k }}
global_connect
set existing [lmap i [$blk getInsts] {{$i getName}}]
source {GATE}
{body}
""")
        e = {k: v for k, v in os.environ.items()}
        e.update(env or {})
        r = subprocess.run(["openroad", "-no_init", "-exit", str(d / "t.tcl")], capture_output=True, text=True, env=e, timeout=180)
    return r.returncode, r.stdout + r.stderr


NEWCELL = """set m [[ord::get_db] findMaster BUFx2_ASAP7_75t_R]
set ni [odb::dbInst_create $blk $m nb0]; $ni setLocation 4320 0; $ni setPlacementStatus PLACED
%s
"""


@need_or
def test_legal_placement_and_pg_connected_new_cell_passes():
    rc, out = run_or(NEWCELL % "global_connect" + "ot_eco_place_gate $existing t_legal\nputs RAN_ON")
    assert rc == 0 and "ECO PLACE GATE OK (t_legal) new 1" in out and "RAN_ON" in out, out


@need_or
@pytest.mark.parametrize("what,move", [("off-row (site misaligned)", "$i setLocation 2754 135"), ("overlap", "$i setLocation 2160 0"),
                                       ("outside the core rows", "$i setLocation 2754 60000")])
def test_illegal_placement_fails_without_running_on(what, move):
    rc, out = run_or("set i [$blk findInst u1]\n" + move + "\not_eco_place_gate $existing t_bad\nputs RAN_ON")
    assert rc != 0 and "ECO PLACE GATE FAIL (t_bad) check_placement" in out and "RAN_ON" not in out, (what, rc, out)


@need_or
def test_new_cell_without_power_ground_fails_and_names_it():
    rc, out = run_or(NEWCELL % "" + "ot_eco_place_gate $existing t_pg\nputs RAN_ON")
    assert rc != 0 and "ECO PLACE GATE FAIL (t_pg)" in out and "nb0/VDD(BUFx2_ASAP7_75t_R) unconnected" in out and "RAN_ON" not in out, out
    # the same cell on a signal net instead of VDD is also refused
    rc, out = run_or(NEWCELL % "global_connect\n[$ni findITerm VDD] connect [$blk findNet n1]" + "ot_eco_place_gate $existing t_pg2\nputs RAN_ON")
    assert rc != 0 and "nb0/VDD(BUFx2_ASAP7_75t_R) on n1" in out, out


@need_or
def test_without_existing_list_only_placement_is_checked():
    rc, out = run_or("ot_eco_place_gate {} t_noex")
    assert rc == 0 and "power/ground check of new cells skipped" in out and "ECO PLACE GATE OK (t_noex)" in out, out


def _text(f):
    return (ROOT / f).read_text()


@pytest.mark.parametrize("f", WIRED)
def test_wired_script_gates_before_route(f):
    lines = _text(f).splitlines()
    call = [i for i, l in enumerate(lines) if l.startswith("ot_eco_place_gate ")]
    assert len(call) == 1, f
    assert any("source $g" in l for l in lines[:call[0]]) and any("ECO PLACE GATE FAIL eco_place_gate.tcl not found" in l for l in lines[:call[0]])
    route = [i for i, l in enumerate(lines) if ROUTE.search(l) and not l.lstrip().startswith("#") and i > call[0] - 1 and i != call[0]]
    assert route and call[0] < route[0]
    # no route command (other than the incremental GRT start) before the gate
    before = [i for i, l in enumerate(lines[:call[0]]) if re.search(r"(^|[;{\[ \t])detailed_route\s", l) and not l.lstrip().startswith("#") and "puts" not in l and "error" not in l]
    assert not before, (f, before)
    assert lines[call[0]].startswith("ot_eco_place_gate [dict keys $loc0] {") or (
        lines[call[0]].startswith("ot_eco_place_gate $ot_gate_existing {") and any(l.startswith("set ot_gate_existing [lmap ") for l in lines[:call[0]]))


@need_or
def test_loader_snippet_executes():
    lines = _text(WIRED[0]).splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("# ECO PLACE GATE"))
    snip = "\n".join(lines[i:i + 5]) + "\not_eco_place_gate_probe"
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "s.tcl").write_text("proc ot_eco_place_gate_probe {} { puts PROC_LOADED_[llength [info procs ot_eco_place_gate]] }\n" + snip + "\nputs RAN_ON\n")
        for gate, found in ((str(GATE), True), ("", False)):
            e = dict(os.environ); e["OT_ECO_GATE_TCL"] = gate
            r = subprocess.run(["openroad", "-no_init", "-exit", str(Path(d) / "s.tcl")], capture_output=True, text=True, env=e, timeout=60)
            o = r.stdout + r.stderr
            if found:
                assert r.returncode == 0 and "PROC_LOADED_1" in o and "RAN_ON" in o and "not found" not in o, o
            else:
                assert r.returncode != 0 and "ECO PLACE GATE FAIL eco_place_gate.tcl not found" in o and "RAN_ON" not in o, o
