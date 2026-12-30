"""CTS-SAME-PIN: the last pass of clock_taps.tcl gives every clock sink its own CLK pin position."""
import pathlib
import shutil
import subprocess

import pytest

HERE = pathlib.Path(__file__).resolve().parent
SRC = (HERE / "clock_taps.tcl").read_text()
PROCS = SRC[SRC.index("proc ct_sink_pin "):SRC.index("apply {{taps}")]

# mock odb: instance = {x pin_offset status master_is_block}; pin centre = (x + pin_offset, 100)
MOCK = r"""
proc mk {name x off {status PLACED} {block 0}} {
  global db; set db($name) [list $x $off $status $block]
  proc $name {m args} "inst_cmd $name \$m {*}\$args"
  proc $name.it {m args} "iterm_cmd $name \$m {*}\$args"
}
proc inst_cmd {n m args} {
  global db; lassign $db($n) x off st blk
  switch $m {
    getName {return $n} getITerms {return $n.it} getMaster {return master$blk}
    getPlacementStatus {return $st} getLocation {return [list $x 100]}
    setLocation {lset db($n) 0 [lindex $args 0]} setPlacementStatus {lset db($n) 2 [lindex $args 0]}
  }
}
proc iterm_cmd {n m args} {
  switch $m {getMTerm {return mterm} getInst {return $n} getBBox {return $n.box}}
}
proc boxes {names} {
  foreach n $names {
    proc $n.box {m} "global db; lassign \$db($n) x off; switch \$m {xMin - xMax {expr {\$x + \$off}} yMin - yMax {return 100}}"
  }
}
proc mterm {m} {return CLK}
proc master0 {m} {return 0}
proc master1 {m} {return 1}
"""


def run(cells):
    make = "".join(f"mk {' '.join(map(str, c))}\n" for c in cells)
    names = " ".join(c[0] for c in cells)
    its = " ".join(f"{c[0]}.it" for c in cells)
    script = (MOCK + PROCS + make + f"boxes {{{names}}}\n"
              f"proc net {{m}} {{switch $m {{getITerms {{return {{{its}}}}} getName {{return clk_t1}}}}}}\n"
              "ct_sink_uniq blk {net} 54\n"
              f"foreach n {{{names}}} {{puts \"$n [lindex $db($n) 0]\"}}\n")
    out = subprocess.run(["tclsh"], input=script, capture_output=True, text=True, check=True).stdout
    pos = dict(line.split() for line in out.splitlines() if not line.startswith("OT_"))
    return out, {k: int(v) for k, v in pos.items()}


pytestmark = pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")


def test_different_origins_same_pin_are_separated():
    out, pos = run([("a", 1000, 94), ("b", 1040, 54)])
    assert "moved 1 " in out
    assert pos == {"a": 1000, "b": 1094}


def test_same_origin_different_pins_stay():
    out, pos = run([("a", 1000, 94), ("b", 1000, 54)])
    assert "moved 0 " in out
    assert pos == {"a": 1000, "b": 1000}


def test_fixed_sink_stays_and_movable_one_moves():
    out, pos = run([("a", 1000, 0), ("b", 1000, 0, "FIRM")])
    assert pos == {"a": 1054, "b": 1000}


def test_step_continues_past_a_taken_position():
    _, pos = run([("a", 1000, 0), ("b", 1000, 0), ("c", 1054, 0)])
    assert len(set(pos.values())) == 3


def test_macro_pin_is_left_alone():
    out, pos = run([("a", 1000, 0), ("m", 1000, 0, "PLACED", 1)])
    assert "moved 0 " in out
