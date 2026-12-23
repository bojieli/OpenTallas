"""S81-COL-STAGE2 12-22 (#769 review by PR-REVIEW-3): clk_trim_insert.tcl keepout_build on a small synthetic database.
Pins: (1) the net filter (sigtype CLOCK or a clk|rst|reset name, and never our own clktrim_* nets), (2) the M1-M3 layer filter, (3) which rows land in occ,
(4) a loud refusal naming the row when the row origins are not on one lattice ry0 + k*rowh.
Needs OpenROAD (openroad on PATH or docker with openroad/orfs:asap7lock); skipped otherwise. The Tcl procs are cut out of the real file, no copy to drift."""
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = HERE / "post_route_drv" / "clk_trim_insert.tcl"
LEF = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef"

# rows 0,1000,..,5000 (rowh 1000); keepout margin 0 so the expected rows do not depend on the database unit
SETUP = r'''
set db [ord::get_db]; set tech [$db getTech]
set blk [odb::dbBlock_create [odb::dbChip_create $db $tech] top]
proc mknet {name sig layer x0 y x1} {
  global blk tech
  set net [odb::dbNet_create $blk $name]; $net setSigType $sig
  set w [odb::dbWire_create $net]; set enc [odb::dbWireEncoder]; $enc begin $w
  $enc newPath [$tech findLayer $layer] ROUTED; $enc addPoint $x0 $y; $enc addPoint $x1 $y; $enc end
}
mknet clk_a SIGNAL M2 100 2500 300      ;# clk name, M2          -> row 2000
mknet plainclock CLOCK M3 100 500 300   ;# CLOCK sigtype, M3     -> row 0
mknet rst_b SIGNAL M1 100 3500 300      ;# rst name, M1          -> row 3000
mknet clk_hi SIGNAL M4 100 4500 300     ;# clk name, M4 (above M3) -> none
mknet data_c SIGNAL M2 100 1500 300     ;# data net              -> none
mknet clktrim_x_n SIGNAL M2 100 5500 300 ;# our own trim net named clk-ish -> none
namespace eval k { variable occ [dict create]; variable rows {}; variable rowh 1000 }
proc mkrows {ys} { set k::rows {}; foreach y $ys { lappend k::rows [list $y 0 20000 R0 54] } }
mkrows {0 1000 2000 3000 4000 5000}
k::keepout_build 0
foreach ry [lsort -integer [dict keys $k::occ]] { puts "OCC $ry [dict get $k::occ $ry]" }
set k::occ [dict create]
mkrows {0 1000 1500 3000}
puts "REFUSE [catch {k::keepout_build 0} msg] $msg"
exit
'''


def _proc(name):
    src = TCL.read_text().split("\n")
    i = next(k for k, l in enumerate(src) if l.strip().startswith("proc " + name + " "))
    ind = len(src[i]) - len(src[i].lstrip())
    j = i + 1
    while not (src[j].startswith(" " * ind + "}") and len(src[j]) - len(src[j].lstrip()) == ind):
        j += 1
    return "\n".join(src[i:j + 1])


def _runner(script):
    if shutil.which("openroad"):
        return ["openroad", "-no_init", "-exit", str(script)]
    if shutil.which("docker"):
        return ["docker", "run", "--rm", "-v", "%s:/t.tcl:ro" % script, "openroad/orfs:asap7lock",
                "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-exit", "/t.tcl"]
    return None


def _run():
    with tempfile.TemporaryDirectory() as d:
        script = Path(d) / "t.tcl"
        script.write_text("read_lef %s\nnamespace eval k {\n%s\n%s\n}\n%s" % (LEF, _proc("wire_segs"), _proc("keepout_build"), SETUP))
        cmd = _runner(script)
        if cmd is None:
            pytest.skip("no OpenROAD")
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=300).stdout
        if "OT_CLKTRIM keepout" not in out:
            pytest.skip("OpenROAD image/LEF not available here: " + out[-300:])
        return out


def test_keepout_blocks_only_m1_m3_wires_of_original_clock_reset_nets():
    out = _run()
    occ = sorted(l for l in out.splitlines() if l.startswith("OCC "))
    # M2 clk_a -> row 2000, CLOCK sigtype M3 -> row 0, M1 rst_b -> row 3000; nothing for M4, the data net or the own clktrim_ net
    assert occ == ["OCC 0 {100 300}", "OCC 2000 {100 300}", "OCC 3000 {100 300}"], out[-1500:]
    assert "keepout 0nm: 3 wire shapes of 4 original clock/reset nets" in out, out[-1500:]


def test_keepout_refuses_rows_off_the_lattice_and_names_the_row():
    out = _run()
    line = next(l for l in out.splitlines() if l.startswith("REFUSE "))
    assert line.startswith("REFUSE 1 ") and "row at y=1500" in line and "off the lattice" in line, line
