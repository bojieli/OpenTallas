"""C-STAGEBAL-STALE-CHAIN: stage_balance.tcl takes apart the pre-balance 1-load chain of a moved flop (tclsh mock odb)."""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = (HERE / "stage_balance.tcl").read_text()
PROCS = TCL[TCL.index("proc sb_env "):TCL.index("proc sb_um ")] + TCL[TCL.index("proc sb_nload "):TCL.index("# -> {kind x y eref slack fanout}")] \
    + TCL[TCL.index("proc sb_chain_cell "):TCL.index("proc stage_balance_run ")]
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")

# moved flop f0: QN -> BUF b0 -> BUF b1 -> INV v0 -> BUF b2 -> macro pin m_i (n4 also ends there); f1: QN -> HB pad h0 -> load
MOCK = r"""
set ::sb_depth 64
set ::sb_grp [dict create f0 1 f1 1]
set ::log {}
proc mknet {n args} { set ::net($n) $args; proc $n {m} "switch -- \$m { getITerms { return \$::net($n) } getBTerms { return {} } isDoNotTouch { return 0 } getName { return $n } }" }
proc mkit {it inst mt dir net} {
  set ::at($it) $net
  proc $it {m args} "switch -- \$m {
    getInst { return $inst } getMTerm { return ${it}_mt } getNet { return \$::at($it) }
    isOutputSignal { return [expr {$dir eq {out}}] } isInputSignal { return [expr {$dir eq {in}}] }
    disconnect { set o \$::at($it); set ::net(\$o) \[lsearch -all -inline -not -exact \$::net(\$o) $it\] }
    connect { set n \[lindex \$args 0\]; set ::at($it) \$n; lappend ::net(\$n) $it } }"
  proc ${it}_mt {m} "return $mt"
}
proc mkinst {i master its {status PLACED}} {
  proc $i {m args} "switch -- \$m { getPlacementStatus { return $status } getITerms { return {$its} } getMaster { return ${i}_m } getName { return $i } isDoNotTouch { return 0 }
    getBBox { return ${i}_b } setPlacementStatus { } setLocation { lappend ::log $i \$args } }"
  proc ${i}_m {m} "return $master"
  proc ${i}_b {m} { switch -- $m { xMax { return 100 } yMin { return 7 } } }
}
namespace eval odb { proc dbInst_destroy {i} { lappend ::log destroy $i; foreach t [$i getITerms] { set o $::at($t); if {[info exists ::net($o)]} { set ::net($o) [lsearch -all -inline -not -exact $::net($o) $t] } } }; proc dbNet_destroy {n} { unset ::net($n) } }
mknet n0 q0 b0a; mknet n1 b0y b1a; mknet n2 b1y v0a; mknet n3 v0y b2a; mknet n4 b2y mp
mkit q0 f0 QN out n0; mkit b0a b0 A in n0; mkit b0y b0 Y out n1; mkit b1a b1 A in n1; mkit b1y b1 Y out n2
mkit v0a v0 A in n2; mkit v0y v0 Y out n3; mkit b2a b2 A in n3; mkit b2y b2 Y out n4; mkit mp m0 tap in n4
mkinst f0 DFFHQNx1 q0; mkinst b0 BUFx6f {b0a b0y}; mkinst b1 BUFx2 {b1a b1y}; mkinst v0 INVx1 {v0a v0y}; mkinst b2 BUFx6f {b2a b2y}; mkinst m0 tile mp
mknet h0n q1 h0a; mknet h1n h0y lp
mkit q1 f1 QN out h0n; mkit h0a h0 A in h0n; mkit h0y h0 Y out h1n; mkit lp l0 D in h1n
mkinst f1 DFFHQNx1 q1; mkinst h0 HB4xp67 {h0a h0y}; mkinst l0 DFFHQNx1 lp
"""


def run(body):
    r = subprocess.run(["tclsh"], input=MOCK + PROCS + body, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip().splitlines()


def test_buffers_removed_inverter_reseated_polarity_kept():
    out = run('puts [sb_unchain f0]; puts $::at(v0a); puts $::at(mp); puts $::net(n3); puts $::log\n')
    assert out[0] == "3 1"
    assert out[1] == "n0"            # the inverter is now driven straight by the flop
    assert out[2] == "n3"            # the macro pin is on the inverter output
    assert out[3] == "v0y mp"
    assert out[4] == "destroy b0 destroy b1 v0 {100 7} destroy b2"


def test_hold_pad_ends_the_chain():
    assert run('puts [sb_unchain f1]; puts $::net(h1n)\n') == ["0 0", "h0y lp"]


@pytest.mark.parametrize("status", ["FIRM", "LOCKED"])
def test_firm_inverter_is_a_held_seat(status):
    # C-STAGEBAL-FIRM-RESEAT: the chain stops at a FIRM / LOCKED cell; it is neither moved nor bypassed
    out = run(f'mkinst v0 INVx1 {{v0a v0y}} {status}\nputs [sb_unchain f0]; puts $::at(v0a); puts $::log\n')
    assert out[0] == "2 0"
    assert out[1] == "n0"
    assert out[2] == "destroy b0 destroy b1"


# C-STAGEBAL-STALE-TREE: f2: Q -> INV v2 -> {BUF place1 -> (BUF wire2 -> load, load), macro}; keep buffer u_keep stays
TREE = r"""
mknet t0 q2 v2a; mknet t1 v2y p1a mp2 ka; mknet t2 p1y w2a l1; mknet t3 w2y l2; mknet t4 ky l3
mkit q2 f2 QN out t0; mkit v2a v2 A in t0; mkit v2y v2 Y out t1; mkit p1a place1 A in t1; mkit p1y place1 Y out t2
mkit mp2 m2 tap in t1; mkit ka u_keep A in t1; mkit ky u_keep Y out t4; mkit l3 l3i D in t4
mkit w2a wire2 A in t2; mkit w2y wire2 Y out t3; mkit l1 l1i D in t2; mkit l2 l2i D in t3
mkinst f2 DFFHQNx1 q2; mkinst v2 INVx3 {v2a v2y}; mkinst place1 BUFx6f {p1a p1y}; mkinst wire2 BUFx12f {w2a w2y}; mkinst u_keep BUFx2 {ka ky}
mkinst m2 tile mp2; mkinst l1i DFFHQNx1 l1; mkinst l2i DFFHQNx1 l2; mkinst l3i DFFHQNx1 l3
"""


def test_fanout_tree_below_a_moved_flop_is_removed():
    out = run(TREE + 'puts [sb_untree f2]; puts [lsort $::net(t1)]; puts $::at(l1); puts $::at(l2); puts $::at(l3)\n')
    assert out[0] == "2"
    assert out[1] == "ka l1 l2 mp2 v2y"     # both resizer buffers gone, every sink on the inverter output; the RTL buffer stays
    assert out[2:] == ["t1", "t1", "t4"]


def test_move_mode_calls_it_with_off_switch():
    assert 'if {[sb_env OT_STAGEBAL_UNCHAIN_TREE 0] eq "1"} {' in TCL
    assert 'if {[sb_env OT_STAGEBAL_UNCHAIN 1] eq "1"} {' in TCL
    assert "lassign [sb_unchain $far] ub ui" in TCL
