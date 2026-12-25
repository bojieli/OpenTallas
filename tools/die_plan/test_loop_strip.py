"""KVT-LOOPSTRIP: loop_strip.tcl (stranded repeater loops on failing paths), dly_spread.tcl ds_split (fixed-repeater anchor) and
the kit hooks (tclsh mock odb).   python3 -m pytest -q tools/die_plan/test_loop_strip.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = (HERE / "loop_strip.tcl").read_text()
DLY = (HERE / "dly_spread.tcl").read_text()
SPLIT = DLY[DLY.index("proc ds_split {bs a b back}"):DLY.index("# place the rows of ds_split")]
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")


def run(body, procs=TCL):
    r = subprocess.run(["tclsh"], input=procs + "\n" + body, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip().splitlines()


@pytest.mark.parametrize("name,ok", [("wire329752", 1), ("u_bound.u_fl_x_i/wire299953", 1), ("place237847", 1), ("load_slew258152", 1),
                                     ("fanout258151", 1), ("rebuffer12", 1), ("hold123", 0), ("u_hdly_3", 0), ("u_bound.u_hdly_p/wire7", 0),
                                     ("clkbuf_4_0__f_clk", 0), ("_56289_", 0), ("u_bound.u_keep_buf", 0), ("wire_bank", 0)])
def test_only_resizer_repeaters_are_candidates(name, ok):
    assert run(f"puts [ls_rsz_name {{{name}}}]") == [str(ok)]


def _inst(master="BUFx2", status="PLACED", dnt=0, sig="SIGNAL", ndnt=0, name="wire1"):
    return f"""proc n {{m}} {{ switch -- $m {{ getSigType {{ return {sig} }} isSpecial {{ return 0 }} isDoNotTouch {{ return {ndnt} }} }} }}
proc it {{m}} {{ return n }}
proc i {{m}} {{ switch -- $m {{ getName {{ return {name} }} getMaster {{ return mm }} getPlacementStatus {{ return {status} }} isDoNotTouch {{ return {dnt} }} getITerms {{ return it }} }} }}
proc mm {{m}} {{ return {master} }}
puts [ls_strippable i]"""


@pytest.mark.parametrize("kw,ok", [({}, 1), ({"status": "FIRM"}, 0), ({"status": "LOCKED"}, 0), ({"dnt": 1}, 0), ({"ndnt": 1}, 0),
                                   ({"sig": "CLOCK"}, 0), ({"master": "HB4xp67"}, 0), ({"master": "INVx2"}, 0), ({"name": "hold7"}, 0)])
def test_strippable_excludes_clock_hold_dont_touch_and_seated(kw, ok):
    assert run(_inst(**kw)) == [str(ok)]


# latch (676,996) -> six repeaters down to y 656 and back -> flop 2 um away (the kv3_pve u_fl_pd2 case)
LOOP = "{679 996 0 L} {680 946 1 b1} {680 946 1 b1} {682 832 1 b2} {658 758 1 b3} {632 657 1 b4} {626 736 1 b5} {650 862 1 b6} {677 995 0 F}"


def test_run_over_the_excess_is_a_loop():
    out = run(f"foreach r [ls_runs {{{LOOP}}} 200] {{ puts [lindex $r 3]; puts [expr {{[lindex $r 2] > 600}}] }}")
    assert out == ["b1 b2 b3 b4 b5 b6", "1"]


def test_straight_chain_and_small_detour_are_kept():
    pts = "{0 0 0 A} {200 0 1 b1} {400 80 1 b2} {600 0 0 B} {600 0 0 B2} {700 90 1 b3} {800 0 0 C}"
    assert run(f"puts [llength [ls_runs {{{pts}}} 200]]") == ["0"]


def test_logic_gate_ends_a_run():
    # the excursion goes through a non-repeater pin (a real gate placed away): not a repeater loop
    pts = "{0 0 0 A} {250 0 1 b1} {500 0 0 G} {250 0 1 b2} {10 0 0 B}"
    assert run(f"puts [llength [ls_runs {{{pts}}} 200]]") == ["0"]


def test_macro_detour_is_kept_only_when_both_l_routes_cross():
    wall = "{{100 -500 300 500}}"
    assert run(f"puts [ls_macro_detour {{0 0}} {{400 10}} {wall} 100]") == ["1"]          # both L routes cross 200 um
    assert run(f"puts [ls_macro_detour {{0 0}} {{400 10}} {wall} 0]") == ["0"]            # guard off
    block = "{{100 -20 300 20}}"
    assert run(f"puts [ls_macro_detour {{0 0}} {{400 100}} {block} 100]") == ["0"]        # the VH route is clear
    assert run(f"puts [ls_macro_detour {{679 996}} {{677 995}} {wall} 100]") == ["0"]


REMOVE = r"""
set ::calls {}; set ::n 5
proc get_cells {q l} { set e [lindex $l 0]; return [expr {$e in {b1 b2 {u/b\[3\]}} ? [list $e] : {}}] }
proc blk {m} { return [lrange {a b c d e f g} 1 $::n] }
"""


def test_remove_never_calls_remove_buffers_with_an_empty_list():
    out = run(REMOVE + "proc remove_buffers {args} { lappend ::calls $args }\nputs [ls_remove blk {zz yy}]\nputs [llength $::calls]")
    assert out == ["0", "0"]


def test_remove_passes_one_resolved_name_per_argument():
    out = run(REMOVE + "proc remove_buffers {args} { lappend ::calls $args; set ::n 2 }\nputs [ls_remove blk {b1 zz b2 u/b[3]}]\nputs [llength [lindex $::calls 0]]")
    assert out == ["3", "3"]


def test_remove_more_than_named_is_an_error():
    out = run(REMOVE + "proc remove_buffers {args} { set ::n 0 }\nputs [catch {ls_remove blk {b1}} e]\nputs $e")
    assert out[0] == "1" and "instances removed" in out[1]


def test_env_switch_off():
    out = run("set ::env(OT_LOOP_STRIP) 0\nputs [ot_loop_strip t]")
    assert out == ["OT_LOOP_STRIP t: off (OT_LOOP_STRIP=0)", "0"]


# a trial that makes an endpoint or the design worse is undone; the database ECO is committed only for a clean trial
APPLY = r"""
namespace eval odb { proc dbDatabase_beginEco {b} { lappend ::log begin }; proc dbDatabase_undoEco {b} { lappend ::log undo }
  proc dbDatabase_endEco {b} { lappend ::log commit } }
