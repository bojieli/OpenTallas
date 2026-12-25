"""Check placement and obstruction traversal for the tap balance pass."""
import shutil
import subprocess
from pathlib import Path

import pytest

SOURCE = Path(__file__).with_name("tap_balance.tcl").read_text()
START = SOURCE.index("proc tb_seed_side ")
SEED = SOURCE[START:SOURCE.index("\n}", START) + 2]

# Horizontal strip A and vertical strip B overlap at (30, 20).
# Both are seeded toward the same sink at (90, 90).
MOCK = r"""
set tb_blk block
set scans 0
set obs {}
proc block {method} {
  switch $method {
    getObstructions {incr ::scans; return $::obs}
    getRows {return row}
    getCoreArea {return core}
    default {error $method}
  }
}
proc row {method} {return site}
proc site {method} {return 2}
proc layer1 {method} {return M1}
proc layer8 {method} {return M8}
proc box {self layer x0 y0 x1 y1 method} {
  switch $method {
    getBBox {return $self}
    getTechLayer {return $layer}
    xMin {return $x0}
    xMax {return $x1}
    yMin {return $y0}
    yMax {return $y1}
    default {error $method}
  }
}
interp alias {} core {} box core NULL 0 0 10000 10000
interp alias {} A {} box A layer1 10 15 70 20
interp alias {} B {} box B layer1 25 10 30 75
interp alias {} H {} box H layer8 0 0 100 100
interp alias {} sink {} box sink NULL 80 80 100 100
proc term {method} {return sink}
proc tree {method} {return term}
proc port {method} {return clk}
proc pass {} {
  set out {}
  foreach pair {{30 20} {10 15} {31 21} {25 75}} {
    lassign $pair x y
    lappend out [tb_seed_side port tree $x $y seed_strips]
  }
  puts "pass $::scans $out"
}
unset -nocomplain ::env(OT_CLK_OBS_HALO_ROWS)
set ::env(OT_TAP_SEED_SIDE) 0
set obs {core H A B}
pass
unset ::env(OT_TAP_SEED_SIDE)
pass
set obs {B A}
pass
set obs {core H}
pass
set obs {}
pass
set obs {A}
puts "single [tb_seed_side port tree 30 20]"
set obs {B}
puts "single [tb_seed_side port tree 30 20]"
puts "total $scans"
"""


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh not installed")
def test_pass_local_seed_cache(tmp_path):
    script = tmp_path / "seed.tcl"
    script.write_text(SEED + "\n" + MOCK)
    result = subprocess.run(["tclsh", str(script)], check=True, text=True, capture_output=True)
    lines = [s for s in result.stdout.splitlines() if not s.startswith("OT_TAP_SEED_SIDE")]
    assert lines == [
        "pass 0 {30 20} {10 15} {31 21} {25 75}",
        "pass 1 {30 24} {10 24} {31 21} {570 75}",
        "pass 2 {570 20} {10 24} {31 21} {570 75}",
        "pass 3 {30 20} {10 15} {31 21} {25 75}",
        "pass 4 {30 20} {10 15} {31 21} {25 75}",
        "single 30 24",
        "single 570 20",
        "total 6",
    ]
