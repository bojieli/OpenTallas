"""S81-COL-LANE 12-13 PAD-KEEPOUT: pad_keepout.tcl pad / halo counts (Tcl proc run against a fake odb in tclsh; the 94134-pad
unit itself needs OpenROAD and is not reproduced here) and the gen_phys wiring (column types only, opt-in plan key pad_keepout)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as G
import schema as S

HERE = Path(__file__).resolve().parent
TCL = HERE / "pad_keepout.tcl"

FAKE = r"""
namespace eval ord {}
namespace eval odb {}
set ::made {}
proc mk {name props} { set ::props($name) $props; proc $name {m} "dict get \$::props($name) \$m" }
proc box {name l x0 y0 x1 y1} { mk $name [dict create getTechLayer $l xMin $x0 yMin $y0 xMax $x1 yMax $y1 isVia 0] }
mk L7 [dict create getName M7]
mk L8 [dict create getName M8]
mk L9 [dict create getName M9]
mk TECH [dict create findLayer_M8 L8]
proc TECH {m args} { return [expr {$args eq "M8" ? "L8" : "L9"}] }
mk DB {getTech TECH}
proc ord::get_db_block {} { return BLK }
proc ord::get_db {} { return DB }
proc odb::dbObstruction_create {blk lay x0 y0 x1 y1} { lappend ::made [list obs [$lay getName] $x0 $y0 $x1 $y1] }
proc odb::dbBlockage_create {blk x0 y0 x1 y1} { lappend ::made [list blk $x0 $y0 $x1 $y1] }
mk DIE {xMin 0 yMin 0 xMax 100000 yMax 100000}
box W1 L7 10000 0 10400 100000
mk SW1 {getWires W1}
mk PG1 {getSigType POWER getSWires SW1}
mk SIG {getSigType SIGNAL getSWires {}}
box TB1 L7 50000 50000 50200 50200
mk BP1 {getBoxes TB1}
mk BT1 {getName clk_t0 getBPins BP1}
box TB2 L7 60000 60000 60200 60200
mk BP2 {getBoxes TB2}
mk BT2 {getName rst_n_t1 getBPins BP2}
box TB3 L7 100 100 300 300
mk BP3 {getBoxes TB3}
mk BT3 {getName clk_t2 getBPins BP3}
box TB4 L7 70000 70000 70200 70200
mk BP4 {getBoxes TB4}
mk BT4 {getName data_o getBPins BP4}
box TB5 L7 80000 80000 80200 80200
mk BP5 {getBoxes TB5}
mk BT5 {getName strap_clk getBPins BP5}
mk BLK [dict create getDefUnits 1000 getDieArea DIE getNets [list PG1 SIG] getBTerms [list BT1 BT2 BT3 BT4 BT5]]
source $env(PAD_TCL)
puts "KEEP [ot_pad_keepout]"
puts "HALO [ot_pad_halo]"
puts "OBS [llength [lsearch -all -glob $::made obs*]] BLK [llength [lsearch -all -glob $::made blk*]]"
puts "M8 [llength [lsearch -all -glob $::made {obs M8 *}]] M9 [llength [lsearch -all -glob $::made {obs M9 *}]]"
puts "FIRSTBLK [lindex [lsearch -inline -glob $::made blk*] 0]"
puts "BLK1 [lsearch -inline -glob $::made blk*]"
"""


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh missing")
def test_pad_list_obstruction_and_halo_counts_on_a_fake_database(tmp_path):
    f = tmp_path / "fake.tcl"
    f.write_text(FAKE)
    r = subprocess.run(["tclsh", str(f)], env={"PAD_TCL": str(TCL), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr + r.stdout
    out = r.stdout
    # 21 PG sites (y = 2.16 + 4.32 k um, none inside 4.411 um of an edge) + 2 tap pads (clk_t0, rst_n_t1; clk_t2 is within 1 um of the
    # die corner, data_o is no clock / reset, strap_clk is skipped)
    assert "OT_PAD_KEEPOUT pads=23 pg=21 tap=2 obstructions=46" in out
    assert "KEEP 46" in out
    assert "OT_PAD_HALO tap pads=2 halo_dbu=500" in out and "HALO 2" in out
    assert "OBS 46 BLK 2" in out and "M8 23 M9 23" in out


def test_tcl_proc_contract():
    t = TCL.read_text()
    for proc in ("ot_pad_list", "ot_pad_keepout", "ot_pad_halo"):
        assert "proc %s " % proc in t
    assert "OT_PAD_HALO_UM" in t and "foreach L {M8 M9}" in t


def kit(tmp_path, gpl="/work/face_flops.tcl", grt="/work/hold_repair_pre.tcl", extra=""):
    kd = tmp_path / "kit"
    kd.mkdir()
    lines = ["export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl", "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl"]
    if gpl != "/work/face_flops.tcl":
        lines.append("override export PRE_GLOBAL_PLACE_TCL = %s" % gpl)
    if grt != "/work/hold_repair_pre.tcl":
        lines.append("override export PRE_GLOBAL_ROUTE_TCL = %s" % grt)
    (kd / "config.mk").write_text("\n".join(lines) + "\n" + extra)
    return kd


def test_column_type_with_the_key_gets_the_two_chained_hooks(tmp_path):
    kd = kit(tmp_path, grt="/work/grt_pre_nonport.tcl")      # the LAST assignment is the one chained
    before = (kd / "config.mk").read_text()
    rows = G.install_pad_keepout(kd, "col_h9_r0_p5__t1__pv5c8f2166", {"pad_keepout": True})
    assert rows == [("PRE_GLOBAL_PLACE_TCL", "pad_gpl_pre.tcl", "/work/face_flops.tcl"),
                    ("PRE_GLOBAL_ROUTE_TCL", "pad_grt_pre.tcl", "/work/grt_pre_nonport.tcl")]
    assert (kd / "pad_keepout.tcl").read_bytes() == TCL.read_bytes()
    assert (kd / "pad_gpl_pre.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_halo", "source /work/face_flops.tcl"]
    assert (kd / "pad_grt_pre.tcl").read_text().splitlines()[1:] == ["source /work/pad_keepout.tcl", "ot_pad_keepout",
                                                                      "source /work/grt_pre_nonport.tcl"]
    mk = (kd / "config.mk").read_text()
    assert mk.startswith(before)
    assert mk[len(before):].splitlines()[-2:] == ["override export PRE_GLOBAL_PLACE_TCL = /work/pad_gpl_pre.tcl",
                                                   "override export PRE_GLOBAL_ROUTE_TCL = /work/pad_grt_pre.tcl"]


@pytest.mark.parametrize("tn,t", [("col_h9_r0_p5__t1__pv5c8f2166", {}), ("col_h9_r0_p5__t1__pv5c8f2166", {"pad_keepout": False}),
                                  ("hd_serdes_n", {"pad_keepout": True}), ("slice_kv_x", {"pad_keepout": True})])
def test_other_types_and_absent_key_leave_the_kit_byte_identical(tmp_path, tn, t):
    kd = kit(tmp_path)
    before = sorted((p.name, p.read_bytes()) for p in kd.iterdir())
    assert G.install_pad_keepout(kd, tn, t) == []
    assert sorted((p.name, p.read_bytes()) for p in kd.iterdir()) == before


def test_a_kit_without_the_hooks_to_chain_is_refused(tmp_path):
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\n")
    with pytest.raises(SystemExit):
        G.install_pad_keepout(kd, "col_x", {"pad_keepout": True})


def test_schema_key_and_generator_call_site():
    props = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]
    assert props["pad_keepout"] == {"type": "boolean"}
    on_disk = json.loads((HERE / "die_plan.schema.json").read_text())
    assert on_disk == json.loads(json.dumps(S.SCHEMA))
    src = (HERE / "gen_phys.py").read_text()
    assert src.count("install_pad_keepout(kd, tn, t)") == 1
    assert src.index("install_pad_keepout(kd, tn, t)") < src.index("write_partition_freeze(P, tn, kd, planned_pins")
