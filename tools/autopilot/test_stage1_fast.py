import json
import os
import shutil
import subprocess
import time
from pathlib import Path

import pytest

import kit_resume as KR
import stage1_fast as F


# Every file of a test kit is LIVE: config.mk names a chain that sources the kit's files through a glob, which the
# reachability rule reads as "may source anything".  The reachability tests below build their chains explicitly.
LIVE = "export PRE_GLOBAL_PLACE_TCL = /work/live_all.tcl\n"


def _live_all(k):
    (k / "live_all.tcl").write_text("foreach f [glob -nocomplain [file join [file dirname [info script]] *.tcl]] { source $f }\n")


def _kit(tmp_path, name="ot_x__t1"):
    k = tmp_path / name
    (k / "run/results/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = %s\n%s" % (name, LIVE))
    _live_all(k)
    for h in F.HOOKS:
        (k / h).write_text('puts FULL_%s\n' % h.split(".")[0])
    (k / "pg_macro_reach.tcl").write_text('proc ot_pg_macro_reach {stage {dir /work} {failed_odb ""}} {\n  puts FULL_$stage\n}\n')
    (k / "abstract_exact.py").write_text("x\n")
    return k


def test_apply_skips_only_what_is_not_done(tmp_path):
    k = _kit(tmp_path)
    (k / "run/results/asap7/dp_x/base/3_place.odb").write_text("")
    m = (k / "tap_balance.tcl").stat().st_mtime_ns
    r = F.apply(k)
    assert "tap_balance.tcl" in r["applied"] and "pg_macro_reach.tcl:place" not in r["applied"]
    assert (k / "tap_balance.tcl").stat().st_mtime_ns == m and (k / F.FLAG).is_file()
    assert not (k / "abstract_exact.py").exists()
    assert F.apply(k)["applied"] == []
    F.off(k)
    assert (k / "abstract_exact.py").is_file() and not (k / F.FLAG).exists()


def test_columns_keep_balance_and_stage2_is_untouched(tmp_path):
    r = F.apply(_kit(tmp_path, "col_h9_r2__t1"))
    assert "tap_balance.tcl" not in r["applied"] and "rst_tree.tcl" in r["applied"]
    k = _kit(tmp_path, "ot_y__t1")
    (k / "stage").write_text("2\n")
    assert F.apply(k)["applied"] == []


def test_a_column_never_loses_the_tap_pass(tmp_path):
    r = F.apply(_kit(tmp_path, "col_h9_r1__t1"), balance="skip")
    assert "tap_balance.tcl" in r["applied"] and "tapbal_grt.tcl" not in r["applied"]


def test_every_hook_is_an_optional_step(tmp_path):
    """the table itself is the classification: a fix step pasted into HOOKS has no group and cannot be added silently"""
    assert all(g in F.OPTIONAL_GROUPS for _, _, g in F.HOOKS.values())
    assert "balance" in F.OPTIONAL_GROUPS and "fix" not in F.OPTIONAL_GROUPS


def test_a_mandatory_step_chained_into_a_hook_keeps_the_whole_file(tmp_path):
    """a tool splices mandatory work into an optional hook (gen_phys.install_htree); the guard would sit above it"""
    k = _kit(tmp_path)
    f = k / "subtree_balance.tcl"
    f.write_text("# STAGE1-MANDATORY TOOL-SINKLAT: CLK-REBAL rebalance\n" + f.read_text())
    before = f.read_text()
    r = F.apply(k)
    assert "subtree_balance.tcl" not in r["applied"] and f.read_text() == before
    assert r["kept"] == ["subtree_balance.tcl: TOOL-SINKLAT: CLK-REBAL rebalance"]
    assert "tap_balance.tcl" in r["applied"]                        # a plain optional hook is still skipped
    log = (k / "STAGE1_ADVISORY.log").read_text()
    assert "NOT skipped, a mandatory step is chained into it: subtree_balance.tcl" in log
    rec = json.loads((k / F.RECEIPT).read_text())
    assert rec["kept"] == r["kept"] and "tap_balance.tcl" in rec["guarded"] and rec["foreign_guards"] == []


def test_a_step_chained_in_after_an_earlier_apply_takes_its_guard_back_off(tmp_path):
    """the launcher applies at every launch, and a kit is patched (or cp -al copied) between launches"""
    k = _kit(tmp_path)
    f = k / "subtree_balance.tcl"
    F.apply(k)
    assert F.BEGIN in f.read_text()
    f.write_text("# STAGE1-MANDATORY TOOL-SINKLAT\n" + f.read_text())     # clk_rebal_adapt patches the guarded kit
    r = F.apply(k)
    assert r["kept"] == ["subtree_balance.tcl: TOOL-SINKLAT; stale guard above it removed"]
    assert F.BEGIN not in f.read_text() and "FULL_subtree_balance" in f.read_text()


def test_legacy_kits_without_the_marker_are_covered(tmp_path):
    """a kit generated before the marker: the arm-D trunk comment gen_phys has written since 12-04"""
    k = _kit(tmp_path, "ot_z__t1")
    (k / "tapbal_grt.tcl").write_text("# CLK-ARMD-ADOPT (plan clock.htree): region trunk\nputs FULL_tapbal_grt\n")
    r = F.apply(k)
    assert r["kept"] == ["tapbal_grt.tcl: CLK-ARMD-ADOPT"] and "tapbal_grt.tcl" not in r["applied"]
    assert "tap_balance.tcl" in r["applied"]                               # the unmarked balance hooks still skip
    assert "FULL_tapbal_grt" in (k / "tapbal_grt.tcl").read_text() and F.BEGIN not in (k / "tapbal_grt.tcl").read_text()


def test_the_stock_balancer_is_still_an_optional_step(tmp_path):
    """the shipped subtree_balance.tcl handles sinklat_* cells in EVERY kit, and a TOOL-SINKLAT kit (OT_SINKLAT_FILE) loses
    nothing when it is skipped: the delay chain is sink_latency.tcl at POST_CTS (no stage-1 hook), and the sinklat clause
    only stops the balancer from undoing it -- moot when the balancer does not run"""
    stock = Path(__file__).resolve().parents[1] / "die_plan" / "subtree_balance.tcl"
    assert 'string match "sinklat_*"' in stock.read_text()                 # the premise of this test
    for name, cfg in (("ot_s__t1", ""), ("ot_s2__t1", "export OT_SINKLAT_FILE = /work/sink_latency.txt\n")):
        k = _kit(tmp_path, name)
        shutil.copyfile(stock, k / "subtree_balance.tcl")
        (k / "config.mk").write_text("export DESIGN_NAME = %s\n%s%s" % (name, LIVE, cfg))
        r = F.apply(k)
        assert "subtree_balance.tcl" in r["applied"] and r["kept"] == [] and r["foreign_guards"] == []


def test_a_kept_hook_loses_its_stale_guard_whatever_this_run_would_do(tmp_path):
    """--balance skip guards the balancer, the adapter marks it, and the next launch runs with balance kept"""
    k = _kit(tmp_path, "col_h9_r3__t1")
    F.apply(k, balance="skip")
    f = k / "subtree_balance.tcl"
    assert F.BEGIN in f.read_text()
    f.write_text("# STAGE1-MANDATORY TOOL-SINKLAT\n" + f.read_text())
    kept = lambda **kw: [s for s in F.apply(k, balance="keep", **kw)["kept"] if s.startswith("subtree_balance")]
    assert kept(dry=True) == ["subtree_balance.tcl: TOOL-SINKLAT; stale guard above it, removed on apply"]
    assert F.BEGIN in f.read_text()                                        # --dry-run changed nothing
    assert kept() == ["subtree_balance.tcl: TOOL-SINKLAT; stale guard above it removed"]
    assert F.BEGIN not in f.read_text() and "FULL_subtree_balance" in f.read_text()


def test_every_unaccounted_read_of_ot_s1_is_named(tmp_path):
    """any read can be a skip (and a stage-1 BRANCH that returns early is one for whatever follows it), so the rule is
    'accounted for by a shipped source', not 'looks like a guard'"""
    k = _kit(tmp_path)
    (k / "mode_read.tcl").write_text('set iters [expr {[info exists ::env(OT_S1)] ? 30 : 60}]\not_route $iters\n')
    (k / "s1_branch.tcl").write_text('if {[info exists ::env(OT_S1)]} {\n  ot_stage1_variant\n  return\n}\not_stage2\n')
    r = F.apply(k, dry=True)
    assert r["foreign_guards"] == ["mode_read.tcl: set iters [expr {[info exists ::env(OT_S1)] ? 30 : 60}]",
                                   "s1_branch.tcl: if {[info exists ::env(OT_S1)]} {"]


def test_what_is_not_a_read_or_not_flow_code_is_not_named(tmp_path):
    k = _kit(tmp_path)
    (k / "route.sh").write_text("export OT_STAGE2_CLOSE=0 OT_S1=1 OT_STAGE=1\nbash run_kit.sh $K route\n")   # exports it
    (k / "run_kit_kv.sh").write_text('[ -z "$OT_S1" ] || echo stage1\ndocker run --rm -e OT_S1="$S1" img\n')   # a launcher
    (k / "test_x.py").write_text('assert "OT_S1" in rk\n')                       # not executed by the flow
    (k / "notes.json").write_text('{"OT_S1": 1}\n')                              # data
    (k / "run" / "results").mkdir(parents=True, exist_ok=True)
    (k / "run" / "results" / "x.tcl").write_text('if {[info exists ::env(OT_S1)]} { return }\n')   # ORFS output
    assert F.apply(k, dry=True)["foreign_guards"] == []


def test_the_shipped_hooks_are_accounted_for(tmp_path):
    """every shipped file that reads OT_S1, copied into a kit as gen_phys does, is clean -- before and after apply"""
    k = _kit(tmp_path, "ot_ship__t1")
    tools = Path(__file__).resolve().parents[1]
    names = list(F.HOOKS) + ["pg_macro_reach.tcl", "core_final_repair.tcl", "core_drv_repair.tcl"]
    shipped = [tools / "die_plan" / n for n in names] + [tools / "grt_nonport_hold.tcl"]
    for p in shipped:
        if p.is_file():
            shutil.copyfile(p, k / p.name)
    assert F.apply(k, dry=True)["foreign_guards"] == []
    r = F.apply(k)
    assert r["applied"] and r["foreign_guards"] == []
    assert F.foreign_guards(k) == []                                       # this tool's own guards are accounted for


def test_a_guard_in_an_elseif_branch_is_named(tmp_path):
    """the condition braces are not block braces: `} elseif {...} {` opens the block the leave sits in"""
    k = _kit(tmp_path)
    (k / "channel_reseat_t61.tcl").write_text(
        'if {[info exists ::env(OT_FULL)]} { ot_full\n'
        '} elseif {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n'
        '  puts "STAGE1-FAST skip channel_reseat_t61.tcl"\n  return\n}\not_channel_reseat t61\n')
    assert F.apply(k, dry=True)["foreign_guards"] == [
        'channel_reseat_t61.tcl: } elseif {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {']


def test_a_wholesale_copy_of_the_guard_block_is_named(tmp_path):
    """markers and all: strip_guard would have removed the evidence and called the kit clean"""
    k = _kit(tmp_path)
    (k / "channel_reseat_w515.tcl").write_text(F.guard("channel_reseat_w515.tcl", "", "balance") + "ot_channel_reseat w515\n")
    assert F.apply(k, dry=True)["foreign_guards"] == [
        "channel_reseat_w515.tcl: carries a copy of this tool's own # STAGE1-FAST-BEGIN block"]


def test_a_guard_whose_condition_is_wrapped_is_named(tmp_path):
    """a reformatted copy is the same copy"""
    k = _kit(tmp_path)
    (k / "channel_reseat_split.tcl").write_text(
        'if {[info exists ::env(OT_S1)] &&\n    $::env(OT_S1) ne ""} {\n  return\n}\not_channel_reseat split\n')
    assert F.apply(k, dry=True)["foreign_guards"] == [
        'channel_reseat_split.tcl: if {[info exists ::env(OT_S1)] &&']


def test_a_marked_hook_of_a_finished_stage_still_loses_its_guard(tmp_path):
    """a relaunch applies again with the previous attempt's databases on disk, and then redoes those steps"""
    k = _kit(tmp_path)
    F.apply(k)
    f = k / "tapbal_grt.tcl"
    assert F.BEGIN in f.read_text()
    (k / "run/results/asap7/dp_x/base/5_1_grt.odb").write_text("")      # the attempt reached GRT before it died
    f.write_text("# STAGE1-MANDATORY CLK-ARMD-ADOPT\n" + f.read_text())
    r = F.apply(k)
    assert r["kept"] == ["tapbal_grt.tcl: CLK-ARMD-ADOPT; stale guard above it removed"]
    assert F.BEGIN not in f.read_text() and "FULL_tapbal_grt" in f.read_text()


def test_a_mandatory_step_in_pg_macro_reach_loses_the_guard_too(tmp_path):
    """the second PG check is guarded inside its proc; a step chained into that file is mandatory all the same"""
    k = _kit(tmp_path)
    F.apply(k)
    f = k / "pg_macro_reach.tcl"
    assert F.BEGIN in f.read_text()
    f.write_text("# STAGE1-MANDATORY PG-SLIVER-REPAIR\n" + f.read_text())
    r = F.apply(k)
    assert r["kept"] == ["pg_macro_reach.tcl: PG-SLIVER-REPAIR; stale guard in it removed"]
    assert F.BEGIN not in f.read_text() and "FULL_$stage" in f.read_text()


