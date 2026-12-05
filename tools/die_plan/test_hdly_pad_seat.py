"""HDLY-SEAT: tools/die_plan/hdly_pad_seat.tcl seats every u_hdly_ HB4 pad of a chain at its capture flop (mock OpenDB in tclsh); off by default.
    python3 -m pytest -q tools/die_plan/test_hdly_pad_seat.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = (Path(__file__).resolve().parent / "hdly_pad_seat.tcl").read_text()
PROC = SRC[SRC.index("proc ot_hdly_seat"):SRC.index("\not_hdly_seat\n")]
MOCK = r"""
namespace eval ord { proc get_db_block {} { return BLK } }
array set loc {}; array set st {}; array set bbx {}
set insts {}
proc BLK {m} { global insts; return $insts }
proc mk {name x0 y0 x1 y1} { global insts st bbx
  lappend insts $name; set st($name) PLACED; set bbx($name) [list $x0 $y0 $x1 $y1]
  proc $name {m args} "inst [list $name] \$m {*}\$args" }
proc inst {n m args} { global loc st bbx
  switch -- $m {
    getName { return $n } getPlacementStatus { return $st($n) } setPlacementStatus { set st($n) [lindex $args 0] }
    setLocation { set loc($n) $args } getBBox { proc BB_$n {m} "BB [list $n] \$m"; return BB_$n } getMaster { return MST }
    findITerm { return YIT } } }
proc MST {m} { return 0 }
proc BB {n m} { global bbx; lassign $bbx($n) a b c d; switch -- $m { xMin {return $a} yMin {return $b} xMax {return $c} yMax {return $d} } }
proc YIT {m} { return NETX }
proc NETX {m} { return {ITL ITP} }
proc ITL {m} { switch -- $m { isInputSignal {return 1} getInst {return u_ft_cap} } }
proc ITP {m} { switch -- $m { isInputSignal {return 1} getInst {return {u_hdly_ft1_i.g_b[7].g_k[2].u_hb}} } }
proc YIT {m} { switch -- $m { getNet {return NETX} } }
"""
# findITerm returns an object whose getNet is NETX; getITerms of NETX are the loads
MOCK = MOCK.replace("findITerm { return YIT }", "findITerm { return YIT }")
MOCK = MOCK.replace("proc NETX {m} { return {ITL ITP} }", "proc NETX {m} { switch -- $m { getITerms {return {ITL ITP}} } }")
CASE = r"""
mk {u_hdly_ft1_i.g_b[7].g_k[0].u_hb} 0 0 10 10
mk {u_hdly_ft1_i.g_b[7].g_k[1].u_hb} 500 500 510 510
mk {u_hdly_ft1_i.g_b[7].g_k[2].u_hb} 900 100 910 110
mk u_ft_cap 2000 4000 2100 4100
mk u_other 1 1 2 2
"""


def _run(env, show):
    if not shutil.which("tclsh"):
        pytest.skip("tclsh unavailable")
    script = MOCK + CASE + PROC + f"\nset ::env(OT_HDLY_SEAT) {env}\not_hdly_seat\n{show}\n"
    return subprocess.run(["tclsh"], input=script, text=True, capture_output=True, timeout=60)


def test_off_by_default():
    r = _run(0, "puts [array size loc]")
    assert "OT_HDLY_SEAT off" in r.stdout and r.stdout.strip().splitlines()[-1] == "0", r.stdout + r.stderr


def test_pads_seated_at_capture_flop():
    r = _run(1, "foreach k [lsort [array names loc]] { puts \"$k=$loc($k)\" }")
    assert "chains=1 pads_moved=3 chains_skipped=0" in r.stdout, r.stdout + r.stderr
    assert r.stdout.count("=2050 4050") == 3, r.stdout
