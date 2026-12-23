"""S81-COL-STAGE2 12-22 (#769 review): clk_trim_insert.tcl wire_segs on a small synthetic database (M2 path, tech via M2->M3, M3 path, a second M2 path).
Needs OpenROAD: `openroad` on PATH or docker with openroad/orfs:asap7lock; skipped otherwise (the Tcl proc is cut out of the real file, no copy to drift)."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = HERE / "post_route_drv" / "clk_trim_insert.tcl"
BODY = 'set db [ord::get_db]; set tech [$db getTech]\nset blk [odb::dbBlock_create [odb::dbChip_create $db $tech] top]\nset m2 [$tech findLayer M2]; set m3 [$tech findLayer M3]\nset via ""\nforeach v [$tech getVias] { if {[[$v getBottomLayer] getName] eq "M2" && [[$v getTopLayer] getName] eq "M3"} { set via $v; break } }\nputs "TEST via [expr {$via eq "" ? "NONE" : [$via getName]}]"\nset net [odb::dbNet_create $blk n1]; set w [odb::dbWire_create $net]\nset enc [odb::dbWireEncoder]; $enc begin $w\n$enc newPath $m2 ROUTED\n$enc addPoint 1000 2000\n$enc addPoint 5000 2000\n$enc addTechVia $via\n$enc addPoint 5000 6000\n$enc addPoint 5000 9000\n$enc newPath $m2 ROUTED\n$enc addPoint 7000 100\n$enc addPoint 7000 400\n$enc end\nset got [k::wire_segs $net]\nforeach s $got { puts "SEG $s" }\nset want {{M2 1000 2000 5000 2000} {M3 5000 2000 5000 6000} {M3 5000 6000 5000 9000} {M2 7000 100 7000 400}}\nputs "TEST [expr {$got eq $want ? "PASS" : "FAIL expected $want"}]"\nexit\n'


def _proc():
    src = TCL.read_text().split("\n")
    i = next(k for k, l in enumerate(src) if l.strip().startswith("proc wire_segs"))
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


def test_wire_segs_follows_a_tech_via_to_the_next_layer_and_resets_on_a_new_path():
    with tempfile.TemporaryDirectory() as d:
        script = Path(d) / "t.tcl"
        script.write_text("read_lef /OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef\nnamespace eval k {\n" + _proc() + "\n}\n" + BODY)
        cmd = _runner(script)
        if cmd is None:
            pytest.skip("no OpenROAD")
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=300).stdout
        if "TEST via" not in out:
            pytest.skip("OpenROAD image/LEF not available here")
        assert "TEST PASS" in out, out[-1500:]