def test_a_fix_step_that_guards_itself_is_named(tmp_path):
    """RESEAT-GUARD-BUG 12-15: the guard hand-copied into channel_reseat_*.tcl, which no shipped source carries"""
    k = _kit(tmp_path)
    (k / "channel_reseat_io_cor.tcl").write_text(
        'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n'
        '  puts "STAGE1-FAST skip channel_reseat_io_cor.tcl t=[clock seconds]"\n  return\n}\n'
        "ot_channel_reseat io_cor\n")
    (k / "face_flops_release.tcl").write_text("ot_face_flops_release\n")
    r = F.apply(k, dry=True)
    assert r["foreign_guards"] == ['channel_reseat_io_cor.tcl: if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {']
    assert not (k / F.RECEIPT).exists()                             # --dry-run writes nothing
    assert F.main(["apply", str(k)]) == 3
    assert json.loads((k / F.RECEIPT).read_text().splitlines()[-1])["foreign_guards"] == r["foreign_guards"]
    assert "FOREIGN GUARD" in (k / "STAGE1_ADVISORY.log").read_text()
    assert F.apply(_kit(tmp_path, "ot_clean__t1"))["foreign_guards"] == []
    assert F.main(["apply", str(tmp_path / "ot_clean__t1")]) == 0


def test_a_line_pasted_into_a_shipped_gate_is_recorded_and_a_chained_fix_refused(tmp_path):
    """review finding 3 / re-review: a sanctioned NAME is no licence, but an edited SHIPPED hook can only change its own
    shipped work -- recorded, not refused; a fix chained into it (or a mandatory step in it) is refused"""
    k = _kit(tmp_path)
    gate = (Path(__file__).resolve().parents[1] / "die_plan" / "core_final_repair.tcl").read_text()
    (k / "core_final_repair.tcl").write_text(gate)
    assert F.scan(k) == ([], [])
    (k / "core_final_repair.tcl").write_text("if {$::env(OT_S1) ne {}} { return }\n" + gate)
    assert F.scan(k) == ([], ["core_final_repair.tcl: if {$::env(OT_S1) ne {}} { return }"])
    # the shipped gate's own lines, but a fix chained in below them: skipped with the gate in stage 1
    (k / "core_final_repair.tcl").write_text(gate + "\nsource /work/channel_reseat_io_cor.tcl\n")
    assert F.foreign_guards(k) == ["core_final_repair.tcl: runs channel_reseat_io_cor.tcl, which its own shipped stage-1 gate skips"]
    # a hand-written script that only borrows a shipped NAME and the shipped gate line is no copy: refused
    line = [ln for ln in gate.splitlines() if ln.startswith("if {[info exists ::env(OT_S1)]")][0]
    (k / "core_final_repair.tcl").write_text(line + "\n  puts skip\n  return\n}\nputs RESEAT_RAN\n")
    assert F.foreign_guards(k) == ["core_final_repair.tcl: " + line]


def test_the_receipt_appends_and_is_never_a_kit_input(tmp_path):
    """kit_resume classifies an unrecognised top-level kit file as a SYNTH input, so a receipt rewritten at every
    launch would discard the checkpoints of any kit without a .kw_inputs.json record"""
    assert KR.AUTO_SKIP_RE.search(F.RECEIPT)
    k = _kit(tmp_path)
    (k / "subtree_balance.tcl").write_text("# STAGE1-MANDATORY TOOL-SINKLAT\nputs FULL_subtree_balance\n")
    F.apply(k)
    F.apply(k)                                                             # the launcher applies at every launch
    rows = [json.loads(ln) for ln in (k / F.RECEIPT).read_text().splitlines()]
    assert len(rows) == 2 and rows[0]["guarded"] and not rows[1]["guarded"]
    assert all(r["kept"] == ["subtree_balance.tcl: TOOL-SINKLAT"] for r in rows)


def test_resume_hash_ignores_the_guard(tmp_path):
    k = _kit(tmp_path)
    before = KR.norm_text((k / "tap_balance.tcl").read_text())
    F.apply(k)
    assert KR.norm_text((k / "tap_balance.tcl").read_text()) == before


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_guard_runs_in_tcl(tmp_path):
    k = _kit(tmp_path)
    F.apply(k)
    run = lambda env, tcl: subprocess.run(["tclsh"], input=env + tcl, capture_output=True, text=True, check=True).stdout
    on = "set ::env(OT_S1) 1\n"
    src = "source %s\n" % (k / "tap_balance.tcl")
    assert "STAGE1-FAST skip" in run(on, src) and "FULL_" not in run(on, src)
    for env in ("", 'set ::env(OT_S1) ""\n'):          # stage 2 / any other tool: full code
        assert "FULL_tap_balance" in run(env, src)
    tb = "source %s\nputs AFTER\n" % (k / "tapbal_grt.tcl")
    assert "AFTER" not in run(on, tb) and "FULL_" not in run(on, tb)
    assert "exit 0\n}" in (k / "tapbal_grt.tcl").read_text()
    pg = "source %s\not_pg_macro_reach %%s %s\n" % (k / "pg_macro_reach.tcl", k)
    assert "FULL_floorplan" in run(on, pg % "floorplan") and "FULL_" not in run(on, pg % "place")


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_a_mandatory_step_still_runs_in_tcl_with_ot_s1_set(tmp_path):
    """the flow-level contract: under OT_S1 an optional balance step skips and a mandatory fix step still executes"""
    k = _kit(tmp_path)
    f = k / "subtree_balance.tcl"
    f.write_text("# STAGE1-MANDATORY TOOL-SINKLAT\n" + f.read_text())
    F.apply(k)
    run = lambda tcl: subprocess.run(["tclsh"], input='set ::env(OT_S1) 1\n' + tcl, capture_output=True, text=True, check=True).stdout
    out = run("source %s\n" % f)
    assert "FULL_subtree_balance" in out and "STAGE1-FAST skip" not in out
    out = run("source %s\n" % (k / "tap_balance.tcl"))
    assert "STAGE1-FAST skip tap_balance.tcl group=balance" in out and "FULL_" not in out


# ---------------------------------------------------------------- review repros (RESEAT-GUARD-BUG, PR #18 review 12-15)
SPELLINGS = {   # every way of reading OT_S1 the review tried; each one must be named
    "canonical": 'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n  puts "skip"\n  return\n}\n',
    "one-line": 'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} { puts skip; return }\n',
    "unbraced return": 'if {[info exists ::env(OT_S1)]} return\n',
    "value ne empty": 'if {$::env(OT_S1) ne ""} {\n  return\n}\n',
    "value truthy": 'if {$::env(OT_S1)} {\n  return\n}\n',
    "value == 1": 'if {$::env(OT_S1) == 1} {\n  return\n}\n',
    "value ne {}": 'if {$::env(OT_S1) ne {}} {\n  return\n}\n',
    "global env": 'global env\nif {[info exists env(OT_S1)] && $env(OT_S1) ne ""} {\n  return\n}\n',
    "env without ::": 'if {[info exists env(OT_S1)]} {\n  return\n}\n',
    "catch": 'if {![catch {set ::env(OT_S1)}]} {\n  return\n}\n',
    "expr wrapper": 'if {[expr {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""}]} {\n  return\n}\n',
    "backslash wrap": 'if {[info exists ::env(OT_S1)] \\\n    && $::env(OT_S1) ne ""} {\n  return\n}\n',
    "return -code": 'if {[info exists ::env(OT_S1)]} {\n  return -code return\n}\n',
    "exit 0": 'if {[info exists ::env(OT_S1)]} {\n  exit 0\n}\n',
    "error": 'if {[info exists ::env(OT_S1)]} {\n  error "skipped in stage 1"\n}\n',
    "alias variable": 'set s1 [info exists ::env(OT_S1)]\nif {$s1} {\n  return\n}\n',
    "alias value": 'set s1 $::env(OT_S1)\nif {$s1 ne ""} { return }\n',
    "helper proc": 'proc s1 {} { return [info exists ::env(OT_S1)] }\nif {[s1]} { return }\n',
    "inverted wrap": 'if {![info exists ::env(OT_S1)]} {\n  reseat\n}\n',
    "inverted ||": 'if {![info exists ::env(OT_S1)] || $::env(OT_S1) eq ""} {\n  reseat\n}\n',
    "if/else": 'if {[info exists ::env(OT_S1)]} {\n  puts skip\n} else {\n  reseat\n}\n',
    "utl::info body": 'if {[info exists ::env(OT_S1)]} {\n  utl::info FLW 1 "skip"\n  return\n}\n',
    "lappend body": 'if {[info exists ::env(OT_S1)]} {\n  lappend ::skipped reseat\n  return\n}\n',
    "long body": 'if {[info exists ::env(OT_S1)]} {\n' + '  puts x\n' * 9 + '  return\n}\n',
    "${} form": 'if {${::env(OT_S1)} ne ""} {\n  return\n}\n',
    "array names": 'if {[array names ::env OT_S1] ne ""} {\n  return\n}\n',
    "then": 'if {[info exists ::env(OT_S1)]} then {\n  return\n}\n',
    "switch": 'switch -- [info exists ::env(OT_S1)] 1 { return }\n',
    "expr short-circuit": 'expr {[info exists ::env(OT_S1)] && [return]}\n',
    "inside a proc": 'proc do_reseat {} {\n  if {[info exists ::env(OT_S1)]} {\n    return\n  }\n  reseat\n}\ndo_reseat\n',
    "trailing comment": 'if {[info exists ::env(OT_S1)]} { ;# stage 1\n  return\n}\n',
    "space in brackets": 'if {[info exists ::env(OT_S1) ]} {\n  return\n}\n',
    "string length": 'if {[info exists ::env(OT_S1)] && [string length $::env(OT_S1)]} {\n  return\n}\n',
    "nested if": 'if {[info exists ::env(OT_S1)]} {\n  if {$::env(OT_S1) ne ""} {\n    return\n  }\n}\n',
    "negated + else": 'if {![info exists ::env(OT_S1)]} {\n  reseat\n} else {\n  return\n}\n',
    "brace on next line": 'if {[info exists ::env(OT_S1)]} \\\n{\n  return\n}\n',
    "crlf": 'if {[info exists ::env(OT_S1)]} {\r\n  return\r\n}\r\n',
    "tabs": '\tif {[info exists ::env(OT_S1)]} {\n\t\treturn\n\t}\n',
    "getenv helper": 'if {[ot_getenv OT_S1 ""] ne ""} {\n  return\n}\n',
    "while": 'while {[info exists ::env(OT_S1)]} {\n  return\n}\n',
    "quoted name": 'if {[info exists "::env(OT_S1)"]} {\n  return\n}\n',
    "return -level": 'if {[info exists ::env(OT_S1)]} {\n  return -level 0 -code return\n}\n',
}


@pytest.mark.parametrize("name", sorted(SPELLINGS))
def test_every_spelling_of_a_skip_is_named(tmp_path, name):
    k = _kit(tmp_path)
    (k / "channel_reseat_x.tcl").write_text(SPELLINGS[name] + "reseat\n")
    assert [g.split(":", 1)[0] for g in F.foreign_guards(k)] == ["channel_reseat_x.tcl"]


def test_a_guard_outside_a_top_level_tcl_is_named(tmp_path):
    """sub-directories, shell, python, config.mk and upper-case suffixes are flow code too"""
    k = _kit(tmp_path)
    (k / "eco").mkdir()
    (k / "eco" / "channel_reseat_x.tcl").write_text(SPELLINGS["canonical"])
    (k / "reseat.sh").write_text('[ -n "$OT_S1" ] && exit 0\nreseat\n')
    (k / "reseat.py").write_text('import os, sys\nif os.environ.get("OT_S1"): sys.exit(0)\n')
    (k / "RESEAT.TCL").write_text(SPELLINGS["canonical"])
    (k / "config.mk").write_text("export DESIGN_NAME = x\n" + LIVE + "ifneq ($(OT_S1),)\nexport PRE_DETAIL_PLACE_TCL =\nendif\n")
    assert sorted(g.split(":", 1)[0] for g in F.foreign_guards(k)) == [
        "RESEAT.TCL", "config.mk", "eco/channel_reseat_x.tcl", "reseat.py", "reseat.sh"]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_review_holes_in_apply(tmp_path):
    """H1-H5 of the review: what apply does, and what tclsh then really runs under OT_S1"""
    def tcl(k, name):
        r = subprocess.run(["tclsh"], input="set ::env(OT_S1) 1\nsource %s\n" % (k / name), capture_output=True, text=True)
        return r.stdout + r.stderr
    bare = SPELLINGS["canonical"]
    # H1 a bare guard pasted above a marked step in a hook file: named (the launcher refuses the kit)
    k = _kit(tmp_path, "h1")
    (k / "subtree_balance.tcl").write_text(bare + "# STAGE1-MANDATORY TOOL-SINKLAT\nputs MANDATORY_RAN\n")
    assert [g.split(":", 1)[0] for g in F.apply(k)["foreign_guards"]] == ["subtree_balance.tcl"]
    # H2 a marked hook that only an optional hook runs: the caller is kept too, and the marked code runs
    k = _kit(tmp_path, "h2")
    (k / "subtree_balance.tcl").write_text("# STAGE1-MANDATORY TOOL-SINKLAT\nputs MANDATORY_RAN\n")
    (k / "tapbal_grt.tcl").write_text("puts tb\nsource [file join [file dirname [info script]] subtree_balance.tcl]\n")
    r = F.apply(k)
    assert "tapbal_grt.tcl: runs subtree_balance.tcl, which carries a mandatory step" in r["kept"]
    assert "MANDATORY_RAN" in tcl(k, "tapbal_grt.tcl")
    # H3 a fix step chained into an optional hook by a tool that never heard of the marker
    k = _kit(tmp_path, "h3")
    (k / "rst_tree.tcl").write_text("puts rst\nsource [file join [file dirname [info script]] channel_reseat_a.tcl]\n")
    (k / "channel_reseat_a.tcl").write_text("puts RESEAT_RAN\n")
    r = F.apply(k)
    assert r["kept"] == ["rst_tree.tcl: runs channel_reseat_a.tcl, which no shipped copy of it runs (chained in)"]
    assert "RESEAT_RAN" in tcl(k, "rst_tree.tcl")
    # H4 the marker in lower case
    k = _kit(tmp_path, "h4")
    (k / "tap_balance.tcl").write_text("# stage1-mandatory reseat\nputs MANDATORY_RAN\n")
    assert F.apply(k)["kept"] == ["tap_balance.tcl: reseat"] and "MANDATORY_RAN" in tcl(k, "tap_balance.tcl")
    # H5 a guard that lost its END line above a marked step: never claimed removed, and named
    k = _kit(tmp_path, "h5")
    (k / "tap_balance.tcl").write_text(F.guard("tap_balance.tcl", "").replace(F.END + "\n", "") + "# STAGE1-MANDATORY X\nputs M\n")
    r = F.apply(k)
    assert r["kept"] == ["tap_balance.tcl: X; its guard has no END line and could NOT be removed"]
    assert r["foreign_guards"] == ["tap_balance.tcl: a # STAGE1-FAST-BEGIN block without its # STAGE1-FAST-END line"]


