"""M1/V1 route hook: the kit check warns before the date, refuses after it, and accepts each way of sourcing the rules."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys
import kit_contract as KC
import m1v1_wire

AFTER = KC.M1V1_REFUSE_AT + 1


def kit(tmp_path, config, post="puts grt_post\n"):
    (tmp_path / "config.mk").write_text(config)
    (tmp_path / "grt_post.tcl").write_text(post)
    return tmp_path


CFG = "export DESIGN_NAME = x\nexport POST_GLOBAL_ROUTE_TCL = /work/grt_post.tcl\n"


def test_missing_hook_warns_then_refuses(tmp_path):
    kd = kit(tmp_path, CFG)
    assert KC.m1v1_route_hook(kd, now=0)[0] == []
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]
    assert "m1v1_route_hook" in KC.TOOL_FAIL_CHECKS and "m1v1_route_hook" in KC.CHECKS


def test_commented_source_does_not_count(tmp_path):
    kd = kit(tmp_path, CFG, "# source /work/m1v1_route_rules.tcl\n")
    (kd / "m1v1_route_rules.tcl").write_text("# M1V1-RULES\n")
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]


def test_generator_install_passes_and_is_idempotent(tmp_path):
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    gen_phys.m1v1_route_install(kd)
    assert (kd / "grt_post.tcl").read_text().count("source /work/m1v1_route_rules.tcl") == 1
    assert (kd / "config.mk").read_text().count("export PRE_DETAIL_ROUTE_TCL = /work/m1v1_route_rules.tcl") == 1
    assert KC.m1v1_route_hook(kd, now=AFTER) == ([], dict(applies=True))


def test_pre_detail_route_form_passes(tmp_path):
    kd = kit(tmp_path, "export PRE_DETAIL_ROUTE_TCL = /work/m1v1_route_rules.tcl\n")
    (kd / "m1v1_route_rules.tcl").write_text((Path(__file__).with_name("m1v1_route_rules.tcl")).read_text())
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_routed_kit_is_not_judged(tmp_path):
    kd = kit(tmp_path, CFG)
    done = kd / "run/results/asap7/x/base"
    done.mkdir(parents=True)
    (done / "5_2_route.odb").write_bytes(b"")
    assert KC.m1v1_route_hook(kd, now=AFTER) == ([], dict(applies=False))


def resumed(kd, log=""):
    for sub, name, text in (("results", "5_1_grt.odb", ""), ("logs", "5_1_grt.log", log)):
        d = kd / "run" / sub / "asap7/x/base"
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(text)


def test_resume_from_grt_needs_the_pre_detail_form(tmp_path):
    kd = kit(tmp_path, CFG, "source /work/m1v1_route_rules.tcl\n")    # wired at global route only (the older form)
    (kd / "m1v1_route_rules.tcl").write_text("# M1V1-RULES\n")
    resumed(kd)
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]
    m1v1_wire.install(kd)
    assert "export PRE_DETAIL_ROUTE_TCL = /work/m1v1_route_rules.tcl" in (kd / "config.mk").read_text()
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_global_route_hook_alone_does_not_count(tmp_path):
    kd = kit(tmp_path, CFG, "source /work/m1v1_route_rules.tcl\n")
    (kd / "m1v1_route_rules.tcl").write_text("# M1V1-RULES\n")
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]                        # before global route
    resumed(kd, "M1V1-RULES V1 spacing 27\n")                         # the log says loaded; the db may be an older one (t295)
    assert KC.m1v1_route_hook(kd, now=AFTER)[0]


def test_edge_obs_override_keeps_the_rules_at_detail_route(tmp_path, monkeypatch):
    import types
    import macro_edge_rules as ME
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    monkeypatch.setattr(ME, "macro_geometry", lambda *a: [])
    ME.cmd_edge_obs(types.SimpleNamespace(def_="x", lef=[], depth_um=1, gap_um=1, add=str(kd / "add.tcl"), del_=str(kd / "del.tcl"),
                                          config_mk=str(kd / "config.mk"), kit_add="/work/add.tcl", kit_del="/work/del.tcl"))
    assert "export PRE_DETAIL_ROUTE_TCL = /work/add.tcl" in (kd / "config.mk").read_text()
    assert (kd / "add.tcl").read_text().startswith("source /work/m1v1_route_rules.tcl\n")
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def run_check(kd, run_log, route_log):
    d = kd / "run/logs/asap7/x/base"
    d.mkdir(parents=True, exist_ok=True)
    (d / "5_2_route.log").write_text(route_log)
    (kd / "run_route.log").write_text(run_log)
    (kd / "FAIL_route").unlink(missing_ok=True)
    text = gen_phys.RUN_KIT
    fn = text[text.index("m1v1_check() {"):text.index('if [ $rc = 0 ]; then m1v1_check')]
    return subprocess.run(["bash", "-c", fn + 'm1v1_check "$1" "$1/run_route.log"', "x", str(kd)], capture_output=True, text=True).returncode


def test_run_fails_when_detail_route_ran_without_the_spacing(tmp_path):
    ran = "Running detail_route.tcl, stage 5_2_route\n"
    good = "M1V1-RULES M1 spacing 25 (3 rule(s) changed) v54 2\nM1V1-RULES V1 spacing 27 (2 rule(s) changed) v54 1\n"
    assert run_check(tmp_path, ran, good) == 0 and not (tmp_path / "FAIL_route").exists()
    assert run_check(tmp_path, ran, "[INFO DRT-0194] Start detail routing.\n") == 1          # control: the t295 log
    assert "M1V1-CHECK" in (tmp_path / "FAIL_route").read_text()
    assert run_check(tmp_path, ran, good.replace("spacing 27", "spacing 18")) == 1
    assert run_check(tmp_path, "no route here\n", "") == 0                                     # this run did not route
    (tmp_path / "m1v1_route_rules.tcl").write_text("set ::m1v1_nm {M1 0 V1 27}\n")
    assert run_check(tmp_path, ran, good.replace("spacing 25", "spacing 18")) == 0
    assert run_check(tmp_path, ran, good) == 1


def test_grt_form_of_a_kit_wired_by_m1v1_wire_passes(tmp_path):
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    resumed(kd)
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_wire_uses_an_existing_pre_detail_hook_on_a_resumed_kit(tmp_path):
    kd = kit(tmp_path, CFG + "export PRE_DETAIL_ROUTE_TCL = /work/pre.tcl\n")
    (kd / "pre.tcl").write_text("puts pre\n")
    resumed(kd)
    before = (kd / "config.mk").read_text()
    m1v1_wire.install(kd)
    assert (kd / "config.mk").read_text() == before
    assert KC.m1v1_route_hook(kd, now=AFTER)[0] == []


def test_fallback_needs_a_drt1231_log_and_passes_the_check(tmp_path):
    kd = kit(tmp_path, CFG)
    (kd / "bad.log").write_text("nothing\n")
    with pytest.raises(SystemExit):
        m1v1_wire.fallback(kd, kd / "bad.log", 20, 27)
    (kd / "drt.log").write_text("[ERROR DRT-1231] Pin x/CLK does not have access point\n")
    with pytest.raises(SystemExit):
        m1v1_wire.fallback(kd, kd / "drt.log", 25, 27)
    m1v1_wire.fallback(kd, kd / "drt.log", 20, 27)
    assert (kd / "m1v1_route_rules.tcl").read_text().startswith("set ::m1v1_nm {M1 20 V1 27}\n")
    assert json.loads((kd / "m1v1_fallback.json").read_text())["reason"] == "DRT-1231"
    errors, info = KC.m1v1_route_hook(kd, now=AFTER)
    assert errors == [] and info["fallback"]["m1_nm"] == 20 and "fallback" in info["warning"]
    m1v1_wire.install(kd)
    assert not (kd / "m1v1_fallback.json").exists()
    assert "::m1v1_nm {" not in (kd / "m1v1_route_rules.tcl").read_text().split("\n")[0]


STUB = """
namespace eval ord {proc get_db_tech {} {return tech}}
proc tech {cmd args} { if {$cmd eq "getDbUnitsPerMicron"} {return 1000}; return L_[lindex $args 0] }
foreach L {M1 V1} {
  set ::sp($L) %d; set ::v54($L) %d
  proc L_$L {cmd args} [string map [list @ $L] {
    switch $cmd { getSpacing {return $::sp(@)} setSpacing {set ::sp(@) [lindex $args 0]} getV54SpacingRules {return R_@} }
  }]
  proc R_$L {cmd args} [string map [list @ $L] {
    if {$cmd eq "getSpacing"} {return $::v54(@)} else {set ::v54(@) [lindex $args 0]}
  }]
}
"""


def run_rules(tmp_path, start, prefix=""):
    (tmp_path / "t.tcl").write_text(STUB % (start, start) + prefix + 'source {%s}\nputs "END $sp(M1) $v54(M1) $sp(V1) $v54(V1)"\n'
                                    % Path(__file__).with_name("m1v1_route_rules.tcl"))
    out = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, check=True).stdout
    return out.split("END ")[1].split()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_rules_raise_and_fallback_lowers_a_raised_database(tmp_path):
    assert run_rules(tmp_path, 18) == ["18", "25", "27", "27"]
    assert run_rules(tmp_path, 30) == ["30", "30", "30", "30"]      # the normal form never lowers
    assert run_rules(tmp_path, 25, "set ::m1v1_nm {M1 20 V1 0}\n") == ["18", "20", "18", "18"]
    assert run_rules(tmp_path, 27, "set ::m1v1_nm {M1 0 V1 27}\n") == ["18", "18", "27", "27"]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_detail_route_sees_raised_values_and_leaves_the_pdk_values(tmp_path):
    router = 'proc detailed_route {args} {puts "IN $::sp(M1) $::v54(M1) $::sp(V1) $::v54(V1) $args"; if {$args eq "bad"} {error boom}}\n'
    (tmp_path / "t.tcl").write_text(STUB % (18, 18) + router + 'source {%s}\nsource {%s}\ndetailed_route a\nputs "OUT $sp(M1) $v54(M1) $sp(V1) $v54(V1)"\n'
                                    'detailed_route b\nputs "ERR [catch {detailed_route bad} m] $m $sp(M1) $sp(V1)"\n'
                                    % ((Path(__file__).with_name("m1v1_route_rules.tcl"),) * 2))
    out = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, check=True).stdout
    assert [l for l in out.split("\n") if l.startswith(("IN", "OUT", "ERR"))] == [
        "IN 18 25 27 27 a", "OUT 18 18 18 18", "IN 18 25 27 27 b", "IN 18 25 27 27 bad", "ERR 1 boom 18 18"]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_post_route_wrapper_restores_a_database_raised_at_global_route(tmp_path):
    import route_prehook
    stub = STUB % (25, 25) + "namespace eval ::ord {}\nset ::all_args {-output_drc x}\nset ::env(RESULTS_DIR) {%s}\n" % tmp_path
    stub += 'proc write_db {p} {puts "SAVE $::sp(M1) $::v54(M1) $::sp(V1) $::v54(V1)"; close [open $p w]}\n' + route_prehook.SNIPPET
    (tmp_path / "s.tcl").write_text(stub)
    out = subprocess.run(["tclsh", str(tmp_path / "s.tcl")], capture_output=True, text=True, check=True).stdout
    assert "SAVE 18 18 18 18" in out


M1V1_MOCK = """
namespace eval ord {}; proc ord::get_db_tech {} { return tech }
proc tech {op args} { switch $op { getDbUnitsPerMicron { return 1000 } findLayer { return L[lindex $args 0] } } }
foreach {n v} {M1 V54M1 V1 V54V1} { set ::sp($n) 18; set ::sp($v) 18; set ::rules($n) $v
  proc L$n {op args} [string map [list @N $n] {switch $op { getSpacing { return $::sp(@N) } setSpacing { set ::sp(@N) [lindex $args 0] } getV54SpacingRules { return $::rules(@N) } }}]
  proc $v {op args} [string map [list @V $v] {switch $op { getSpacing { return $::sp(@V) } setSpacing { set ::sp(@V) [lindex $args 0] } }}]
}
"""


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
def test_m1_raises_only_the_v54_rules():
    rules = (Path(__file__).with_name("m1v1_route_rules.tcl")).read_text()
    run = lambda pre: subprocess.run(["tclsh"], input=M1V1_MOCK + pre + rules + '\nputs "STATE $::sp(M1) $::sp(V54M1) $::sp(V1) $::sp(V54V1)"\n',
                                     text=True, capture_output=True)
    out = run("").stdout
    assert "STATE 18 25 27 27" in out
    assert "M1V1-RULES M1 spacing 25 " in out and "M1V1-RULES V1 spacing 27 " in out      # run_kit.sh greps these
    bad = run("set ::rules(M1) {}\n")                                                     # control: no M1 V54 rule
    assert "no spacing rule of M1" in bad.stderr


def test_selected_rule_set_is_per_kit_kept_and_dropped_only_on_request(tmp_path):
    kd = kit(tmp_path, CFG)
    rules = kd / "m1v1_route_rules.tcl"
    first = lambda: rules.read_text().split("\n")[0]
    m1v1_wire.install(kd)
    assert not first().startswith("set ") and not (kd / "m1v1_select.json").exists()      # the default is unchanged
    with pytest.raises(SystemExit):
        m1v1_wire.select(kd, "v1-only", "  ")
    with pytest.raises(SystemExit):
        m1v1_wire.select(kd, "none", "x")
    m1v1_wire.select(kd, "v1-only", "DRT-1231 with M1 V54")
    m1v1_wire.install(kd)                                                                 # the generator runs on the folder again
    assert first() == "set ::m1v1_nm {M1 0 V1 27}" and rules.read_text().count("set ::m1v1_nm {") == 1
    errors, info = KC.m1v1_route_hook(kd, now=AFTER)
    assert errors == [] and info["selected"]["rules"] == "v1-only" and "v1-only" in info["warning"]
    ran = "Running detail_route.tcl, stage 5_2_route\n"
    good = "M1V1-RULES M1 spacing 18 (0 rule(s) changed, fallback)\nM1V1-RULES V1 spacing 27 (2 rule(s) changed, fallback)\n"
    assert run_check(tmp_path, ran, good) == 0
    assert run_check(tmp_path, ran, good.replace("spacing 18", "spacing 25")) == 1         # control: routed with the other set
    m1v1_wire.select(kd, "default", "clean with V54")
    assert not first().startswith("set ") and KC.m1v1_route_hook(kd, now=AFTER) == ([], dict(applies=True))


def test_routed_kit_takes_no_selection(tmp_path):
    kd = kit(tmp_path, CFG)
    done = kd / "run/results/asap7/x/base"
    done.mkdir(parents=True)
    (done / "5_2_route.odb").write_bytes(b"")
    with pytest.raises(SystemExit):
        m1v1_wire.select(kd, "v1-only", "x")
    assert not (kd / "m1v1_select.json").exists()