proc estimate_parasitics {args} {}
set ::log {}
proc ls_metrics {} { return $::base }
proc ls_trial {blk runs tol} { odb::dbDatabase_beginEco $blk; lappend ::log [llength $runs]; return [eval $::trial] }
set ::base {-100 -5000 -5}
set runs {{{a} {} {}} {{b} {} {}} {{c} {} {}}}
"""


def test_offender_is_given_back_and_the_rest_committed():
    body = APPLY + """set ::trial {expr {[llength $runs] == 3 ? [list 9 3 {-90 -4000 -5} {1}] : [list 6 2 {-80 -3000 -5} {}]}}
puts [ls_apply blk $runs 1]\nputs $::log"""
    out = run(body)
    assert out[-2] == "6 2 1 2" and out[-1] == "begin 3 undo begin 2 commit"


@pytest.mark.parametrize("after", ["{-3108 -4000 -5}", "{-100 -6000 -5}", "{-90 -4000 -202}"])
def test_worse_design_without_an_offender_changes_nothing(after):
    out = run(APPLY + f"set ::trial {{list 9 3 {after} {{}}}}\nputs [ls_apply blk $runs 1]\nputs $::log")
    assert out[-2] == "0 0 3 1" and out[-1] == "begin 3 undo"


def test_hold_is_judged_only_when_asked_and_a_failed_trial_is_undone():
    assert run("puts [ls_not_worse {-100 -5000 20} {-90 -4000 -30} 0 1]\nputs [ls_not_worse {-100 -5000 20} {-90 -4000 -30} 1 1]") == ["1", "0"]
    out = run(APPLY + "set ::trial {error boom}\nputs [ls_apply blk $runs 0]\nputs $::log")
    assert out[-2] == "0 0 3 1" and out[-1] == "begin 3 undo"


def test_offenders_are_runs_with_a_worse_endpoint():
    out = run("set r {{{a} {} {e1 -50}} {{b} {} {e2 -60 e3 -45}} {{c} {} {e4 -70}}}\n"
              "puts [ls_offenders $r {e1 -50.5 e3 -90} 1]")
    assert out == ["1"]


# ds_split: bs rows {depth inst}; "fix*" instances cannot move
MOCK = "proc ds_movable {i} { return [expr {![string match fix* $i]}] }\nproc ds_ctr {b} { return $b }\n" \
    "foreach {i c} {fixL {0 0} m1 {9 9} m2 {9 9} m3 {9 9}} { proc $i {m} [list return $c] }\n"


def test_split_empty_when_every_repeater_moves():
    assert run(MOCK + "puts [llength [ds_split {{0 m1} {1 m2}} {0 0} {100 0} 0]]", SPLIT) == ["0"]


def test_split_forward_anchors_at_fixed_latch():
    # source (0,500) -> fixed latch -> m1 -> m2 -> head: m1 / m2 sit between the latch and the head, not on source -> head
    out = run(MOCK + "foreach r [ds_split {{0 fixL} {1 m1} {2 m2}} {0 500} {90 0} 0] { puts $r }", SPLIT)
    assert out == ["m1 {0 0} {90 0} 0.3333333333333333", "m2 {0 0} {90 0} 0.6666666666666666"]


def test_split_backward_depth_counts_from_the_head():
    # backwards: depth 0 is next to b (the head); fixed latch at depth 1, m1 (depth 0) goes latch -> head, m2 source -> latch
    out = run(MOCK + "foreach r [ds_split {{0 m1} {1 fixL} {2 m2}} {0 500} {90 0} 1] { puts $r }", SPLIT)
    assert out == ["m1 {0 0} {90 0} 0.5", "m2 {0 500} {0 0} 0.5"]


SEGR = DLY[DLY.index("proc ds_seg_route {a b}"):DLY.index("# place the rows of ds_split")]
SEGMOCK = r"""
set ds_jump 100; set ds_dbu 1
proc ds_md {a b} { return [expr {abs([lindex $a 0]-[lindex $b 0]) + abs([lindex $a 1]-[lindex $b 1])}] }
proc ds_plen {p} { set l 0; for {set k 1} {$k < [llength $p]} {incr k} { set l [expr {$l + [ds_md [lindex $p [expr {$k-1}]] [lindex $p $k]]}] }; return $l }
proc ds_route {a b} { return [list $a {0 -150} {5 -150} $b] }
"""


def test_segment_route_prefers_a_clear_l_and_refuses_a_detour():
    clear = run(SEGMOCK + "proc ds_pok {p} { return 1 }\nputs [ds_seg_route {0 0} {5 160}]", SEGR)
    assert clear == ["{0 0} {5 0} {5 160}"]
    blocked = run(SEGMOCK + "proc ds_pok {p} { return 0 }\nputs [llength [ds_seg_route {0 0} {5 160}]]", SEGR)
    assert blocked == ["0"]          # the only route is 300 um over the direct distance: keep the GPL site


def test_split_used_by_both_placement_forms():
    assert "set sp [ds_split $bs $a $b [expr {$j == 0}]]" in DLY
    assert "set sp [ds_split $bs [lindex $P $j] [lindex $P [expr {$j+1}]] [expr {$j == 0}]]" in DLY


def test_hooks_cts_and_preplace():
    tt = (HERE / "tt_setup_repair.tcl").read_text()
    assert "set ot_ls [ot_loop_strip cts]" in tt and "$ot_tt_design || $ot_ls ||" in tt
    assert tt.index('lassign [ot_tt_wns before] w0 t0') < tt.index("ot_loop_strip cts") < tt.index("if {$w0 < $mg")
    gen = (HERE / "gen_phys.py").read_text()
    assert "install_loop_strip(kd, P.name)" in gen


def _gen(tmp_path):
    import sys
    sys.path.insert(0, str(HERE))
    import gen_phys
    (tmp_path / "face_flops_release.tcl").write_text("source /work/dly_spread.tcl\n")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = t\n")
    return gen_phys


@pytest.mark.parametrize("die,env,on", [("qwen_kvsys", None, True), ("qwen_kvsys", "0", False), ("s81", None, True), ("s81", "0", False), ("s81", "1", True), ("qwen_kvsys", "1", True), ("hbm", None, False), ("hbm", "1", True)])
def test_default_die_and_env_switch(tmp_path, monkeypatch, die, env, on):
    monkeypatch.delenv("OT_LOOP_STRIP", raising=False)
    if env is not None:
        monkeypatch.setenv("OT_LOOP_STRIP", env)
    _gen(tmp_path).install_loop_strip(tmp_path, die)
    assert (tmp_path / "loop_strip.tcl").is_file() == on
    assert ("ot_loop_strip preplace" in (tmp_path / "face_flops_release.tcl").read_text()) == on
    assert ("OT_STAGEBAL_UNCHAIN_TREE = 1" in (tmp_path / "config.mk").read_text()) == (die in ("qwen_kvsys", "s81"))


def test_install_appends_last_and_once(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_LOOP_STRIP", raising=False)
    gen_phys = _gen(tmp_path)
    gen_phys.install_loop_strip(tmp_path, "qwen_kvsys")
    gen_phys.install_loop_strip(tmp_path, "qwen_kvsys")
    text = (tmp_path / "face_flops_release.tcl").read_text()
    assert text.count("ot_loop_strip preplace") == 1 and text.rstrip().endswith("ot_loop_strip preplace")
    assert (tmp_path / "loop_strip.tcl").read_text() == TCL


# mock block: seated inverters a (FIRM) and b (LOCKED), movable c, hard block r; repair_design gives a a wider, b a narrower and c a wider master
SEAT = """
proc estimate_parasitics args {}
foreach {m} {INVx8 CKINVDCx20 INVx1 RAM} { proc $m {op} "switch -- \\$op { getName { return $m } isBlock { return \\[string equal $m RAM\\] } }" }
array set M {a INVx8 b INVx8 c INVx8 r RAM}; array set S {a FIRM b LOCKED c PLACED r FIRM}; array set X {a 0 b 810 c 1620 r 9000}
foreach k {a b c r} { proc $k {op {v {}}} "global M S X SWAPOK; switch -- \\$op { getName { return $k } getMaster { return \\$M($k) } getPlacementStatus { return \\$S($k) } getLocation { return \\"\\$X($k) 0\\" } getOrient { return R0 } getITerms { return {${k}_in ${k}_out} } swapMaster { if {!\\$SWAPOK} { return 0 }; set M($k) \\$v; return 1 } }" }
foreach k {a b c r} { proc ${k}_in {op} "switch -- \\$op { isOutputSignal { return 0 } getNet { return net } }"; proc ${k}_out {op} "switch -- \\$op { isOutputSignal { return 1 } getNet { return net_$k } }"; proc net_$k {op} "return n_$k" }
proc net {op args} { switch -- $op { getSigType { return SIGNAL } getId { return 1 } default { return 0 } } }
proc end {op} { return net }
proc blk {op} { return [expr {$op eq "getInsts" ? {a b c r} : {}}] }
proc repair_design args { global M; set M(a) CKINVDCx20; set M(b) INVx1; set M(c) CKINVDCx20 }
proc report_check_types args { puts "CHECK $args" }
"""


def test_seated_cells_go_back_to_their_master_and_a_movable_one_does_not():
    out = run(SEAT + "set SWAPOK 1; set s [ls_seated blk]; puts [ls_repair blk end]; puts \"$M(a) $M(b) $M(c)\"; ls_reseat_report preplace $::ls_back; ls_seat_check preplace $s")
    assert out == ["1", "INVx8 INVx8 CKINVDCx20", "OT_LOOP_STRIP preplace: 2 seated cells keep their size against the repair's wish",
                   "OT_LOOP_STRIP_SEATED a INVx8 (wanted CKINVDCx20)", "CHECK -violators -max_slew -max_capacitance -net n_a",
                   "OT_LOOP_STRIP_SEATED b INVx8 (wanted INVx1)", "CHECK -violators -max_slew -max_capacitance -net n_b",
                   "OT_LOOP_STRIP preplace: 2 seated cells unchanged (master, position, orientation)"]


def test_a_seated_cell_that_cannot_go_back_fails_the_repair():
    assert run(SEAT + "set SWAPOK 0; puts [catch {ls_repair blk end} e]; puts [string match {*seated cell a cannot go back from CKINVDCx20 to INVx8*} $e]") == ["1", "1"]


@pytest.mark.parametrize("change", ["set M(a) CKINVDCx20", "set M(b) INVx1", "set X(b) 864"])
def test_the_end_check_stops_on_a_changed_seated_cell(change):
    assert run(SEAT + f"set s [ls_seated blk]; {change}; puts [catch {{ls_seat_check cts $s}} e]; puts [string match {{*1 seated cells changed*}} $e]") == ["1", "1"]


def test_the_end_check_ignores_movable_cells_and_blocks():
    assert run(SEAT + "set s [ls_seated blk]; set M(c) INVx1; set X(c) 0; set X(r) 0; puts [catch {ls_seat_check cts $s}]")[-1] == "0"


def test_ot_loop_strip_ends_with_the_check():
    body = TCL[TCL.index("proc ot_loop_strip {tag}"):]
    assert body.index("set seated [ls_seated $blk]") < body.index("[ls_apply $blk $runs 1]") < body.index("ls_seat_check $tag $seated")