def test_check_refuses_and_records(tmp_path):
    k = _kit(tmp_path)
    assert F.main(["check", str(k)]) == 0 and not (k / F.RECEIPT).exists()
    (k / "channel_reseat_a.tcl").write_text(SPELLINGS["canonical"] + "reseat\n")
    assert F.main(["check", str(k)]) == 3
    rec = json.loads((k / F.RECEIPT).read_text().splitlines()[-1])
    assert rec["check"] == "refused" and rec["foreign_guards"][0].startswith("channel_reseat_a.tcl:")


@pytest.mark.parametrize("ok, foreign, launched", [("", True, False), ("1", True, True), ("", False, True)])
def test_the_launch_refusal(tmp_path, ok, foreign, launched):
    """review finding 1: a foreign guard is not just named -- the kit is not launched (exit 10, FAIL_PREFLOOR)"""
    k = _kit(tmp_path)
    if foreign:
        (k / "channel_reseat_a.tcl").write_text(SPELLINGS["canonical"] + "reseat\n")
    s1f = Path(F.__file__).resolve()
    script = F.LAUNCH_CHECK.format(s1f='"%s"' % s1f, kit='"%s"' % k) + "; echo LAUNCHED"
    env = dict(os.environ, OT_S1_FOREIGN_OK=ok)
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, env=env)
    assert ("LAUNCHED" in r.stdout) == launched
    if not launched:
        assert r.returncode == 10 and "STAGE1-FOREIGN-GUARD" in (k / "FAIL_PREFLOOR").read_text()
    elif foreign:
        assert "launched anyway (OT_S1_FOREIGN_OK=1)" in (k / "STAGE1_ADVISORY.log").read_text()


def test_the_receipt_and_advisory_never_resynthesise_a_kit(tmp_path):
    """review finding 7: kit_resume.manifest of a kit without .kw_inputs.json, two launches of a column kit"""
    k = _kit(tmp_path, "col_h1_r1__t1")
    (k.parent / "run_kit.sh").write_text("#!/bin/bash\n# stage1.early\n")   # the runner beside the kit, as gen_phys writes it
    F.apply(k)
    m1 = KR.manifest(str(k), with_checkpoint=False)
    time.sleep(1.1)
    F.apply(k)                                    # writes the receipt and the kept line again
    m2 = KR.manifest(str(k), with_checkpoint=False)
    assert F.RECEIPT not in m2["files"] and "STAGE1_ADVISORY.log" not in m2["files"]
    assert KR.changed_items(m2, m1) == []
    (k / "FAIL_PREFLOOR").write_text("FAIL_PREFLOOR STAGE1-FOREIGN-GUARD: ...\n")   # a refused launch, then fixed
    m3 = KR.manifest(str(k), with_checkpoint=False)
    assert "FAIL_PREFLOOR" not in m3["files"] and KR.changed_items(m3, m2) == []


# ---------------------------------------------------------------- PR #18 re-review (12-15): false refusals, receipt failures
def test_build_host_false_refusals_are_gone(tmp_path):
    """the 13 false refusals of the 1,200-kit sample (hub, epyc10, epyc9, epyc7), one of each kind"""
    tools = Path(__file__).resolve().parents[1]
    # a repaired reseat kit: the guard is gone, the note about it stays (full-line comments are not reads)
    k = _kit(tmp_path, "repaired")
    (k / "channel_reseat_rs__t3.tcl").write_text(
        "# RESEAT-GUARD-BUG 2026-12-15 (FLEET-OPS-R5): the OT_S1 guard below was a hand-copied degradation\n"
        "if {0} {\n  puts skip\n  return\n}\not_channel_reseat rs__t3\n")
    (k / "pre_dpl_reseat_chain.tcl").write_text("#  2. IT WOULD HAVE SKIPPED SILENTLY.  The inherited copy still carries the OT_S1 guard\nsource x.tcl\n")
    assert F.scan(k) == ([], [])
    # an S81 column kit: tapbal_grt.tcl carries the S1-COL-PREGRT hook, which turns stage-1 work ON
    k = _kit(tmp_path, "col_h9_r2__t1")
    tb = (tools / "die_plan" / "tapbal_grt.tcl").read_text()
    line = next(iter(F.LEGACY_READS["tapbal_grt.tcl"]))
    (k / "tapbal_grt.tcl").write_text(tb + "# SIGN-S81 S1-COL-PREGRT 12-07\n" + line + "\n    && 1} {\n  source pregrt_ff_hold.tcl\n}\n")
    assert F.foreign_guards(k) == []
    # a copy of the runner inside a kit: it starts the container, it is not flow code
    k = _kit(tmp_path, "runner")
    (k / "run_stage1_grt.sh").write_text('docker run --rm -e OT_S1="$S1" img bash -lc "[ -z \\"\\$OT_S1\\" ] && echo full"\n')
    assert F.scan(k) == ([], [])
    # a lane's hand edit of a shipped hook (cts_post.tcl skipping its own balance calls in stage 1): recorded, launched
    k = _kit(tmp_path, "eco_t3le")
    cp = (tools / "die_plan" / "cts_post.tcl").read_text()
    (k / "cts_post.tcl").write_text('set cp_stage1 [expr {[info exists ::env(OT_S1)] && $::env(OT_S1) eq "1"}]\n' + cp)
    refuse, record = F.scan(k)
    assert refuse == [] and record == ['cts_post.tcl: set cp_stage1 [expr {[info exists ::env(OT_S1)] && $::env(OT_S1) eq "1"}]']
    assert F.main(["check", str(k)]) == 0
    assert "EDITED HOOK" in (k / "STAGE1_ADVISORY.log").read_text()
    assert json.loads((k / F.RECEIPT).read_text().splitlines()[-1])["check"] == "launched"


@pytest.mark.parametrize("how", ["unwritable kit", "receipt is a directory", "old receipt not UTF-8"])
def test_a_found_guard_refuses_whatever_happens_to_the_receipt(tmp_path, how):
    """re-review blocking item 2: the record is best effort, the decision is not"""
    k = _kit(tmp_path)
    (k / "channel_reseat_a.tcl").write_text(SPELLINGS["canonical"] + "reseat\n")
    if how == "receipt is a directory":
        (k / F.RECEIPT).mkdir()
    elif how == "old receipt not UTF-8":
        (k / F.RECEIPT).write_bytes(b"\xff\xfe\x00bad")
    else:
        os.chmod(k, 0o555)
    try:
        assert F.main(["check", str(k)]) == 3
        s1f = Path(F.__file__).resolve()
        r = subprocess.run(["bash", "-c", F.LAUNCH_CHECK.format(s1f='"%s"' % s1f, kit='"%s"' % k) + "; echo LAUNCHED"],
                           capture_output=True, text=True)
        assert r.returncode == 10 and "LAUNCHED" not in r.stdout
    finally:
        os.chmod(k, 0o755)
    if how == "old receipt not UTF-8":                       # the old bytes are kept, the new record appended
        data = (k / F.RECEIPT).read_bytes()
        assert data.startswith(b"\xff\xfe\x00bad\n") and b'"check": "refused"' in data


def test_a_check_that_cannot_run_says_so(tmp_path, monkeypatch):
    k = _kit(tmp_path)
    monkeypatch.setattr(F, "scan", lambda kit: (_ for _ in ()).throw(OSError("disk gone")))
    assert F.main(["check", str(k)]) == F.CHECK_ERROR
    # under the launcher: the kit launches (the check must never be what stops a kit) and the log says it was NOT checked
    r = subprocess.run(["bash", "-c", F.LAUNCH_CHECK.format(s1f="/nonexistent/stage1_fast.py", kit='"%s"' % k) + "; echo LAUNCHED"],
                       capture_output=True, text=True)
    assert "LAUNCHED" in r.stdout and "CHECK DID NOT RUN (rc 2)" in (k / "STAGE1_ADVISORY.log").read_text()
    r = subprocess.run(["bash", "-c", F.LAUNCH_CHECK_IF_PRESENT.format(s1f="/nonexistent/stage1_fast.py", kit='"%s"' % k)
                        + "; echo LAUNCHED"], capture_output=True, text=True)
    assert "LAUNCHED" in r.stdout and "/nonexistent/stage1_fast.py missing" in (k / "STAGE1_ADVISORY.log").read_text()


def test_a_tool_copy_without_its_tools_tree_does_not_refuse_clean_kits(tmp_path):
    """no shipped sources to account against means 'not checked', never 'everything is foreign'"""
    lone = tmp_path / "lone" / "a" / "b"
    lone.mkdir(parents=True)
    shutil.copy(F.__file__, lone / "stage1_fast.py")
    k = _kit(tmp_path)
    shutil.copy(Path(__file__).resolve().parents[1] / "die_plan" / "core_final_repair.tcl", k / "core_final_repair.tcl")
    r = subprocess.run(["python3", "-I", str(lone / "stage1_fast.py"), "check", str(k)], capture_output=True, text=True)
    assert r.returncode == F.CHECK_ERROR and "CHECK DID NOT RUN" in r.stdout


@pytest.mark.parametrize("name, fn, body", [
    ("python ==", "reseat.py", 'import os, sys\nif os.environ["OT_S1"] == "1":\n    sys.exit(0)\n'),
    ("python .get", "reseat.py", 'import os, sys\nif os.environ.get("OT_S1"):\n    sys.exit(0)\n'),
    ("tcl one-argument set", "channel_reseat_a.tcl", 'if {![catch {set ::env(OT_S1) }]} { return }\n'),
    ("sh $OT_S1= test", "reseat.sh", '[ x$OT_S1=x1 ] && exit 0\n'),
    ("sh case $OT_S1=", "reseat.sh", 'case $OT_S1= in 1=) exit 0;; esac\n'),
    ("named like a launcher", "run_kit_fix.sh", '[ -n "$OT_S1" ] && exit 0\n'),
    ("tcl named test_", "test_reseat.tcl", 'if {[info exists ::env(OT_S1)]} { return }\n'),
])
def test_re_review_spellings_are_named(tmp_path, name, fn, body):
    k = _kit(tmp_path)
    (k / fn).write_text(body + "reseat\n")
    assert [g.split(":", 1)[0] for g in F.foreign_guards(k)] == [fn]


def test_files_config_mk_names_big_files_and_kit_run_are_scanned(tmp_path):
    k = _kit(tmp_path)
    (k / "config.mk").write_text("export DESIGN_NAME = x\nexport PRE_DETAIL_PLACE_TCL = /work/reseat_hook\n" + LIVE)
    (k / "reseat_hook").write_text(SPELLINGS["canonical"])                       # no suffix, no #!, named by config.mk
    (k / "big.tcl").write_text("# pad\n" * 800_000 + SPELLINGS["canonical"])     # > 4 MB
    (k / "run" / "fix.tcl").write_text(SPELLINGS["canonical"])                    # KIT/run itself (not ORFS output)
    assert sorted(g.split(":", 1)[0] for g in F.foreign_guards(k)) == ["big.tcl", "reseat_hook", "run/fix.tcl"]


def test_only_this_tools_own_blocks_pass_in_its_hooks(tmp_path):
    """a hand-written guard wrapped in BEGIN..END markers is not this tool's; both guard formats it ever wrote are"""
    k = _kit(tmp_path)
    (k / "tap_balance.tcl").write_text(F.BEGIN + "\n" + SPELLINGS["canonical"] + F.END + "\nputs X\n")
    assert F.foreign_guards(k) == ["tap_balance.tcl: a # STAGE1-FAST-BEGIN block this tool did not write"]
    stub = F.HOOKS["tap_balance.tcl"][1]
    for g in (F.guard("tap_balance.tcl", stub, "balance"), F.guard("tap_balance.tcl", stub)):   # now, and before group=
        (k / "tap_balance.tcl").write_text(g + "puts FULL_tap_balance\n")
        assert F.foreign_guards(k) == []


# ---------------------------------------------------------------- PR #18 round 3 (12-15): reachability, guards over added code
def _chained_kit(tmp_path, name, cfg, files):
    """a kit whose ONLY live code is what `cfg` names (no glob chain): the reachability tests"""
    k = tmp_path / name
    (k / "run/results/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = %s\n%s" % (name, cfg))
    for rel, body in files.items():
        (k / rel).parent.mkdir(parents=True, exist_ok=True)
        (k / rel).write_text(body)
    return k


FIX = SPELLINGS["canonical"] + "ot_channel_reseat t5\n"


