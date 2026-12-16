import json
import shutil
import subprocess
from pathlib import Path

import pytest

import kit_resume as KR
import stage1_fast as F


def _kit(tmp_path, name="ot_x__t1"):
    k = tmp_path / name
    (k / "run/results/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = %s\n" % name)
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
    """gen_phys / clk_rebal_adapt splice mandatory work into an optional hook; the guard would sit above it"""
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
    """the shipped subtree_balance.tcl handles sinklat_* cells in EVERY kit: that token alone keeps nothing"""
    k = _kit(tmp_path, "ot_s__t1")
    stock = Path(__file__).resolve().parents[1] / "die_plan" / "subtree_balance.tcl"
    assert 'string match "sinklat_*"' in stock.read_text()                 # the premise of this test
    shutil.copyfile(stock, k / "subtree_balance.tcl")
    r = F.apply(k)
    assert "subtree_balance.tcl" in r["applied"] and r["kept"] == []
    # only a kit whose config turns the rebalance on keeps it (clk_rebal_adapt writes OT_SINKLAT_FILE)
    k2 = _kit(tmp_path, "ot_s2__t1")
    shutil.copyfile(stock, k2 / "subtree_balance.tcl")
    (k2 / "config.mk").write_text("export DESIGN_NAME = ot_s2__t1\nexport OT_SINKLAT_FILE = /work/sink_latency.txt\n")
    r2 = F.apply(k2)
    assert r2["kept"] == ["subtree_balance.tcl: CLK-REBAL sink-latency rebalance (TOOL-SINKLAT) (config OT_SINKLAT_FILE)"]
    assert "subtree_balance.tcl" not in r2["applied"]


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


def test_reading_ot_s1_is_not_a_foreign_guard(tmp_path):
    """only a self-SKIP counts: the negated test runs the script ONLY in stage 1, and a mode read is not a skip"""
    k = _kit(tmp_path)
    (k / "s1_only_probe.tcl").write_text('if {![info exists ::env(OT_S1)]} {\n  return\n}\not_probe\n')
    (k / "s1_only_spaced.tcl").write_text('if {! [info exists ::env(OT_S1)]} {\n  puts x\n  return\n}\not_probe\n')
    (k / "s1_only_eq.tcl").write_text('if {[info exists ::env(OT_S1)] == 0} {\n  return\n}\not_probe\n')
    (k / "s1_only_value.tcl").write_text('if {$::env(OT_S1) eq ""} {\n  return\n}\not_probe\n')
    (k / "mode_read.tcl").write_text(     # reads the variable, then leaves a few lines later for its own reasons
        'set iters [expr {[info exists ::env(OT_S1)] ? 30 : 60}]\nputs "iters $iters"\not_route $iters\nreturn\n')
    (k / "mode_proc.tcl").write_text(
        'proc ot_mode {} {\n  if {[info exists ::env(OT_S1)]} {\n    set m fast\n  } else {\n    set m full\n  }\n  return $m\n}\n')
    (k / "mode_else_return.tcl").write_text(   # the leave is in the ELSE branch: this block does not skip the script
        'if {[info exists ::env(OT_S1)]} {\n  set m fast\n} else {\n  set m full\n  return\n}\not_work $m\n')
    (k / "mode_nested_proc.tcl").write_text(   # the leave belongs to a proc defined in the block
        'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n  set mode fast\n  proc h {} { return 1 }\n}\n')
    (k / "s1_branch.tcl").write_text(          # a stage-1 BRANCH: it does work and returns, it does not skip
        'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n  ot_stage1_variant\n  return\n}\not_stage2_variant\n')
    assert F.apply(k, dry=True)["foreign_guards"] == []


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
    """RESEAT-GUARD-BUG 12-15: the guard hand-copied into channel_reseat_*.tcl, which no stage profile sanctions"""
    k = _kit(tmp_path)
    (k / "channel_reseat_io_cor.tcl").write_text(
        'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n'
        '  puts "STAGE1-FAST skip channel_reseat_io_cor.tcl t=[clock seconds]"\n  return\n}\n'
        "ot_channel_reseat io_cor\n")
    (k / "channel_reseat_hub_Ei.tcl").write_text(       # the one-line form of the same copy
        'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} { puts "STAGE1-FAST skip"; return }\n'
        "ot_channel_reseat hub_Ei\n")
    (k / "channel_reseat_q7.tcl").write_text(          # written with the value test alone
        'if {$::env(OT_S1) ne ""} {\n  puts "skip q7"\n  return\n}\not_channel_reseat q7\n')
    # sanctioned stage-1 gates and a script that only READS OT_S1 are not findings
    (k / "core_final_repair.tcl").write_text('if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n  return\n}\n')
    (k / "face_flops_release.tcl").write_text("ot_face_flops_release\n")
    (k / "grt_pre.tcl").write_text('set n [expr {[info exists ::env(OT_S1)] ? 999 : 5}]\nputs $n\n')
    r = F.apply(k, dry=True)
    assert r["foreign_guards"] == [
        'channel_reseat_hub_Ei.tcl: if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} { puts "STAGE1-FAST skip"; return }',
        'channel_reseat_io_cor.tcl: if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {',
        'channel_reseat_q7.tcl: if {$::env(OT_S1) ne ""} {']
    assert not (k / F.RECEIPT).exists()                             # --dry-run writes nothing
    assert F.main(["apply", str(k)]) == 3
    assert json.loads((k / F.RECEIPT).read_text())["foreign_guards"] == r["foreign_guards"]
    assert "FOREIGN GUARD" in (k / "STAGE1_ADVISORY.log").read_text()
    assert F.apply(_kit(tmp_path, "ot_clean__t1"))["foreign_guards"] == []
    assert F.main(["apply", str(tmp_path / "ot_clean__t1")]) == 0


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
