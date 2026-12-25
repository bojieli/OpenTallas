"""STAGE2-FREEZE 12-17 tests: the ECO route freezes every net it does not have to change (post_route_drv/eco_freeze_unrelated.tcl).
Pure parts run under plain tclsh (no database).  Every guard has a mutant: the checker run on the mutated source must report a failure,
so a guard that stopped guarding would turn these tests red.  The real-OpenROAD check is test_openroad_smoke (OT_FZ_OPENROAD_SMOKE=1)."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
RD = DP / "post_route_drv"
FZ = RD / "eco_freeze_unrelated.tcl"
ROUTE = RD / "hold_eco_internal_route.tcl"
sys.path.insert(0, str(DP))

needs_tcl = pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh unavailable")


def tcl(src, body):
    r = subprocess.run(["tclsh"], input=src + "\n" + body, text=True, capture_output=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def mutate(src, old, new):
    assert src.count(old) == 1, old
    return src.replace(old, new)


# ------------------------------------------------------------------------------------------------ partition (net selection)
def check_partition(src):
    """-> list of failures of ot_fz_partition on one table of cases"""
    bad = []
    body = r'''
set r [ot_fz_partition {a b c d e} {b x} {d}]
puts "S=[lsort [dict get $r selected]] F=[dict get $r frozen]"
set r [ot_fz_partition {a b} {} {}]
puts "S=[dict get $r selected] F=[dict get $r frozen]"
set r [ot_fz_partition {} {a} {}]
puts "S=[dict get $r selected] F=[dict get $r frozen]"
set r [ot_fz_partition {a b c} {a b c} {}]
puts "S=[lsort [dict get $r selected]] F=[dict get $r frozen]"
'''
    rc, out, err = tcl(src, body)
    want = ["S=b d x F=a c e", "S= F=a b", "S=a F=", "S=a b c F="]
    if rc != 0 or out.splitlines() != want:
        bad.append("partition table: rc %s out %r err %r" % (rc, out, err))
    return bad


@needs_tcl
def test_partition_freezes_exactly_the_unrelated_wired_nets():
    assert check_partition(FZ.read_text()) == []


@needs_tcl
def test_partition_mutants_go_red():
    src = FZ.read_text()
    # freezes nothing
    assert check_partition(mutate(src, "if {![dict exists $sel $n]} { lappend frozen $n }", "if {0} { lappend frozen $n }"))
    # freezes everything (also the selected nets: they could never be ripped)
    assert check_partition(mutate(src, "if {![dict exists $sel $n]} { lappend frozen $n }", "lappend frozen $n"))
    # a stale net (pin moved off) is frozen with a wire that no longer connects
    assert check_partition(mutate(src, "foreach n [concat $selected $stale]", "foreach n $selected"))


# ------------------------------------------------------------------------------------------------ wire type give-back
def check_subst(src):
    bad = []
    body = r'''
puts [ot_fz_subst_types {{newPath L1 FIXED} {addPoint 1 2} {newPathExt 5 9 FIXED} {newPathShort 3 L2 FIXED}} {ROUTED NOSHIELD ROUTED}]
puts [expr {[catch {ot_fz_subst_types {{newPath L1 FIXED}} {ROUTED ROUTED}}] ? "count-error" : "no-error"}]
puts [expr {[catch {ot_fz_subst_types {{newPath L1 FIXED} {newPath L1 FIXED}} {ROUTED}}] ? "count-error" : "no-error"}]
puts [expr {[catch {ot_fz_subst_types {{newPath L1 ROUTED}} {ROUTED}}] ? "type-error" : "no-error"}]
'''
    rc, out, err = tcl(src, body)
    want = ["{newPath L1 ROUTED} {addPoint 1 2} {newPathExt 5 9 NOSHIELD} {newPathShort 3 L2 ROUTED}", "count-error", "count-error", "type-error"]
    if rc != 0 or out.splitlines() != want:
        bad.append("subst table: rc %s out %r err %r" % (rc, out, err))
    return bad


@needs_tcl
def test_wire_types_are_given_back_in_path_order():
    assert check_subst(FZ.read_text()) == []


@needs_tcl
def test_subst_mutants_go_red():
    src = FZ.read_text()
    assert check_subst(mutate(src, "lset a $i [lindex $types $k]", "lset a $i FIXED"))                      # thaw that keeps FIXED
    assert check_subst(mutate(src, "if {$k != [llength $types]} {", "if {0} {"))                            # surplus types unnoticed
    # missing types unnoticed (the loop check and the final count check are two layers: both off = red, one off alone is still caught)
    assert check_subst(mutate(mutate(src, "if {$k >= [llength $types]} {", "if {0} {"), "if {$k != [llength $types]} {", "if {0} {"))
    assert check_subst(mutate(src, "if {$k >= [llength $types]} {", "if {0} {")) == []
    assert check_subst(mutate(src, "lset a $i [lindex $types $k]\n      incr k", "lset a $i [lindex $types 0]\n      incr k"))   # one type for all paths


# ------------------------------------------------------------------------------------------------ the route script wiring
def check_route_wiring(route, fz):
    """the order of the steps in hold_eco_internal_route.tcl and the fail-closed pieces of eco_freeze_unrelated.tcl; -> failures"""
    bad = []
    if 'set hei_fz [expr {[info exists ::env(OT_HEI_FREEZE_UNRELATED)] && $::env(OT_HEI_FREEZE_UNRELATED) eq "1"}]' not in route:
        bad.append("freeze is not opt-in on OT_HEI_FREEZE_UNRELATED=1")
    try:
        i_fz = route.index("ot_fz_freeze $selected")
        i_rip = route.index("odb::dbWire_destroy $wire")
        i_grt = route.index("ot_fz_after_grt $out")
        i_wr = route.index("write_db $out/hei_grt.odb")
        i_drt = route.index("ot_eco_detailed_route -output_drc $out/hei_drc.rpt -output_maze $out/hei_maze.log -verbose 1", i_wr)
        i_thaw = route.index("ot_fz_thaw", i_drt)
        i_final = route.index("write_db $out/hei_routed.odb", i_thaw)
    except ValueError as e:
        return bad + ["missing step: %s" % e]
    if not i_fz < i_rip:
        bad.append("freeze must run before the selected nets are ripped (the stale nets join the rip)")
    if not (i_grt < i_wr < i_drt < i_thaw < i_final):
        bad.append("order after_grt < checkpoint < detailed_route < thaw < final write")
    resume = route[route.index("if {$resume} {"):route.index("set fh [open $::env(OT_HEI_CELLS) r]")]
    if "ot_fz_load_state" not in resume or "ot_fz_thaw" not in resume or resume.index("ot_fz_thaw") < resume.index("ot_eco_detailed_route"):
        bad.append("the resume path must load the freeze state and thaw after its detail route")
    if "!$hei_fz && [file exists [file join [file dirname $input] fz_state.tsv]]" not in resume or "comes from a frozen route" not in resume:
        bad.append("a frozen checkpoint resumed without the switch must be refused (its FIXED wires would leak)")
    for needle, why in (
        ("[ot_fz_crc $raw] ne $::fz_crcF($nm)", "thaw must detect a frozen net the router changed"),
        ("ne $::fz_crc0($nm)} { lappend bad $nm }", "thaw must prove every net carries its input wire byte for byte"),
        ("unrelated wireless nets gained a wire", "an unrelated wireless net gaining a wire must fail"),
        ("frozen nets released to the router (cap", "the release cap must fail closed"),
        ("if {$gone} { lappend stale $nm; continue }", "a net whose wire names a pin that moved off must be ripped, not frozen"),
    ):
        if needle not in fz:
            bad.append(why)
    return bad


def test_route_wiring_is_complete():
    assert check_route_wiring(ROUTE.read_text(), FZ.read_text()) == []


def test_route_wiring_mutants_go_red():
    route, fz = ROUTE.read_text(), FZ.read_text()
    assert check_route_wiring(mutate(route, "ot_fz_freeze $selected", "list"), fz)                              # freezes nothing
    assert check_route_wiring(route.replace("ot_fz_thaw", "list"), fz)                                          # never thaws
    assert check_route_wiring(mutate(route, "if {$hei_fz} { ot_fz_after_grt $out }\n", ""), fz)                # no restore after GRT
    assert check_route_wiring(mutate(route, 'set hei_fz [expr {[info exists ::env(OT_HEI_FREEZE_UNRELATED)] && $::env(OT_HEI_FREEZE_UNRELATED) eq "1"}]', "set hei_fz 1"), fz)  # default on
    assert check_route_wiring(mutate(route, "!$hei_fz && [file exists", "0 && [file exists"), fz)                    # frozen checkpoint resumed unfrozen
    assert check_route_wiring(route, mutate(fz, "if {[ot_fz_crc $raw] ne $::fz_crcF($nm)} { lappend moved $nm; continue }", ""))
    assert check_route_wiring(route, mutate(fz, "if {$gone} { lappend stale $nm; continue }", ""))
    assert check_route_wiring(route, fz.replace("unrelated wireless nets gained a wire", "x"))
    assert check_route_wiring(route, fz.replace("frozen nets released to the router (cap", "x"))


# ------------------------------------------------------------------------------------------------ python side
def test_run_switch_default_on_and_off_by_name():
    """HEI-FREEZE-DEFAULT 12-24: the frozen route is the default; --no-freeze-unrelated / OT_HEI_FREEZE_UNRELATED=0 give the plain route"""
    import hold_eco_internal_run as R
    assert R.freeze_unrelated_on(False, {}) is True
    assert R.freeze_unrelated_on(True, {}) is True
    assert R.freeze_unrelated_on(False, {"OT_HEI_FREEZE_UNRELATED": "1"}) is True
    assert R.freeze_unrelated_on(False, {"OT_HEI_FREEZE_UNRELATED": "0"}) is False
    assert R.freeze_unrelated_on(False, {}, off=True) is False
    assert R.freeze_unrelated_on(True, {}, off=True) is False


def test_run_passes_the_switch_and_the_clock_lock_to_the_route_container():
    text = (DP / "hold_eco_internal_run.py").read_text()
    assert '"OT_HEI_FREEZE_UNRELATED=1"' in text and '"OT_HEI_CLK_FREEZE=/clk_freeze.tcl"' in text
    assert ":/clk_freeze.tcl:ro" in text and "--freeze-unrelated" in text


def test_stage2_close_option_reaches_the_eco_command(tmp_path, monkeypatch):
    import stage2_close as S2
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append([str(c) for c in cmd]) or 1)
    monkeypatch.setattr(S2, "HEI_FREEZE_UNRELATED", False)
    S2.eco_once("k", "b", "dp_x", "so", tmp_path / "o", 4, "plan")
    assert "--freeze-unrelated" not in seen[-1]
    monkeypatch.setattr(S2, "HEI_FREEZE_UNRELATED", True)
    S2.eco_once("k", "b", "dp_x", "so", tmp_path / "o", 4, "plan")
    assert "--freeze-unrelated" in seen[-1]
    assert "--hei-freeze-unrelated" in Path(S2.__file__).read_text()


# ------------------------------------------------------------------------------------------------ real OpenROAD (opt-in)
@pytest.mark.skipif(os.environ.get("OT_FZ_OPENROAD_SMOKE") != "1", reason="needs OpenROAD and a small routed database: see the PR text")
def test_openroad_smoke():
    """OT_FZ_SMOKE_DIR holds plain/ and frozen/ (fz_small.sh outputs: in.crc, out.crc, route.log).  frozen: only the ripped nets differ
    from the input; plain: the route changes unrelated nets (this is the defect)"""
    d = Path(os.environ["OT_FZ_SMOKE_DIR"])
    ripped = set(os.environ["OT_FZ_SMOKE_NETS"].split())

    def changed(m):
        a = dict(ln.split("\t", 1) for ln in (d / m / "in.crc").read_text().splitlines())
        b = dict(ln.split("\t", 1) for ln in (d / m / "out.crc").read_text().splitlines())
        return {k for k in a if a[k] != b.get(k)}
    ch = changed("frozen")
    assert ch <= ripped, sorted(ch - ripped)[:20]
    assert "OT_FZ thaw OK" in (d / "frozen" / "route.log").read_text()
    assert len(changed("plain") - ripped) > 0


def test_a_resume_of_an_unfrozen_checkpoint_continues_unfrozen_unless_the_freeze_was_asked_for(tmp_path, capsys):
    """M11-SVC-HI 12-24: with the new default a --resume-route-from of an unfrozen eco dir would stop on 'the checkpoint has no fz_state.tsv'"""
    import hold_eco_internal_run as R
    plain, frozen = tmp_path / "plain", tmp_path / "frozen"
    plain.mkdir()
    frozen.mkdir()
    (frozen / "fz_state.tsv").write_text("x\n")
    assert R.freeze_for_run(False, False, None, {}) is True                          # no resume
    assert R.freeze_for_run(False, False, plain, {}) is False                        # unfrozen checkpoint, default only
    assert "OT_HEI_FREEZE default off" in capsys.readouterr().out
    assert R.freeze_for_run(False, False, frozen, {}) is True                        # a frozen checkpoint resumes frozen
    assert R.freeze_for_run(True, False, plain, {}) is True                          # asked for: the route fails loudly, as before
    assert R.freeze_for_run(False, False, plain, {"OT_HEI_FREEZE_UNRELATED": "1"}) is True
    assert R.freeze_for_run(False, True, plain, {}) is False and R.freeze_for_run(False, True, frozen, {}) is False


def test_main_decides_the_freeze_with_the_checkpoint_of_the_resume():
    src = (DP / "hold_eco_internal_run.py").read_text()
    assert "freeze, fz_env = route_freeze_env(rt, a.freeze_unrelated, a.no_freeze_unrelated, grt_checkpoint(previous) if previous is not None else None)" in src
    assert "env += fz_env" in src
    assert src.count("freeze_unrelated_on(a.freeze_unrelated") == 0                        # no second, checkpoint-blind decision


def test_no_freeze_unrelated_reaches_the_route_environment(tmp_path):
    """PR-REVIEW-4 #1106: main()'s mutant dropping off= was green.  The env main() hands the route container comes from route_freeze_env:
    default / --freeze-unrelated -> OT_HEI_FREEZE_UNRELATED=1 and the clock lock; --no-freeze-unrelated or OT_HEI_FREEZE_UNRELATED=0 -> nothing"""
    import hold_eco_internal_run as R
    on, env = R.route_freeze_env(tmp_path, False, False, None, {})
    assert on and "OT_HEI_FREEZE_UNRELATED=1" in env and any(e.startswith("OT_HEI_CLK_FREEZE=") for e in env)
    assert str(tmp_path / "tools/die_plan/clk_freeze.tcl") in " ".join(env)
    assert R.route_freeze_env(tmp_path, True, False, None, {})[0] is True
    for flag, off, envvar in ((False, True, {}), (True, True, {}), (False, False, {"OT_HEI_FREEZE_UNRELATED": "0"})):
        on, env = R.route_freeze_env(tmp_path, flag, off, None, envvar)
        assert on is False and env == [], (flag, off, envvar)


def test_main_passes_the_no_freeze_flag_of_the_command_line_to_it():
    """the run's real argument parser: --no-freeze-unrelated lands in a.no_freeze_unrelated, which main() hands to route_freeze_env (source-pinned above)"""
    import hold_eco_internal_run as R
    src = (DP / "hold_eco_internal_run.py").read_text()
    assert 'ap.add_argument("--no-freeze-unrelated", action="store_true"' in src and "a.no_freeze_unrelated" in src
    assert R.route_freeze_env.__code__.co_varnames[:4] == ("rt", "flag", "off", "checkpoint")


def test_freeze_why_names_every_unfrozen_case_for_the_result_json(tmp_path):
    import hold_eco_internal_run as R
    ck = tmp_path / "ck"; ck.mkdir()
    assert R.freeze_why(False, False, None, {}) == "on"
    assert R.freeze_why(False, True, None, {}) == "off: --no-freeze-unrelated"
    assert R.freeze_why(False, False, None, {"OT_HEI_FREEZE_UNRELATED": "0"}) == "off: OT_HEI_FREEZE_UNRELATED=0"
    assert R.freeze_why(False, False, ck, {}) == "off: resumed checkpoint without fz_state"
    (ck / "fz_state.tsv").write_text("x")
    assert R.freeze_why(False, False, ck, {}) == "on"
    src = (DP / "hold_eco_internal_run.py").read_text()
    assert 'res["limits"]["freeze_unrelated"] = bool(freeze)' in src and 'res["limits"]["freeze_reason"] = freeze_why(' in src