def test_only_a_guard_the_flow_reaches_refuses(tmp_path):
    """round 3 blocking item: of the 5 kits refused on the 1,200-kit sample, only S81-DSDV-PUSH/reseat_t5 sources its
    guarded script.  Both real shapes, from the reviewer's chain data."""
    # reseat_t5: config.mk overrides PRE_DETAIL_PLACE_TCL with dpl_unstick_chain.tcl, which sources the guarded fix
    k = _chained_kit(tmp_path, "reseat_t5", "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n"
                     "override export PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl\n", {
                         "face_flops_release.tcl": "ot_face_flops_release\n",
                         "dpl_unstick_chain.tcl": "source /work/face_flops_release.tcl\nsource /work/dpl_unstick.tcl\n"
                                                  "source /work/channel_reseat_t5.tcl\n",
                         "dpl_unstick.tcl": "ot_dpl_unstick\n", "channel_reseat_t5.tcl": FIX})
    assert [g.split(":")[0] for g in F.foreign_guards(k)] == ["channel_reseat_t5.tcl"]
    # CHANLARGE arm_B: the chain config.mk names no longer sources the guarded script (left on disk as evidence)
    k = _chained_kit(tmp_path, "arm_B", "export PRE_DETAIL_PLACE_TCL = /work/pre_dpl_reseat_chain.tcl\n", {
        "face_flops_release.tcl": "ot_face_flops_release\n",
        "pre_dpl_reseat_chain.tcl": "# REWRITTEN: the channel_reseat script is no longer sourced\nsource /work/face_flops_release.tcl\n",
        "channel_reseat_lepw_mu_C__t1.tcl": FIX})
    refuse, record = F.scan(k)
    assert refuse == [] and record[0].startswith("channel_reseat_lepw_mu_C__t1.tcl: ") and "NOT REACHED" in record[0]
    # RESEAT-R5 mu_tall: a chain that sources it exists, but config.mk does not name that chain
    k = _chained_kit(tmp_path, "mu_tall", "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n", {
        "face_flops_release.tcl": "ot_face_flops_release\n",
        "pre_dpl_reseat_chain.tcl": "source /work/face_flops_release.tcl\nsource /work/channel_reseat_lepw_mu_C__t1.tcl\n",
        "channel_reseat_lepw_mu_C__t1.tcl": FIX})
    assert F.foreign_guards(k) == [] and "NOT REACHED" in F.scan(k)[1][0]


@pytest.mark.parametrize("chain, refused", [
    ("source /work/channel_reseat_a.tcl\n", True),                                       # named by the chain
    ("source [file join [file dirname [info script]] channel_reseat_a.tcl]\n", True),    # by a literal name
    ("foreach f [glob /work/channel_*.tcl] { source $f }\n", True),                      # a glob may source anything
    ("set f [lindex $::argv 0]\nsource $f\n", True),                                    # so may a variable in a hand chain
    ("source /work/face_flops_release.tcl\n", False),                                    # nothing reaches it
    # resolved dynamic sources (calibrated on the hub's kits: shipped hooks do all three)
    ("set f [file join [file dirname [info script]] face_flops_release.tcl]\nif {[file exists $f]} { source $f; ot_go $x }\n", False),
    ("foreach h $::env(OT_CORE_PRE_FLOORPLAN_TCL) { source $h }\n", False),              # config.mk's own /work files
    ("set use_global_route 1\nsource /work/face_flops_release.tcl\n", False),             # `global` is not `glob`
    ("uplevel #0 [list source [info script]]\n", False),                                 # it sources itself
])
def test_reachability_is_conservative(tmp_path, chain, refused):
    k = _chained_kit(tmp_path, "k", "export PRE_DETAIL_PLACE_TCL = /work/chain.tcl\n", {
        "chain.tcl": chain, "face_flops_release.tcl": "ot_face_flops_release\n", "channel_reseat_a.tcl": FIX})
    assert bool(F.foreign_guards(k)) == refused


def test_a_guard_sourced_from_outside_the_kit_is_scanned(tmp_path):
    out = tmp_path / "outside"
    out.mkdir()
    (out / "channel_reseat_a.tcl").write_text(FIX)
    k = _chained_kit(tmp_path, "k", "export PRE_DETAIL_PLACE_TCL = /work/chain.tcl\n",
                     {"chain.tcl": "source %s\n" % (out / "channel_reseat_a.tcl")})
    assert F.foreign_guards(k) == ["%s: %s" % (out / "channel_reseat_a.tcl", SPELLINGS["canonical"].splitlines()[0])]


def test_a_pasted_guard_above_code_the_shipped_hook_lacks_refuses(tmp_path):
    """round 3 item 2: shipped text + pasted guard + appended inline fix is no longer record-only; a guard that only
    covers the hook's own shipped work, and a read that sets a mode, still are"""
    tools = Path(__file__).resolve().parents[1]
    shipped = (tools / "die_plan" / "cts_post.tcl").read_text()
    guard = SPELLINGS["canonical"]
    live = "export POST_CTS_TCL = /work/cts_post.tcl\n"
    k = _chained_kit(tmp_path, "inline", live, {"cts_post.tcl": guard + shipped + "\n# hand fix\nplace_inst_inline u1 10 20\n"})
    assert "a guard above code no shipped copy has: place_inst_inline u1 10 20" in F.foreign_guards(k)[0]
    k = _chained_kit(tmp_path, "own", live, {"cts_post.tcl": guard + shipped})
    assert F.scan(k)[0] == [] and F.scan(k)[1][0].startswith("cts_post.tcl: ")
    k = _chained_kit(tmp_path, "mode", live, {
        "cts_post.tcl": 'set cp_stage1 [expr {[info exists ::env(OT_S1)] && $::env(OT_S1) eq "1"}]\n'
                        + shipped + "\nif {$cp_stage1} { set ::env(OT_TAP_REPORT_ONLY) 1 }\n"})
    assert F.scan(k)[0] == [] and len(F.scan(k)[1]) == 1


@pytest.mark.parametrize("body, launcher", [
    ('#!/bin/bash\n# queued through ot-run by the lane\n[ -n "$OT_S1" ] && { echo skip; exit 0; }\necho fix\n', False),
    ('#!/bin/bash\n[ -n "$OT_S1" ] && { echo "skip (docker run sets OT_S1)"; exit 0; }\necho fix\n', False),
    ('#!/bin/bash\nS1=1\ndocker run --rm -e OT_S1="$S1" img bash -lc "[ -z \\"\\$OT_S1\\" ] && echo full"\n', True),
    ('#!/bin/bash\nOT_LANE=x python3 -I /x/tools/fleet/ot-run --mem 8 -- bash -c "[ -n \\"$OT_S1\\" ]"\n', True),
])
def test_a_launcher_is_known_by_its_command(tmp_path, body, launcher):
    """round 3 item 3: `ot-run` in a comment or `docker run` in an echo does not make a guarded fix.sh a launcher"""
    k = _kit(tmp_path)
    (k / "fix.sh").write_text(body)
    assert F.is_launcher(k / "fix.sh", body) == launcher
    assert (F.foreign_guards(k) == []) == launcher


def test_an_unreadable_file_or_directory_is_recorded(tmp_path):
    """round 3 item 4: what cannot be read was not checked -- the record says so"""
    k = _kit(tmp_path)
    (k / "channel_reseat_a.tcl").write_text(FIX)
    (k / "eco").mkdir()
    os.chmod(k / "channel_reseat_a.tcl", 0)
    os.chmod(k / "eco", 0)
    try:
        refuse, record = F.scan(k)
    finally:
        os.chmod(k / "channel_reseat_a.tcl", 0o644)
        os.chmod(k / "eco", 0o755)
    assert "channel_reseat_a.tcl: could not be read, so it was NOT checked" in record
    assert "eco: could not be read, so it was NOT checked" in record


