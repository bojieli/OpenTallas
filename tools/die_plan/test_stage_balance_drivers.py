"""C-PV-SOFTSEAT: stage_balance.tcl seeds the soft launch register of each cut-port leg as kind drv (tclsh mock odb)."""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = (HERE / "stage_balance.tcl").read_text()
PROCS = TCL[TCL.index("proc sb_env "):TCL.index("proc sb_um ")] + TCL[TCL.index("# -> names of the soft (PLACED)"):TCL.index("proc sb_seed ")]
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")

# mock odb: objects are procs dispatching on the method name
MOCK = r"""
set ::sb_depth 64
proc obj {name body} { proc $name {m args} $body }
# net N: driver iterm, bterms; iterm: inst, mterm, dir; inst: master, status, iterms
proc mknet {n drv} { obj $n "switch -- \$m { getName { return $n } getITerms { return [list $drv] } }" }
proc mkit {it inst mt dir net} {
  set o [expr {$dir eq "out"}]; set i [expr {$dir eq "in"}]
  obj $it "switch -- \$m { getInst { return $inst } getMTerm { return ${it}_mt } isOutputSignal { return $o } isInputSignal { return $i } getNet { return $net } }"
  obj ${it}_mt "switch -- \$m { getName { return $mt } }"
}
proc mkinst {i master st its} {
  obj $i "switch -- \$m { getName { return $i } getMaster { return ${i}_m } getPlacementStatus { return $st } getITerms { return [list $its] } }"
  obj ${i}_m "switch -- \$m { getName { return $master } }"
}
proc mkbt {b name io net} { obj $b "switch -- \$m { getName { return {$name} } getIoType { return $io } getNet { return $net } }" }
# port o_vport_E_p[0] <- BUF b0 <- FIRM station st0 (D <- net d0) <- soft register u_vport_E.q (PLACED)
mknet n_port b0_o; mkit b0_o b0 Y out n_port; mkit b0_i b0 A in n_b0; mkinst b0 BUFx2 PLACED {b0_i b0_o}
mknet n_b0 st0_q; mkit st0_q st0 QN out n_b0; mkit st0_d st0 D in n_d0; mkinst st0 DFFHQNx1 FIRM {st0_d st0_q}
mknet n_d0 r0_q; mkit r0_q r0 QN out n_d0; mkit r0_d r0 D in n_x; mkinst r0 DFFHQNx1 PLACED {r0_d r0_q}
# port o_efault_p (pb_o_efault: OR tree) <- OR2 logic
mknet n_ef or_y; mkit or_y or1 Y out n_ef; mkinst or1 OR2x2 PLACED {or_y}
# port o_other (not a cut port) <- soft register r9
mknet n_o9 r9_q; mkit r9_q r9 QN out n_o9; mkinst r9 DFFHQNx1 PLACED {r9_q}
mkbt bt0 {o_vport_E_N_vo_d4_p[0]} OUTPUT n_port
mkbt bt1 o_efault_fault_p OUTPUT n_ef
mkbt bt2 {o_other[0]} OUTPUT n_o9
mkbt bt3 {i_x_p[0]} INPUT n_o9
obj blk { switch -- $m { getBTerms { return {bt0 bt1 bt2 bt3} } } }
"""


def run(body):
    r = subprocess.run(["tclsh"], input=MOCK + PROCS + body, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


def test_walks_through_buffer_and_firm_station_to_the_soft_register():
    out = run('puts [sb_drivers blk {_p$}]; puts $::sb_drv_stat\n')
    assert out[0] == "r0"                      # not st0 (FIRM, plan-seated), not r9 (not a cut port)
    assert out[1:] == ["2", "1", "1"]          # 2 cut-port bits, 1 register seeded, 1 ends at logic (efault OR)


def test_port_regex_knob():
    out = run('puts [llength [sb_drivers blk {^o_other$}]]; puts [sb_drivers blk {^o_other$}]\n')
    assert out == ["1", "r9"]


def test_wired_into_seed_with_off_switch():
    assert 'if {[sb_env OT_STAGEBAL_DRIVER 1] eq "1"} {' in TCL
    assert "lappend rows $nm drv" in TCL
    i, j = TCL.index("lappend rows $nm drv"), TCL.index("set ::sb_grp [dict create]")
    assert i < j                                # drv rows come after the stations: a seeded station keeps its kind
