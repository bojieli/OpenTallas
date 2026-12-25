"""lane_pg_trim_install: hook only kits that place the hcpost lane macro, once."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gen_phys


def _kit(tmp_path, cfg):
    (tmp_path / "config.mk").write_text(cfg)
    (tmp_path / "grt_pre.tcl").write_text("# base\n")
    return tmp_path


def test_lane_kit_hooked_once(tmp_path):
    kd = _kit(tmp_path, "export ADDITIONAL_LEFS = /work/macros/ot_dsrom_su_hcpost_lane_pr.lef\n")
    assert gen_phys.lane_pg_trim_install(kd)
    assert gen_phys.lane_pg_trim_install(kd)
    assert (kd / "grt_pre.tcl").read_text().count("source [file join") == 1
    assert "s81d_lane_pg_trim" in (kd / "s81_lane_pg_trim.tcl").read_text()


def test_other_kit_untouched(tmp_path):
    kd = _kit(tmp_path, "export ADDITIONAL_LEFS = /work/macros/ot_sram.lef\n")
    assert not gen_phys.lane_pg_trim_install(kd)
    assert (kd / "grt_pre.tcl").read_text() == "# base\n"


def test_lane_trim_by_position_without_via_handles(tmp_path):
    """A tech via has no block via. A missing handle must not affect the cut."""
    import subprocess

    # One stripe above a lane ends at y=1000. Pull it back to y=1600 and
    # keep only the via outside the removed segment, regardless of via kind.
    script = tmp_path / "trim.tcl"
    script.write_text("""
namespace eval ord {proc get_db_block {} {return block}}
namespace eval odb {
    proc dbSBox_destroy {box} {lappend ::removed $box}
    proc dbSBox_create {args} {lappend ::new_boxes $args}
}
proc block {method args} {
    switch $method {
        getDbUnitsPerMicron {return 1000}
        getInsts {return lane}
        findNet {return [lindex $args 0]}
    }
}
proc lane {method} {return [dict get {getMaster master getBBox bbox} $method]}
proc master {method} {return hcpost_lane}
proc bbox {method} {return [dict get {xMin 0 xMax 1000 yMin 0 yMax 1000} $method]}
proc VSS {method} {return wire}
proc VDD {method} {return {}}
proc wire {method} {return {stripe block_via tech_via null_via outside}}
proc stripe {method} {
    return [dict get {isVia 0 getTechLayer m5 xMin 100 xMax 200 yMin 1000 yMax 2000} $method]
}
proc m5 {method} {return M5}
proc handle {method} {return via_name}
proc via {block tech y method} {
    return [dict get [dict create isVia 1 getBlockVia $block getTechVia $tech \
        xMin 140 xMax 160 yMin $y yMax [expr {$y+20}]] $method]
}
interp alias {} block_via {} via handle NULL 1100
interp alias {} tech_via  {} via NULL handle 1200
interp alias {} null_via  {} via NULL NULL 1300
interp alias {} outside   {} via NULL handle 1700
source [lindex $argv 0]
puts [lsort $removed]
puts $new_boxes
""")
    hook = Path(__file__).with_name("s81_lane_pg_trim.tcl").resolve()
    result = subprocess.run(["tclsh", script, hook], text=True, stdout=subprocess.PIPE, check=True)
    assert result.stdout.splitlines()[-2:] == [
        "block_via null_via stripe tech_via",
        "{wire m5 100 1600 200 2000 STRIPE}",
    ]
