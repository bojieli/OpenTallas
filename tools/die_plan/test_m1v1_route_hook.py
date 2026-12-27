"""M1/V1 route hook: the kit check warns before the date, refuses after it, and accepts each way of sourcing the rules."""
import json
import os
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


def test_grt_that_ran_the_hook_counts(tmp_path):
    kd = kit(tmp_path, CFG)
    gen_phys.m1v1_route_install(kd)
    resumed(kd, "M1V1-RULES V1 spacing 27\n")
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


def env_restore(on):
    e = {k: v for k, v in os.environ.items() if k != "OT_M1V1_RESTORE"}
    return dict(e, OT_M1V1_RESTORE="1") if on else e


def run_rules(tmp_path, start, prefix=""):
    (tmp_path / "t.tcl").write_text(STUB % (start, start) + prefix + 'source {%s}\nputs "END $sp(M1) $v54(M1) $sp(V1) $v54(V1)"\n'
                                    % Path(__file__).with_name("m1v1_route_rules.tcl"))
    out = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, check=True).stdout
    return out.split("END ")[1].split()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_rules_raise_and_fallback_lowers_a_raised_database(tmp_path):
    assert run_rules(tmp_path, 18) == ["25", "25", "27", "27"]
    assert run_rules(tmp_path, 30) == ["30", "30", "30", "30"]      # the normal form never lowers
    assert run_rules(tmp_path, 25, "set ::m1v1_nm {M1 20 V1 0}\n") == ["20", "20", "18", "18"]
    assert run_rules(tmp_path, 27, "set ::m1v1_nm {M1 0 V1 27}\n") == ["18", "18", "27", "27"]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_detail_route_sees_raised_values_and_leaves_the_pdk_values(tmp_path):
    router = 'proc detailed_route {args} {puts "IN $::sp(M1) $::v54(M1) $::sp(V1) $::v54(V1) $args"; if {$args eq "bad"} {error boom}}\n'
    (tmp_path / "t.tcl").write_text(STUB % (18, 18) + router + 'source {%s}\nsource {%s}\ndetailed_route a\nputs "OUT $sp(M1) $v54(M1) $sp(V1) $v54(V1)"\n'
                                    'detailed_route b\nputs "ERR [catch {detailed_route bad} m] $m $sp(M1) $sp(V1)"\n'
                                    % ((Path(__file__).with_name("m1v1_route_rules.tcl"),) * 2))
    out = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, check=True, env=env_restore(True)).stdout
    assert [l for l in out.split("\n") if l.startswith(("IN", "OUT", "ERR"))] == [
        "IN 25 25 27 27 a", "OUT 18 18 18 18", "IN 25 25 27 27 b", "IN 25 25 27 27 bad", "ERR 1 boom 18 18"]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_post_route_wrapper_restores_a_database_raised_at_global_route(tmp_path):
    import route_prehook
    stub = STUB % (25, 25) + "namespace eval ::ord {}\nset ::all_args {-output_drc x}\nset ::env(RESULTS_DIR) {%s}\n" % tmp_path
    stub += 'proc write_db {p} {puts "SAVE $::sp(M1) $::v54(M1) $::sp(V1) $::v54(V1)"; close [open $p w]}\n' + route_prehook.SNIPPET
    (tmp_path / "s.tcl").write_text(stub)
    out = subprocess.run(["tclsh", str(tmp_path / "s.tcl")], capture_output=True, text=True, check=True, env=env_restore(True)).stdout
    assert "SAVE 18 18 18 18" in out
    off = subprocess.run(["tclsh", str(tmp_path / "s.tcl")], capture_output=True, text=True, check=True, env=env_restore(False)).stdout
    assert "SAVE 25 25 25 25" in off


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_restore_is_off_by_default(tmp_path):
    router = 'proc detailed_route {args} {}\n'
    (tmp_path / "t.tcl").write_text(STUB % (18, 18) + router + 'source {%s}\ndetailed_route a\nputs "OUT $sp(M1) $v54(M1) $sp(V1) $v54(V1)"\n'
                                    % Path(__file__).with_name("m1v1_route_rules.tcl"))
    out = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, check=True, env=env_restore(False)).stdout
    assert "OUT 25 25 27 27" in out and "M1V1-RESTORE off" in out