@pytest.mark.parametrize("cut_export_ok", [True, False])
def test_deferred_abstract_passes_the_core_cuts(tmp_path, monkeypatch, cut_export_ok):
    """S81-COLMERGE-R2 12-15: the deferred exact abstract also exports the core's cuts and hands them to the form (cut OBS);
    a failed cut export is said out loud and the form still runs"""
    k = _kit(tmp_path)
    (k / "run/results/asap7/dp_x/base/6_final.odb").write_text("")
    (k / "run/results/asap7/dp_x/base/dp_x.lef").write_text("blanket\n")
    seen = {}
    monkeypatch.setattr(F.subprocess, "call", lambda argv: seen.setdefault("inner", argv[-1]) and 0)
    F.abstract(k, "img")
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    (bin_ / "openroad").write_text('#!/bin/bash\nif [ -n "$AE_CUTS_ODB" ]; then %s; echo "{}" > "$AE_CUTS_OUT"; exit 0; fi\n'
                                   'touch %s/abstract_exact_b0.lef\n' % ("true" if cut_export_ok else "exit 3", k))
    (bin_ / "python3").write_text('#!/bin/bash\necho "$@" >> %s/form_args\n' % k)
    for f in ("openroad", "python3"):
        (bin_ / f).chmod(0o755)
    inner = seen["inner"].replace("/work", str(k))
    r = subprocess.run(["bash", "-c", inner], env=dict(PATH="%s:/usr/bin:/bin" % bin_), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    args = (k / "form_args").read_text()
    assert "abstract_exact.py form" in args and ("--cuts %s/abstract_exact_cuts.json" % k in args) == cut_export_ok
    assert ("cut export failed" in r.stdout) != cut_export_ok
    assert (k / "abstract_exact_cuts.json").is_file() == cut_export_ok        # kept beside the receipt


# ---------------------------------------------------------------- PR #18 round 4 (12-16): run-time file choice anywhere
CHAIN = "export PRE_DETAIL_PLACE_TCL = /work/chain.tcl\n"


@pytest.mark.parametrize("name, cfg, files", [
    ("B2 glob mixed with a literal in a foreach list", CHAIN,
     {"chain.tcl": "foreach f [concat /work/face.tcl [glob /work/fixes/*.tcl]] {\n  source $f\n}\n", "face.tcl": "puts x\n"}),
    ("B3 glob mixed with env in a foreach list", CHAIN,
     {"chain.tcl": "foreach f [concat $::env(OT_X) [glob /work/fixes/*.tcl]] {\n  source $f\n}\n"}),
    ("B4 a literal variable reassigned from a glob", CHAIN,
     {"chain.tcl": "set f /work/face.tcl\nsource $f\nset f [lindex [glob /work/fixes/*.tcl] 0]\nsource $f\n", "face.tcl": "puts x\n"}),
    ("C2 config.mk $(wildcard) in a hook variable", "export PRE_DETAIL_PLACE_TCL = $(wildcard /work/fixes/*.tcl)\n", {}),
    ("D1 python runs openroad on a globbed file", CHAIN,
     {"chain.tcl": "exec python3 /work/gen.py\n",
      "gen.py": "import glob, subprocess\nfor f in glob.glob('/work/fixes/*'):\n    subprocess.call(['openroad', '-exit', f])\n"}),
    ("D2 a shell loop runs openroad on fixes/*", CHAIN,
     {"chain.tcl": "exec bash /work/go.sh\n", "go.sh": "for f in /work/fixes/*.tcl; do openroad -exit $f; done\n"}),
])
def test_a_run_time_file_choice_anywhere_reaches_everything(tmp_path, name, cfg, files):
    """round 4: the six false negatives -- a guarded fix the flow really runs, chosen at run time, must refuse"""
    k = _chained_kit(tmp_path, "k", cfg, dict(files, **{"fixes/ra.tcl": FIX}))
    assert [g.split(":")[0] for g in F.foreign_guards(k)] == ["fixes/ra.tcl"], name


def test_a_line_added_to_a_shipped_copy_gets_no_exemption(tmp_path):
    """round 4 F1 / F2: only lines the shipped text carries word for word are shipped mechanisms"""
    ship = (Path(__file__).resolve().parents[1] / "die_plan" / "face_flops_release.tcl").read_text()
    live = "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n"
    for added in ("\nset fl [glob /work/fixes/*.tcl]\nforeach f $fl {\n  source $f\n}\n",      # F2
                  "\nsource $::fx\n"):                                                          # F1
        k = _chained_kit(tmp_path, "k%d" % len(added), live, {"face_flops_release.tcl": ship + added, "fixes/ra.tcl": FIX})
        assert [g.split(":")[0] for g in F.foreign_guards(k)] == ["fixes/ra.tcl"]
    k = _chained_kit(tmp_path, "pristine", live, {"face_flops_release.tcl": ship, "fixes/ra.tcl": FIX})
    assert F.foreign_guards(k) == []                                       # the pristine copy reaches no fix


@pytest.mark.parametrize("path, line, dynamic", [
    ("a.tcl", "set n [expr {$x*2}]", False),                                # arithmetic, not a path pattern
    ("a.py", 'log("openroad exited with %d" % rc)', False),                 # a message, not a spawn
    ("a.py", "subprocess.run(['openroad', '-exit', str(K / 'flow.tcl')])", False),   # literal file argument
    ("a.sh", "echo \"openroad $f\"", False),                                # quoted text
    ("a.tcl", "set fh [open $p]; eval [read $fh]", True),
])
def test_dynamic_line_is_specific(path, line, dynamic):
    assert F.dynamic_line(Path(path), line) == dynamic


@pytest.mark.parametrize("path, line, dynamic", [
    # real shipped data globs from the hub's 130 kits: they select logs / libraries / databases, never code
    ("failfast_rules.py", 'for p in sorted(glob.glob(os.path.join(lg, "5_2_route*.log")), key=os.path.getmtime)[-1:]:', False),
    # round 5: a wildcard in the extension may match code (`*.lib*` matches x.lib.tcl): dynamic, unless the line is the
    # shipped text word for word (reachable() exempts those)
    ("corners.tcl", "foreach f [lsort [glob $L/asap7sc7p5t_*_RVT_${C}_nldm_*.lib*]] { read_liberty $f }", True),
    ("kwrs.tcl", "if {[llength [glob -nocomplain $::env(RESULTS_DIR)/*.odb]]} { puts x }", False),
    ("run_kit.sh", 'RG_O=$(ls -tr "$K"/run/results/asap7/*/base/1_*.v 2>/dev/null | head -1)', False),
    ("lec_async.sh", 'python3 - "$1" "${2:-all}" <<\'PYID\'', True),          # round 5: inline code runs too
    ("istations.tcl", 'if {![string match "*${inst}/*" $nm]} continue', False),
    ("corners.tcl", "if {[string match /OpenROAD-flow-scripts/* $f]} { continue }", False),   # a match pattern, no file list
    ("chain.tcl", "foreach f [exec ls /work/fixes/*.tcl] { source $f }", True),
    # what can select code is dynamic
    ("gen.py", "for f in glob.glob('/work/fixes/*'):", True),
    ("chain.tcl", "foreach f [glob /work/fixes/*.tcl] { source $f }", True),
    ("chain.tcl", "set fl [glob $pattern]", True),                         # opaque: no pattern to judge by
    ("config.mk", "export PRE_DETAIL_PLACE_TCL = $(wildcard /work/fixes/*.tcl)", True),
    ("go.sh", "for f in /work/fixes/*.tcl; do openroad -exit $f; done", True),
])
def test_only_a_choice_that_can_select_code_is_dynamic(path, line, dynamic):
    assert F.dynamic_line(Path(path), line) == dynamic


def test_a_launcher_starting_a_host_tool_by_variable_is_not_dynamic():
    """the runner's own `python3 -I "$S1F" apply "$K"` runs on the host, outside the flow; its path patterns still count"""
    line = 'if [ -n "$S1" ] && [ -f "$S1F" ]; then python3 -I "$S1F" apply "$K" || true; fi'
    assert F.dynamic_line(Path("run_kit.sh"), line, launcher=True) is False
    assert F.dynamic_line(Path("go.sh"), line) is True
    assert F.dynamic_line(Path("run_kit.sh"), "for f in /work/fixes/*.tcl; do x; done", launcher=True) is True


# ---------------------------------------------------------------- PR #18 round 5 (12-16): regex gaps, text turned into code
SHFIX = 'if [ -n "$OT_S1" ]; then exit 0; fi\necho ran\n'
PYFIX = 'import os, sys\nif os.environ.get("OT_S1"):\n    sys.exit(0)\nprint("ran")\n'


@pytest.mark.parametrize("name, files, fix", [
    ("N3 glob fixes/*.t?l", {"chain.tcl": "set h [lindex [glob /work/fixes/*.t?l] 0]\nsource $h\n"}, "fixes/ra.tcl"),
    ("N4 glob fixes/r*.tc*", {"chain.tcl": "set h [lindex [glob /work/fixes/r*.tc*] 0]\nsource $h\n"}, "fixes/ra.tcl"),
    ("N5 glob -directory fixes *.t?l", {"chain.tcl": "set h [lindex [glob -directory /work/fixes *.t?l] 0]\nsource $h\n"},
     "fixes/ra.tcl"),
    ("N7 sh python3 -c exec(open(f))", {"chain.tcl": "exec bash /work/go.sh\n",
     "go.sh": "python3 -c \"exec(open('/work/fixes/' + __import__('os').listdir('/work/fixes')[0]).read())\"\n"}, "fixes/ra.py"),
    ("N9 python listdir + runpy", {"chain.tcl": "exec python3 /work/gen.py\n",
     "gen.py": "import os, runpy\nfor f in os.listdir('/work/fixes'):\n    runpy.run_path('/work/fixes/' + f)\n"}, "fixes/ra.py"),
    ("N10 sh ls loop + bash $f", {"chain.tcl": "exec bash /work/go.sh\n",
     "go.sh": "for f in $(ls /work/fixes); do bash /work/fixes/$f; done\n"}, "fixes/ra.sh"),
    ("N11 tcl exec bash on a variable", {"chain.tcl": "set d /work/fixes\nforeach f [exec ls $d] {\n  exec bash $d/$f\n}\n"},
     "fixes/ra.sh"),
    ("N14 sh python3 - <<heredoc", {"chain.tcl": "exec bash /work/go.sh\n",
     "go.sh": "python3 - <<EOF\nimport os, runpy\nfor f in os.listdir('/work/fixes'): runpy.run_path('/work/fixes/' + f)\nEOF\n"},
     "fixes/ra.py"),
])
def test_round5_run_time_choices_are_caught(tmp_path, name, files, fix):
    body = {".tcl": FIX, ".sh": SHFIX, ".py": PYFIX}[Path(fix).suffix]
    k = _chained_kit(tmp_path, "k", CHAIN, dict(files, **{fix: body}))
    assert [g.split(":")[0] for g in F.foreign_guards(k)] == [fix], name


@pytest.mark.parametrize("name, files, guard_file", [
    ("D3 python writes a tcl from a text template", {
        "chain.tcl": "exec python3 /work/gen.py\nsource /work/out.tcl\n",
        "gen.py": "open('/work/out.tcl', 'w').write(open('/work/tmpl.txt').read())\n"}, "tmpl.txt"),
    ("E1 eval [read [open ...]] of an extensionless file", {
        "chain.tcl": "set fh [open /work/fixes/x]\neval [read $fh]\n"}, "fixes/x"),
])
def test_text_turned_into_code_scans_the_kits_text_files(tmp_path, name, files, guard_file):
    """the optional item of round 5: when reached code evals text or writes a code file, any text file can hold the guard"""
    k = _chained_kit(tmp_path, "k", CHAIN, dict(files, **{guard_file: FIX}))
    assert [g.split(":")[0] for g in F.foreign_guards(k)] == [guard_file], name
    # and without such a line, a text file that mentions OT_S1 is no code: nothing to refuse
    k = _chained_kit(tmp_path, "plain", CHAIN, {"chain.tcl": "puts x\n", guard_file: FIX})
    assert F.foreign_guards(k) == []


@pytest.mark.parametrize("line, code", [
    ("glob /work/fixes/*.t?l", True), ("glob /work/fixes/r*.tc*", True), ("glob /work/fixes/*.[tp]*", True),
    ("glob $L/asap7sc7p5t_*_RVT_${C}_nldm_*.lib", False), ("glob -nocomplain $d/*.odb", False),
    ("glob.glob(os.path.join(lg, '5_2_route*.log'))", False),
])
def test_selects_code_reads_wildcards_in_the_extension(line, code):
    assert F.selects_code(line) == code


def test_visible_inline_python_is_judged_not_assumed(tmp_path):
    """`python3 -c "CODE"` and a `python3 - <<END` heredoc run code that is RIGHT THERE: it is judged by the Python
    rules (a lec_async.sh-style heredoc that chooses nothing does not make the kit fall back to 'may run anything')"""
    assert F.dynamic_line(Path("go.sh"), 'python3 -c "print(1)"') is False
    assert F.dynamic_line(Path("go.sh"), "python3 -c \"exec(open('/work/fixes/' + f).read())\"") is True
    benign = ("python3 - \"$1\" \"${2:-all}\" <<'PYID'\nimport json, sys\nprint(json.dumps(sys.argv))\nPYID\n"
              "echo done\n")
    k = _chained_kit(tmp_path, "benign", CHAIN, {"chain.tcl": "exec bash /work/go.sh\n", "go.sh": benign,
                                                 "stray.tcl": FIX})          # nothing runs stray.tcl
    assert F.foreign_guards(k) == [] and "NOT REACHED" in F.scan(k)[1][0]


@pytest.mark.parametrize("line, dynamic", [
    ("import glob", False), ("from glob import glob", False),                   # an import chooses nothing
    ("for f in glob.glob('/work/fixes/*'):", True), ("for p in Path(d).rglob('*.tcl'):", True),
    ("x = glob.iglob(pat)", True),
    # rooted outside the kit: it cannot select a kit file (the real c1x5_a1 kit's COREGDS-PACK lookup)
    ("packs = sorted(glob.glob('/srv/opentallas-scratch*/claude/COREGDS-PACK'))", False),
    ("fixes = sorted(glob.glob('/work/fix*/run_me'))", True),
])
def test_python_chooses_files_by_calling_a_glob(line, dynamic):
    """round 5 calibration: `import glob` in a heredoc body made the real STREET-STRUCT c1x5_a1 kit fall back"""
    assert F.dynamic_line(Path("a.py"), line) == dynamic


# ---------------------------------------------------------------- PR #18 round 6 (12-16): symlinks, kit-root aliases, Python
def test_s1_a_fix_behind_a_symlinked_directory_is_read(tmp_path):
    """S1: KIT/fixes is a symlink to a directory elsewhere; the chain sources the fix by its literal name"""
    out = tmp_path / "elsewhere"
    out.mkdir()
    (out / "ra.tcl").write_text(FIX)
    k = _chained_kit(tmp_path, "k", CHAIN, {"chain.tcl": "source /work/fixes/ra.tcl\n"})
    os.symlink(out, k / "fixes")
    assert F.foreign_guards(k) == ["fixes/ra.tcl: " + SPELLINGS["canonical"].splitlines()[0]]
    os.symlink(k, k / "loop")                                  # a link loop is walked once, never forever
    assert F.foreign_guards(k) == ["fixes/ra.tcl: " + SPELLINGS["canonical"].splitlines()[0]]


@pytest.mark.parametrize("root, refused", [("/./work", True), ("//work", True), ("@K@", True), ("/srv/elsewhere", False)])
def test_r6_a_kit_rooted_glob_is_kit_rooted_however_spelled(tmp_path, root, refused):
    """R6: a glob added to a shipped hook copy, rooted at the kit under any spelling, selects kit files"""
    ship = Path(F._index()["icg_dont_touch.tcl"][0]).read_text()
    assert "source $ot_pg_helper\n" in ship                    # the premise of this test
    k = tmp_path / "k"
    k.mkdir()
    line = "set ot_pg_helper [lindex [glob %s/fixes/*] 0]\n" % root.replace("@K@", str(k))
    (k / "config.mk").write_text("export DESIGN_NAME = k\nexport PRE_CTS_TCL = /work/icg_dont_touch.tcl\n")
    (k / "icg_dont_touch.tcl").write_text(ship.replace("source $ot_pg_helper\n", line + "source $ot_pg_helper\n", 1))
    (k / "fixes").mkdir()
    (k / "fixes" / "ra.tcl").write_text(FIX)
    assert bool(F.foreign_guards(k)) == refused


@pytest.mark.parametrize("name, gen", [
    ("P2 a glob alias, then exec of the opened file",
     "import glob\nfind = glob.glob\nfor f in find('/work/fixes/*.py'):\n    code = open(f).read()\n    exec(code)\n"),
    ("P3 listdir, then exec on the next line",
     "import os\nfor f in os.listdir('/work/fixes'):\n    src = open('/work/fixes/' + f).read()\n    exec(src)\n"),
    ("P4 importlib.import_module of a listed name",
     "import os, sys, importlib\nsys.path.insert(0, '/work/fixes')\nfor f in os.listdir('/work/fixes'):\n"
     "    importlib.import_module(f[:-3])\n"),
])
def test_p_python_running_computed_code_reaches_everything(tmp_path, name, gen):
    k = _chained_kit(tmp_path, "k", CHAIN, {"chain.tcl": "exec python3 /work/gen.py\n", "gen.py": gen, "fixes/ra.py": PYFIX})
    assert [g.split(":")[0] for g in F.foreign_guards(k)] == ["fixes/ra.py"], name


@pytest.mark.parametrize("line, dynamic", [
    ("find = glob.glob", True), ("from glob import glob as g", True), ("exec(code)", True),
    ("importlib.import_module(name)", True), ("mod = __import__(name)", True),
    ("exec(open('/work/flow.py').read())", False),             # a literal file: an edge, not a choice
    ("json = __import__('json')", False), ("import glob", False),
])
def test_python_exec_import_and_glob_aliases(line, dynamic):
    assert F.dynamic_line(Path("a.py"), line) == dynamic


# ------------------------------------------------- FOREIGNGUARD-SCOPE (12-16): the scan reads EXECUTABLE KIT SOURCES
# The live FAIL_PREFLOOR of 2026-12-16 13:19, kit
# /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/t6rs_armB/gen/svc_hi_dsdv_svc_rs__t6_rs: the lane's own hand-written
# EVIDENCE_ONLY marker (extensionless, kit root, mode 664) quoted the runner's -e forwarding list IN PROSE, and the
# generated-code tier read that sentence as a hand-written fix script.  The middle line is the one the receipt names:
#   "EVIDENCE_ONLY: (OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and"
EVIDENCE_ONLY = (
    "EVIDENCE ONLY -- this kit is a record, not a build.\n"
    "\n"
    "  The knob could not be delivered any other way: run_kit.sh forwards only a fixed -e allowlist\n"
    "  (OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and\n"
    "  OT_GRT_LAYER_ADJ is not in it, so config.mk is the only route.\n")
# what opened the text tier in that kit, and has nothing to do with the marker: a reached hook that writes a .tcl at run
# time (the real kit's s81_vpw_bank.tcl:22 is `set f [open /work/vpw_bank_clock.tcl w]`)
WRITES_TCL = 'set f [open /work/vpw_bank_clock.tcl w]\nputs $f "puts hi"\nclose $f\n'


def test_fgs_the_live_false_refusal_a_marker_is_documentation_not_kit_code(tmp_path):
    """FOREIGNGUARD-SCOPE 12-16.  The marker is still a positive for every part of the old rule -- the token is there,
    on a line the tool's own reads() calls a read, in a kit whose reached code writes a .tcl -- and it is no longer a
    finding, because prose is not an executable kit source.  A sentence cannot skip a step."""
    k = _chained_kit(tmp_path, "evid", CHAIN, {"chain.tcl": WRITES_TCL, "EVIDENCE_ONLY": EVIDENCE_ONLY})
    marker = (k / "EVIDENCE_ONLY").read_text()
    assert F.reads(marker) == ["(OT_FLOW_TAG, OT_S1, OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and"]
    assert any(F.makes_code(k / "chain.tcl", ln) for ln in F.code_lines((k / "chain.tcl").read_text()))
    assert not os.access(k / "EVIDENCE_ONLY", os.X_OK) and not (k / "EVIDENCE_ONLY").suffix
    assert F.foreign_guards(k) == [] and F.main(["check", str(k)]) == 0


def test_fgs_the_same_kits_real_runner_still_refuses(tmp_path):
    """the negative of the pair: move the very same guard into the .tcl the flow SOURCES and the launcher still refuses
    the kit -- through the real LAUNCH_CHECK, exit 10, FAIL_PREFLOOR on disk."""
    k = _chained_kit(tmp_path, "real", CHAIN, {
        "chain.tcl": WRITES_TCL + "source /work/channel_reseat_a.tcl\n",
        "channel_reseat_a.tcl": FIX, "EVIDENCE_ONLY": EVIDENCE_ONLY})
    assert [g.split(":", 1)[0] for g in F.foreign_guards(k)] == ["channel_reseat_a.tcl"]
    r = subprocess.run(["bash", "-c", F.LAUNCH_CHECK.format(s1f='"%s"' % Path(F.__file__).resolve(), kit='"%s"' % k)
                        + "; echo LAUNCHED"], capture_output=True, text=True)
    assert r.returncode == 10 and "LAUNCHED" not in r.stdout
    assert "STAGE1-FOREIGN-GUARD" in (k / "FAIL_PREFLOOR").read_text()


def test_fgs_rule5_admits_the_template_the_code_reads_and_only_that(tmp_path):
    """rule 5 IS the change: with one writer in the kit, the template a reached code line names stays in scope and the
    note nothing names drops out.  Both files carry the same guard text, byte for byte."""
    k = _chained_kit(tmp_path, "tmpl", CHAIN, {
        "chain.tcl": "exec python3 /work/gen.py\nsource /work/out.tcl\n",
        "gen.py": "open('/work/out.tcl', 'w').write(open('/work/tmpl.in').read())\n",
        "tmpl.in": FIX, "NOTE": FIX})
    assert (k / "tmpl.in").read_text() == (k / "NOTE").read_text()
    assert [g.split(":", 1)[0] for g in F.foreign_guards(k)] == ["tmpl.in"]
    names = F.code_names((k / "gen.py").read_text())
    assert "tmpl.in" in names and "NOTE" not in names


def test_fgs_an_executable_fix_script_is_in_scope_without_any_writer(tmp_path):
    """rule 4: chmod +x is how a kit says 'this file is run'.  No writer anywhere, so the generated-code tier never
    opens; the execute bit alone has to put the hand-written fix in scope."""
    body = 'if [ -n "$OT_S1" ]; then exit 0; fi\not_channel_reseat t5\n'
    k = _chained_kit(tmp_path, "xbit", CHAIN, {"chain.tcl": "exec bash /work/fixes/reseat\n", "fixes/reseat": body})
    assert not any(F.makes_code(k / "chain.tcl", ln) for ln in F.code_lines((k / "chain.tcl").read_text()))
    assert F.foreign_guards(k) == []                        # mode 644, no suffix, no shebang: not a source
    (k / "fixes" / "reseat").chmod(0o755)
    assert [g.split(":", 1)[0] for g in F.foreign_guards(k)] == ["fixes/reseat"]


@pytest.mark.parametrize("fn, body, mode, scope", [
    ("fix.tcl", "reseat\n", 0o644, True),                   # 1 a flow code suffix
    ("fix.sh", "reseat\n", 0o644, True),
    ("config.mk", "export DESIGN_NAME = x\n", 0o644, True),  # 2 config.mk itself
    ("hook", "#!/bin/sh\nreseat\n", 0o644, True),           # 3 a shebang, whatever the name
    ("fix", "reseat\n", 0o755, True),                       # 4 the execute bit
    ("EVIDENCE_ONLY", EVIDENCE_ONLY, 0o664, False),         # the live false refusal
    ("NOTES.txt", EVIDENCE_ONLY, 0o644, False),
    ("stage1_fast.jsonl", '{"foreign_guards": ["OT_S1"]}\n', 0o644, False),
    ("flow.log", "STAGE1-FAST skip OT_S1\n", 0o644, False),
    ("blob", "\x7fELF\x00\x00 OT_S1\n", 0o755, False),      # executable, but not text: not a source either
])
def test_fgs_executable_source_is_the_stated_criterion(tmp_path, fn, body, mode, scope):
    """THE SCOPE RULE, rules 1-4, on real files: a reviewer who disagrees argues with this table"""
    p = tmp_path / fn
    p.write_bytes(body.encode("latin-1"))
    p.chmod(mode)
    assert F.executable_source(p, fn, fn, set()) is scope


def test_fgs_a_scan_that_found_no_source_refuses_instead_of_passing(tmp_path):
    """THE VACUOUS-CHECK RULE: scoping that examined NOTHING must not come back as 'no foreign guard'."""
    k = tmp_path / "docs_only"
    (k / "run").mkdir(parents=True)
    (k / "EVIDENCE_ONLY").write_text(EVIDENCE_ONLY)
    assert [g for g in F.foreign_guards(k) if "NO EXECUTABLE KIT SOURCE" in g]
    assert F.main(["check", str(k)]) == 3
    sizes = []
    refuse, record = F.scan(k, sizes)
    assert sizes == [] and len(refuse) == 1


def test_fgs_the_check_reports_the_size_of_every_input_per_input(tmp_path, capsys):
    """THE VACUOUS-CHECK RULE: the size of what was examined, per INPUT, measured against the files on disk."""
    k = _chained_kit(tmp_path, "sz", CHAIN, {"chain.tcl": WRITES_TCL, "EVIDENCE_ONLY": EVIDENCE_ONLY})
    sizes = []
    F.scan(k, sizes)
    byfile = {s["file"]: s for s in sizes}
    assert set(byfile) == {"config.mk", "chain.tcl"}        # the marker was not examined, and does not claim to be
    for rel, s in byfile.items():
        p = k / rel
        assert s["bytes"] == p.stat().st_size > 0           # the real file, not a number this test remembers
        assert s["code_lines"] == len(F.code_lines(p.read_text())) > 0
    assert F.main(["check", str(k)]) == 0
    out = capsys.readouterr().out
    for rel, s in byfile.items():
        assert "STAGE1-FAST SCANNED %s scope=source live=1 bytes=%d code_lines=%d" % (
            rel, s["bytes"], s["code_lines"]) in out
    assert "STAGE1-FAST SCANNED 2 input(s)" in out


# ---------------------------------------------- PR #106 review (12-16): a glob / directory read names no file, and must still scope
# Reproduced against foreign_guards: a hand fix with no suffix, mode 644 and no shebang, reached by
# `foreach f [glob /work/fixes/*] { source $f }`, was refused on main and launched on the narrowed head, because rule 5
# admitted a file only when a reached line NAMED it as a token.  The glob's own pattern is now the scope.
def _names(k):
    return [g.split(":", 1)[0] for g in F.foreign_guards(k)]


def test_fgs_a_hand_fix_sourced_through_a_directory_glob_still_refuses(tmp_path):
    """review kit 1: extensionless, mode 644, no shebang, `source $f` over `glob /work/fixes/*`"""
    k = _chained_kit(tmp_path, "glob1", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f [glob /work/fixes/*] {\n  source $f\n}\n",
        "fixes/reseat": FIX, "EVIDENCE_ONLY": EVIDENCE_ONLY})
    assert not os.access(k / "fixes" / "reseat", os.X_OK) and not (k / "fixes" / "reseat").suffix
    assert _names(k) == ["fixes/reseat"]
    assert F.main(["check", str(k)]) == 3


def test_fgs_a_hand_fix_eval_read_over_a_glob_still_refuses(tmp_path):
    """review kit 2: `eval [read [open $f]]` over `glob /work/*.fix`, file a.fix.  The marker beside it, carrying the
    same token and matched by no pattern, stays out: the glob's own pattern is the scope, not the whole kit"""
    k = _chained_kit(tmp_path, "glob2", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f [glob /work/*.fix] {\n  eval [read [open $f]]\n}\n",
        "a.fix": FIX, "EVIDENCE_ONLY": EVIDENCE_ONLY, "NOTE": FIX})
    assert _names(k) == ["a.fix"]


def test_fgs_a_glob_that_matches_nothing_in_the_kit_admits_nothing(tmp_path):
    """the narrowing survives a glob: a kit with a glob over *.fix and a prose marker is still not refused for the marker"""
    k = _chained_kit(tmp_path, "glob3", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f [glob /work/*.fix] {\n  eval [read [open $f]]\n}\n",
        "EVIDENCE_ONLY": EVIDENCE_ONLY, "NOTE": FIX})
    assert _names(k) == []


def test_fgs_the_glob_may_sit_on_another_line_than_the_read(tmp_path):
    k = _chained_kit(tmp_path, "glob4", CHAIN, {
        "chain.tcl": WRITES_TCL + "set fs [glob /work/fixes/*]\nforeach f $fs {\n  eval [read [open $f]]\n}\n",
        "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_a_directory_listing_scopes_like_a_glob(tmp_path):
    k = _chained_kit(tmp_path, "glob5", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f [lsort [glob -directory /work/fixes *]] {\n  eval [read [open $f]]\n}\n",
        "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


@pytest.mark.parametrize("line, want", [
    ("foreach f [glob /work/fixes/*] { source $f }", {"fixes/*"}),
    ("foreach f [glob /work/*.fix] { eval [read [open $f]] }", {"*.fix"}),
    ("foreach f [glob fixes/a?.tcl] {", {"fixes/a?.tcl"}),
    ("for f in /work/fixes/*; do . $f; done", {"fixes/*"}),
    ("for p in os.listdir('/work/fixes'):", {"fixes/*"}),
    ("expr {$a * $b}", set()),
    ("set n [expr {$w*h}]", set()),                         # arithmetic, a name char on one side: not a pattern
    ("regsub {s*export} $x y", set()),                      # a regexp is not a path or a listing                              # a bare wildcard on a line that lists nothing
    ("# foreach f [glob /work/fixes/*] { source $f }", set()),   # a comment is not a code line
    ("set x [glob /tmp/elsewhere/*]", set()),               # outside the kit
    ("source /work/fixes/x.tcl", set()),                    # a static name is code_names' job, not a pattern
])
def test_fgs_code_globs_table(line, want):
    assert F.code_globs(line + "\n") == want


def test_fgs_code_names_reads_code_lines_only_and_both_path_forms():
    """review: the inert mutations of code_names -- raw lines instead of code lines, and each path-suffix variant"""
    names = F.code_names("# source /work/NOTE\nsource /work/fixes/x\n")
    assert "NOTE" not in names and "work/NOTE" not in names               # a full-line comment names nothing
    assert {"work/fixes/x", "x", "fixes/x"} <= names                       # the token, its last segment, its kit-relative form


def test_fgs_a_template_named_only_by_a_file_outside_the_kit_is_scanned(tmp_path):
    """review: the `outside` contribution to rule 5.  The kit's own code only SOURCES an absolute path outside the kit
    and writes a .tcl (so the text tier opens); the template is named by the outside file alone."""
    out = tmp_path / "shared_gen.tcl"
    out.write_text("eval [read [open /work/tmpl.in]]\n")
    k = _chained_kit(tmp_path, "outside", CHAIN, {"chain.tcl": WRITES_TCL + "source %s\n" % out, "tmpl.in": FIX, "NOTE": FIX})
    assert _names(k) == ["tmpl.in"]


def test_fgs_the_receipt_carries_what_was_scanned(tmp_path):
    """review: both receipt fields.  apply() and check() write `scanned`, per input, measured against the file on disk"""
    k = _chained_kit(tmp_path, "rcpt", CHAIN, {"chain.tcl": "source /work/channel_reseat_a.tcl\n", "channel_reseat_a.tcl": FIX})
    assert F.main(["check", str(k)]) == 3
    rec = json.loads((k / F.RECEIPT).read_text().splitlines()[-1])
    assert rec["check"] == "refused" and rec["scanned"]
    assert {s["file"] for s in rec["scanned"]} == {"config.mk", "chain.tcl", "channel_reseat_a.tcl"}
    for s in rec["scanned"]:
        assert s["bytes"] == (k / s["file"]).stat().st_size > 0 and s["scope"] == "source"
    k2 = _chained_kit(tmp_path, "rcpt2", CHAIN, {"chain.tcl": "source /work/channel_reseat_a.tcl\n", "channel_reseat_a.tcl": FIX})
    assert F.main(["apply", str(k2)]) == 3
    rec = json.loads((k2 / F.RECEIPT).read_text().splitlines()[-1])
    assert {s["file"] for s in rec["scanned"]} >= {"config.mk", "chain.tcl", "channel_reseat_a.tcl"}


def test_fgs_a_glob_in_a_file_outside_the_kit_scopes_too(tmp_path):
    """the outside file globs the directory; the kit's own code only sources it and writes a .tcl"""
    out = tmp_path / "shared_loader.tcl"
    out.write_text("foreach f [glob /work/fixes/*] {\n  eval [read [open $f]]\n}\n")
    k = _chained_kit(tmp_path, "outglob", CHAIN, {"chain.tcl": WRITES_TCL + "source %s\n" % out, "fixes/reseat": FIX, "NOTE": FIX})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_a_relative_glob_is_matched_on_the_file_name_too(tmp_path):
    """a pattern without a directory (the flow's working directory is not the kit root) matches a nested file by its name"""
    k = _chained_kit(tmp_path, "relglob", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f [glob ab*.fix] {\n  eval [read [open $f]]\n}\n",
        "sub/abc.fix": FIX, "NOTE": FIX})
    assert _names(k) == ["sub/abc.fix"]


# ---------------------------------------------- PR #106 re-review (12-17): the directory or the file name lives in a variable
def test_fgs_a_glob_over_a_directory_held_in_a_variable_still_refuses(tmp_path):
    """re-review repro: `set d /work/fixes; foreach f [glob $d/*] { source $f }` was refused on main, launched on the head"""
    k = _chained_kit(tmp_path, "var1", CHAIN, {
        "chain.tcl": WRITES_TCL + "set d /work/fixes\nforeach f [glob $d/*] { source $f }\n",
        "fixes/reseat": FIX, "EVIDENCE_ONLY": EVIDENCE_ONLY})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_a_variable_directory_the_file_does_not_resolve_admits_every_text_file(tmp_path):
    """the directory comes from the environment: it may be anything, so the glob's pattern is `*` -- generous on purpose,
    being scanned costs nothing and not being scanned costs a skipped fix"""
    k = _chained_kit(tmp_path, "var2", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f [glob $::env(FIXDIR)/*] { source $f }\n", "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_a_file_name_built_from_a_variable_still_refuses(tmp_path):
    """`${n}_fix` and `[file join /work/fixes $n]`: the name is computed, the directory and the suffix are not"""
    k = _chained_kit(tmp_path, "var3", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach n {a b} { source /work/fixes/${n}_fix }\n", "fixes/a_fix": FIX, "fixes/NOTE": FIX})
    assert _names(k) == ["fixes/a_fix"]
    k = _chained_kit(tmp_path, "var4", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach n {a b} { source [file join /work/fixes $n] }\n", "fixes/a": FIX, "NOTE": FIX})
    assert _names(k) == ["fixes/a"]


def test_fgs_a_bare_variable_names_no_path_and_admits_nothing(tmp_path):
    """the narrowing survives: `source $f` and `[glob ...]` with a bare variable argument admit nothing by themselves"""
    k = _chained_kit(tmp_path, "var5", CHAIN, {
        "chain.tcl": WRITES_TCL + "foreach f $files { source $f }\n", "EVIDENCE_ONLY": EVIDENCE_ONLY, "NOTE": FIX})
    assert _names(k) == []


def test_fgs_python_computed_names_admit_every_text_file(tmp_path):
    """round 3: a file name a PYTHON line builds with os.path.join is not resolved, so the fallback scans every text file
    (it was a stated limit; main refused this kit)"""
    k = _chained_kit(tmp_path, "var6", CHAIN, {
        "chain.tcl": "exec python3 /work/gen.py\nsource /work/out.tcl\n",
        "gen.py": "import os, sys\nn = sys.argv[1]\nopen('/work/out.tcl', 'w').write(open(os.path.join('/work/tmpl', n)).read())\n",
        "tmpl/x": FIX})
    assert _names(k) == ["tmpl/x"]


def test_fgs_python_fstring_glob_admits_every_text_file(tmp_path):
    k = _chained_kit(tmp_path, "fstr", CHAIN, {
        "chain.tcl": "exec python3 /work/gen.py\nsource /work/out.tcl\n",
        "gen.py": "import glob\nd = 'fixes'\nfor f in glob.glob(f'/work/{d}/*'):\n    open('/work/out.tcl', 'a').write(open(f).read())\n",
        "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_cd_then_for_star_admits_every_text_file(tmp_path):
    """`cd /work/fixes; for f in *; do . $f; done`: no line names a file"""
    k = _chained_kit(tmp_path, "cdstar", CHAIN, {
        "chain.tcl": WRITES_TCL + "exec sh /work/run.sh\n",
        "run.sh": "cd /work/fixes\nfor f in *; do . $f; done\n", "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


def _shipped(name):
    return next(Path(F.__file__).resolve().parents[2].glob("tools/*/" + name))


@pytest.mark.parametrize("name", ["env_provenance.py", "kit_contract.py"])
def test_fgs_a_kit_copied_shipped_tool_with_os_path_join_does_not_open_the_fallback(tmp_path, name):
    """round 4, the 18-kit sample shape: generated kits carry byte-identical copies of these tools; their os.path.join lines are
    not a loader.  The prose marker must stay out of scope (the 12-16 false refusal)."""
    src = _shipped(name).read_text()
    k = _chained_kit(tmp_path, "copy_" + name[:3], CHAIN, {
        "chain.tcl": WRITES_TCL + "exec python3 /work/%s\n" % name, name: src, "EVIDENCE_ONLY": EVIDENCE_ONLY, "NOTE": FIX})
    assert _names(k) == []
    sizes = []
    F.scan(k, sizes)
    assert not any(s["fallback"] for s in sizes)


def test_fgs_an_outside_shipped_tool_unchanged_opens_no_globs_or_fallback(tmp_path):
    """the same exemption for a file outside the kit that reached code sources by absolute path"""
    src = _shipped("kit_contract.py")
    k = _chained_kit(tmp_path, "outship", CHAIN, {"chain.tcl": WRITES_TCL + "source %s\n" % src, "EVIDENCE_ONLY": EVIDENCE_ONLY, "NOTE": FIX})
    sizes = []
    F.scan(k, sizes)
    if any(s["scope"] == "outside" for s in sizes):                      # only when reached code treats it as a loadable source
        assert _names(k) == []


STALE_KIT = Path(__file__).resolve().parent / "fixtures" / "stale_kit"


def _stale_files():
    """{kit file name: text}; `<kit>__name.txt` is `name` of that kit (two kits carry their own stale signoff.py / kit_contract.py)"""
    return {p.name[:-4].split("__")[-1]: p.read_text() for p in sorted(STALE_KIT.glob("*.txt"))}


def test_fgs_a_real_stale_generated_kit_tool_set_plus_the_prose_marker_still_launches(tmp_path):
    """round 4, measured on 18 real hub kits: generated kits carry OLDER copies of the flow tools (bytes differ from the shipped
    ones, so a hash skip cannot help) and kit scripts with `*` arithmetic, regexes and computed paths.  These files are copied
    unchanged from S81-DSDV-PREFLOOR/nativeRF1Cold1217_nh/gen/dsdv_slice_lepe_nh_mus_C__t1, S81-OVFSTOP-10/codex1217/cluster/place1 (stale
    signoff.py, kit_contract.py: they name /work in prefix-strips) and S81-ENG-RR/e-source-spread-1208 (lec_async.sh) (stored as .txt so the shipped-tool
    index does not see them).  With the writer tier open and the 12-16 prose marker added the kit must launch."""
    files = _stale_files()
    assert len(files) == 10 and {"signoff.py", "kit_contract.py", "lec_async.sh"} <= set(files)
    chain = WRITES_TCL + "".join("source /work/%s\n" % n for n in files if n.endswith(".tcl")) + \
        "".join("exec python3 /work/%s\n" % n for n in files if n.endswith(".py")) + "exec sh /work/lec_async.sh\n"
    k = _chained_kit(tmp_path, "stale", CHAIN, dict(files, **{"chain.tcl": chain, "EVIDENCE_ONLY": EVIDENCE_ONLY, "NOTE": FIX}))
    for n in files:                                                 # none of them is a byte copy of a shipped tool
        assert not F.shipped_identical(k / n), n
    sizes = []
    F.scan(k, sizes)
    assert any(s["scope"] == "source" and s["file"] == "kit_modes.py" for s in sizes)
    assert _names(k) == []
    assert not any(s["fallback"] for s in sizes)


def test_fgs_the_stale_tool_set_does_not_hide_a_real_loader(tmp_path):
    chain = WRITES_TCL + "".join("source /work/%s\n" % n for n in _stale_files() if n.endswith(".tcl")) + "exec sh /work/load.sh\n"
    k = _chained_kit(tmp_path, "stale2", CHAIN, dict(_stale_files(), **{
        "chain.tcl": chain, "load.sh": "cd /work/fixes\nfor f in *; do . $f; done\n", "fixes/reseat": FIX, "NOTE": FIX}))
    assert "fixes/reseat" in _names(k)


@pytest.mark.parametrize("text, want", [
    ('p = Path(kit) / w[len("/work/"):]\n', False),                      # a bare /work prefix strip (stale signoff.py)
    ('p = Path(kd) / value.replace("/work/", "", 1)\n', False),         # (stale kit_contract.py)
    ('if not all(hook=="/work/"+n or "source /work/"+n in hooktext for n in names):\n', False),
    ('for f in os.listdir(os.environ["FIXDIR"]):\n', True),             # main refused: an environment-derived directory counts
    ('d = os.environ.get("FIXDIR")\nfor f in os.listdir(d):\n', True),
    ('for f in glob.glob(os.path.join(d, "*")):\n', False),             # a name `d` we know nothing about: a stated limit below
    ('d = os.environ.get("X")\nprint(d)\nfor f in os.listdir("/work/fixes"):\n', False),
    ('for f in glob.glob(os.path.join(os.environ["D"], "fixes", "*")):\n', True),
    ('open(os.path.join("/work", n)).read()\n', True),
])
def test_fgs_reads_unnamed_needs_a_reading_word_with_the_work_path_or_an_env_dir(text, want):
    assert bool(F.reads_unnamed(text)) is want


@pytest.mark.parametrize("line, want", [
    ("set i [lsearch -glob $names *s]", set()),                  # a pattern over a list
    ("def f(*args, **kw): return find(**kw)", set()),
    ("g = lambda *a: walk(*a)", set()),
    ("for f in sorted((k / 'rtl').rglob('*')):", set()),         # Python listing of a directory not tied to /work
    ("for f in glob.glob(os.path.join(root, '*', 'base')):", set()),
    ("for f in sorted(Path('/work/fixes').rglob('*')):", {"*", "fixes/*"}),
    ("foreach f [glob *] { source $f }", {"*"}),                 # Tcl: unchanged
])
def test_fgs_code_globs_noise_table(line, want):
    assert F.code_globs(line + "\n") == want


PY_HEAD = "import os, sys, glob\nfrom pathlib import Path\n"
PY_LOADERS = {                     # every one is refused on main; round 7: a Python loader that assigns a /work literal or reads the environment
    "listdir_var": "d = '/work/fixes'\nfor n in os.listdir(d):\n    exec(open(os.path.join(d, n)).read())\n",
    "walk_var": "d = '/work/fixes'\nfor r, ds, fs in os.walk(d):\n    for n in fs:\n        exec(open(os.path.join(r, n)).read())\n",
    "path_glob_var": "d = '/work/fixes'\nfor p in Path(d).glob('*'):\n    exec(p.read_text())\n",
    "glob_join_var": "d = \"/work/fixes\"\nfor p in glob.glob(os.path.join(d, '*')):\n    exec(open(p).read())\n",
    "rglob_path_var": "d = Path('/work/fixes')\nfor p in d.rglob('*'):\n    exec(p.read_text())\n",
    "glob_plain_var": "d = '/work/fixes'\nfor p in glob.glob(d + '/*'):\n    exec(open(p).read())\n",
    "join_assigned_var": "d = os.path.join('/work', 'fixes')\nfor n in os.listdir(d):\n    exec(open(os.path.join(d, n)).read())\n",
    "chained_literal": "base = Path('/work')\nd = base / 'fixes'\nfor p in d.glob('*'):\n    exec(p.read_text())\n",
    "chained_join": "base = '/work'\nd = os.path.join(base, 'fixes')\nfor n in os.listdir(d):\n    exec(open(os.path.join(d, n)).read())\n",
    "env_var_no_work": "d = os.environ.get('FIXDIR')\nfor n in os.listdir(d):\n    exec(open(os.path.join(d, n)).read())\n",
    "env_direct": "for n in os.listdir(os.environ['FIXDIR']):\n    exec(open(n).read())\n",
    "argv_scandir": "for e in os.scandir(sys.argv[1]):\n    exec(open(e.path).read())\n",
}


@pytest.mark.parametrize("name", sorted(PY_LOADERS))
def test_fgs_a_python_loader_main_refused_is_still_refused(tmp_path, name):
    k = _chained_kit(tmp_path, "pyl_" + name, CHAIN, {
        "chain.tcl": WRITES_TCL + "exec python3 /work/l.py\n", "l.py": PY_HEAD + PY_LOADERS[name], "fixes/reseat": FIX})
    assert "fixes/reseat" in _names(k)


def test_fgs_a_python_literal_assignment_is_substituted_into_later_uses_only(tmp_path):
    lines = F._py_literals_substituted(F.code_lines("d = '/work/fixes'\nx = os.listdir(d)\ny = os.listdir(kd)\nd2 = d\n"))
    assert lines[1] == "x = os.listdir('/work/fixes')" and lines[2] == "y = os.listdir(kd)"
    lines = F._py_literals_substituted(F.code_lines("d = os.path.join('/work', 'fixes')\nglob.glob(d + '/*')\n"))
    assert lines[1] == "glob.glob('/work/fixes' + '/*')"
    # a name never assigned a /work literal stays a name (the stale kit_contract.py: `kd.glob('*')` with kd a parameter)
    assert F._py_literals_substituted(F.code_lines("def f(kd):\n    return kd.glob('*')\n"))[1].strip() == "return kd.glob('*')"


@pytest.mark.parametrize("body", [
    "d = sys.argv[1]\nfor n in os.listdir(d):\n    exec(open(os.path.join(d, n)).read())\n",
    "run = sys.argv[1:]\nfor n in os.listdir('.'):\n    exec(open(n).read())\n",
    "def load(kd):\n    for p in Path(kd).glob('*'):\n        exec(p.read_text())\n",
])
def test_fgs_the_python_launch_limits_are_pinned(tmp_path, body):
    """PR #106 follow-up: the three shapes main refused that this rule cannot tell from the stale tools' own listings (see the
    LIMITS paragraph of _py_literals_substituted); pinned so a change is noticed, not decided by accident"""
    k = _chained_kit(tmp_path, "lim", CHAIN, {
        "chain.tcl": WRITES_TCL + "exec python3 /work/l.py\n", "l.py": PY_HEAD + body, "fixes/reseat": FIX})
    assert "fixes/reseat" not in _names(k)


def test_fgs_python_listing_of_a_variable_directory_is_a_stated_limit(tmp_path):
    """STATED LIMIT (rounds 5-7, narrowed): a directory held in a variable that is NOT assigned a /work literal or an environment
    value in the file (a parameter, `kd`, an argv slice) cannot be told from the stale tools' own listings (kit_contract.py does
    exactly this); it is not scanned.  A /work literal assignment and an environment value ARE resolved (tests above)."""
    k = _chained_kit(tmp_path, "pylimit", CHAIN, {
        "chain.tcl": "exec python3 /work/gen.py\nsource /work/out.tcl\n",
        "gen.py": "import sys\nfrom pathlib import Path\nd = Path(sys.argv[1])\ntext = ''.join(p.read_text() for p in d.glob('*'))\nopen('/work/out.tcl', 'w').write(text)\n",
        "fixes/reseat": FIX})
    assert _names(k) == []


def test_fgs_a_format_built_python_path_still_refuses(tmp_path):
    """`glob.glob('/work/{}/*'.format(d))` was refused on main; dropping `.format(` had launched it (round 4)"""
    k = _chained_kit(tmp_path, "fmt", CHAIN, {
        "chain.tcl": "exec python3 /work/gen.py\nsource /work/out.tcl\n",
        "gen.py": "import glob\nfor f in glob.glob('/work/{}/*'.format('fixes')):\n    open('/work/out.tcl', 'a').write(open(f).read())\n",
        "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_a_modified_copy_of_a_shipped_tool_is_not_exempt(tmp_path):
    src = _shipped("env_provenance.py").read_text() + "\nopen(os.path.join('/work', sys.argv[1]))\n"
    k = _chained_kit(tmp_path, "modcopy", CHAIN, {
        "chain.tcl": WRITES_TCL + "exec python3 /work/env_provenance.py\n", "env_provenance.py": src, "NOTE": FIX})
    assert _names(k) == ["NOTE"]


def test_fgs_a_kit_script_with_os_path_join_but_no_work_or_writer_context_does_not_trigger(tmp_path):
    k = _chained_kit(tmp_path, "noctx", CHAIN, {
        "chain.tcl": WRITES_TCL + "exec python3 /work/h.py\n", "h.py": "import os\nopen(os.path.join('a', 'b'))\n",
        "NOTE": FIX})
    # h.py is a kit script: it names no /work and writes nothing, so its join is not a loader of unnamed files
    assert _names(k) == []


def test_fgs_the_fallback_names_the_line_that_opened_it_in_the_receipt(tmp_path):
    k = _chained_kit(tmp_path, "rcptfb", CHAIN, {
        "chain.tcl": WRITES_TCL + "exec sh /work/run.sh\n",
        "run.sh": "cd /work/fixes\nfor f in *; do . $f; done\n", "fixes/reseat": FIX})
    sizes = []
    refuse, record = F.scan(k, sizes)
    assert {s["file"]: s["fallback"] for s in sizes}["run.sh"] == "for f in *; do . $f; done"
    assert any("run.sh" in r and "for f in *" in r for r in record)
    assert F.main(["check", str(k)]) == 3
    rec = json.loads((k / F.RECEIPT).read_text().splitlines()[-1])
    assert any(s.get("fallback") for s in rec["scanned"])


def test_fgs_an_outside_loader_with_unnamed_reads_admits_every_text_file(tmp_path):
    out = tmp_path / "shared_loader2.tcl"
    out.write_text("cd /work/fixes\nfor f in *; do . $f; done\n")
    k = _chained_kit(tmp_path, "outfall", CHAIN, {"chain.tcl": WRITES_TCL + "source %s\n" % out, "fixes/reseat": FIX})
    assert _names(k) == ["fixes/reseat"]


def test_fgs_the_fallback_does_not_widen_a_kit_that_names_static_paths(tmp_path):
    k = _chained_kit(tmp_path, "static", CHAIN, {
        "chain.tcl": WRITES_TCL + "set n [expr {$a * $b}]\nsource /work/a.fix\n", "a.fix": FIX, "NOTE": FIX})
    assert _names(k) == ["a.fix"]


@pytest.mark.parametrize("text, want", [
    ("cd /work/fixes\nfor f in *; do . $f; done\n", True),
    ("cd d\nfor f in a *; do . $f; done\n", True),
    ("(cd /work/fixes; for f in *; do . $f; done)\n", True),
    ("for f in /work/a *; do . $f; done\n", True),               # the line itself names /work
    ("for f in *; do . $f; done\n", False),                    # no cd, no /work: a loop over the working directory of a tool
    ("glob.glob('/work/{}/*'.format(d))\n", True),            # .format( pinned (main refuses it)
    ("print('{}/*'.format(d), open(os.path.join(a, b)))\n", False),   # no /work on the line
    ("for f in /work/fixes/*; do . $f; done\n", False),
    ("glob.glob(f'/work/{d}/*')\n", True),
    ("open(os.path.join('/work', n))\n", True),
    ("open('/work/' + n)\n", True),
    ("open('/work/%s' % n)\n", True),
    ("open('/work/a.txt')\n", False),
    ("x = os.path.join('a', 'b')\n", False),            # joins, reads nothing
    ("# for f in *; do . $f; done\n", False),
    ("set n [expr {$a * $b}]\n", False),
])
def test_fgs_reads_unnamed_table(text, want):
    assert bool(F.reads_unnamed(text)) is want


def test_fgs_receipt_scope_labels_named_text_and_outside(tmp_path):
    """round 3: pin the two scope labels this PR adds"""
    out = tmp_path / "shared_gen.tcl"
    out.write_text("eval [read [open /work/tmpl.in]]\n")
    k = _chained_kit(tmp_path, "scopes", CHAIN, {"chain.tcl": WRITES_TCL + "source %s\n" % out, "tmpl.in": FIX})
    sizes = []
    F.scan(k, sizes)
    by = {s["file"]: s["scope"] for s in sizes}
    assert by["tmpl.in"] == "named-text" and by[str(out)] == "outside" and by["chain.tcl"] == "source"


@pytest.mark.parametrize("text, want", [
    ("set d /work/fixes\nforeach f [glob $d/*] { source $f }\n", {"fixes/*"}),
    ("d=/work/fixes\nfor f in $d/*; do . $f; done\n", {"fixes/*"}),
    ("foreach f [glob $d/*] { source $f }\n", {"*"}),
    ("source /work/fixes/${n}_fix\n", {"fixes/*_fix"}),
    ("source [file join /work/fixes $n]\n", {"fixes/*"}),
    ("foreach f [glob [file join /work/fixes *]] { x }\n", {"fixes/*"}),
    ("source $f\n", set()),
])
def test_fgs_code_globs_variables_table(text, want):
    assert F.code_globs(text) == want


def test_fgs_a_file_with_thousands_of_path_constants_scans_fast():
    """one pass per line, not one regex per tracked name: 5,000 /work constants used 3 s per 400 before; must be < 2 s"""
    import time
    body = "".join("p%d = '/work/d%d'\nq%d = os.path.join(p%d, 'x')\n" % (i, i, i, i) for i in range(2500))
    body += "".join("print(os.listdir(p%d))\n" % i for i in range(0, 2500, 5))
    t0 = time.time()
    lines = F._py_literals_substituted(F.code_lines(body))
    assert time.time() - t0 < 2.0
    assert "print(os.listdir('/work/d5'))" in lines and "q7 = os.path.join(p7, 'x')" in lines
    t0 = time.time()
    F.code_globs(body)
    F.reads_unnamed(body)
    assert time.time() - t0 < 4.0


# PR #277 review: the substitution rule pinned input by input (an independent differential showed old == new; these make the
# guards of PY_NAME -- not after a word char, `.` / `$`, a quote or `/`; not an assignment target `=` but `==` is -- red when loosened)
_SUBST_SETUP = "d = '/work/fixes'"


@pytest.mark.parametrize("line, want", [
    ("os.listdir(d)", "os.listdir('/work/fixes')"),
    ("print(d, d)", "print('/work/fixes', '/work/fixes')"),
    ("os.listdir(d2)", "os.listdir(d2)"),                           # a name that is a prefix of another
    ("x.d.glob('*')", "x.d.glob('*')"),                             # attribute access
    ("base.d", "base.d"),
    ("print('d')", "print('d')"),                                   # a name inside a string: the quote guard
    ('print("d")', 'print("d")'),
    ("f'{d}/x'", "f'{'/work/fixes'}/x'"),                           # an f-string field is a use
    ("f(d=d)", "f(d='/work/fixes')"),                               # a keyword is not a use, its value is
    ("d\u00e9 = 1", "d\u00e9 = 1"),                                 # a unicode identifier is one token
    ("\u00e9d = 1", "\u00e9d = 1"),
    ("d = d + '/x'", "d = '/work/fixes' + '/x'"),                   # assignment and use on one line: the target stays
    ("d == 1", "'/work/fixes' == 1"),                               # == is a comparison, a use
    ("d != 1", "'/work/fixes' != 1"),
    ("d += 1", "'/work/fixes' += 1"),
    ("x == d", "x == '/work/fixes'"),
    ("echo $d", "echo $d"),                                         # a shell variable
    ("os.listdir(x/d)", "os.listdir(x/d)"),                         # a path component
    ("os.listdir('/work/d')", "os.listdir('/work/d')"),             # the literal contains the name
    ("1d", "1d"), ("d1", "d1"), ("_d", "_d"), ("d_", "d_"),         # word characters either side
])
def test_fgs_python_substitution_edge_table(line, want):
    assert F._py_literals_substituted([_SUBST_SETUP, line])[1] == want


@pytest.mark.parametrize("setup, line, want", [
    (["d = '/work/fixes'", "e = os.path.join(d, 'x')"], "os.listdir(e)", "os.listdir('/work/fixes/x')"),   # chain order
    (["s = '/work/my dir'"], "os.listdir(s)", "os.listdir('/work/my dir')"),                                 # a space
    ([r"b = '/work/a\\b'"], "os.listdir(b)", r"os.listdir('/work/a\\b')"),                                  # a backslash
    (["a = '/work'; d = os.path.join(a,'fixes')"], "os.listdir(d)", "os.listdir(d)"),                        # known limit: a same-line chain
])
def test_fgs_python_substitution_chain_table(setup, line, want):
    assert F._py_literals_substituted(setup + [line])[-1] == want


def test_gunit_trial_removes_old_pg_skip_and_keeps_place_mandatory(tmp_path):
    k = _kit(tmp_path)
    hook = k / 'pg_macro_reach.tcl'
    original = hook.read_text()
    assert 'pg_macro_reach.tcl:place' in F.apply(k)['applied']
    (k / 'config.mk').write_text('export DESIGN_NAME = ot_x__t1\nexport OT_GUNIT_BF_PG = 1\n')
    for _ in range(2):
        assert 'pg_macro_reach.tcl:place' not in F.apply(k)['applied']
        assert hook.read_text() == original


@pytest.mark.parametrize("legacy", [False, True])
def test_explicit_balance_keep_restores_only_generated_skips(tmp_path, legacy):
    k = _kit(tmp_path)
    bal = {n: (k / n).read_bytes() for n, (_, _, group) in F.HOOKS.items() if group == "balance"}
    F.apply(k, balance="skip")
    for n, body in bal.items():
        f = k / n
        if legacy:
            f.write_bytes(F.guard(n, F.HOOKS[n][1]).encode() + body)
        os.link(f, tmp_path / n)
    guarded = {n: (k / n).read_bytes() for n in F.HOOKS}
    dry = F.apply(k, balance="keep", dry=True)
    assert all((k / n).read_bytes() == b for n, b in guarded.items())
    result = F.apply(k, balance="keep")
    assert all((k / n).read_bytes() == bal.get(n, b) for n, b in guarded.items())
    assert not result["foreign_guards"] and result["restored_balance"] == dry["restored_balance"] == list(bal)
    assert all((tmp_path / n).read_bytes() == guarded[n] for n in bal)
    assert json.loads((k / "stage1_fast.jsonl").read_text().splitlines()[-1])["restored_balance"] == list(bal)
    assert F.apply(k, balance="keep")["restored_balance"] == []
    assert (k / F.FLAG).is_file()
    if shutil.which("tclsh"):
        out = subprocess.run(["tclsh"], input=f"set ::env(OT_S1) 1\nsource {k}/tap_balance.tcl\n"
                             f"source {k}/tapbal_grt.tcl\nputs AFTER\n", text=True, capture_output=True, check=True)
        assert out.stdout.splitlines() == ["FULL_tap_balance", "FULL_tapbal_grt", "AFTER"]


@pytest.mark.parametrize("bad", ["partial", "edited", "duplicate", "wrong", "empty", "extra", "embedded"])
def test_explicit_balance_keep_refuses_unverified_guard_before_any_rewrite(tmp_path, bad):
    k = _kit(tmp_path)
    F.apply(k, balance="skip")
    f = k / "tapbal_grt.tcl"
    text = f.read_text()
    block = F.GUARD_BLOCK.match(text).group()
    f.write_text({"partial": text.replace(F.END, ""), "edited": text.replace("exit 0", "exit 1"),
                  "duplicate": block + text, "wrong": text.replace(block, F.guard("tap_balance.tcl", "")),
                  "empty": block, "extra": text + F.END, "embedded": "puts OTHER\n" + text}[bad])
    before = {p: p.read_bytes() for p in k.iterdir() if p.is_file()}
    with pytest.raises(SystemExit, match="tapbal_grt.tcl"):
        F.apply(k, balance="keep")
    assert all(p.read_bytes() == b for p, b in before.items())
