"""QC-COLL RST-COTAP 11-22: opt-in clock.tap_reset_split (tap_reset_split.tcl, per-tap copy of the last reset stage)."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema  # noqa: E402


def test_schema_key_is_boolean_and_on_disk():
    p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    assert p["tap_reset_split"] == {"type": "boolean"}
    disk = json.loads((HERE / "die_plan.schema.json").read_text())
    q = disk["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    assert q["tap_reset_split"] == {"type": "boolean"}


def test_gen_phys_exports_split_and_affinity_and_ships_the_tcl():
    g = (HERE / "gen_phys.py").read_text()
    assert '"tap_reset_split.tcl"' in g
    assert re.search(r'get\("tap_reset_split"\) is True', g) and "export OT_TAP_RESET_SPLIT = 1" in g
    # split implies the affinity pass (majority tap first, copies for the other taps)
    assert re.search(r'tap_reset_affinity"\) is True or t\.get\("clock", \{\}\)\.get\("tap_reset_split"\) is True', g)


def test_clock_taps_hook_is_opt_in_and_after_affinity():
    c = (HERE / "clock_taps.tcl").read_text()
    assert c.index("tap_reset_affinity.tcl]") < c.index("tap_reset_split.tcl]")
    assert 'OT_TAP_RESET_SPLIT) eq "1"' in c


def test_split_copies_keep_polarity_and_inputs():
    t = (HERE / "tap_reset_split.tcl").read_text()
    # copies take the same master, every non-clock input net of the source, and the chain cells are copied per tap
    assert "dbInst_create $blk [$inst getMaster]" in t and "dbInst_create $blk [$ci getMaster]" in t
    assert "CLK CLKN" in t and "$a disconnect; $a connect $drv" in t
    assert "deleteInst" not in t and "swapMaster" not in t
    assert "puts \"OT_TAP_RESET_SPLIT sources" in t


def test_launch_cotap_is_opt_in_schema_and_export():
    # QC-COLL RST-LAUNCH 11-23: the launching synchroniser stage follows the moved/copied last stage onto its tap
    p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    assert p["tap_reset_split_launch"] == {"type": "boolean"}
    disk = json.loads((HERE / "die_plan.schema.json").read_text())
    q = disk["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    assert q["tap_reset_split_launch"] == {"type": "boolean"}
    g = (HERE / "gen_phys.py").read_text()
    assert re.search(r'get\("tap_reset_split_launch"\) is True', g) and "export OT_TAP_RESET_SPLIT_LAUNCH = 1" in g


def test_reset_split_round_cap_is_typed_and_only_exported_in_launch_mode():
    expected = {"type": "integer", "minimum": 1}
    for plan_schema in (schema.SCHEMA, json.loads((HERE / "die_plan.schema.json").read_text())):
        clock = plan_schema["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]
        assert clock["properties"]["tap_reset_split_rounds"] == expected
    generator = (HERE / "gen_phys.py").read_text()
    launch = generator.index('if t.get("clock", {}).get("tap_reset_split_launch") is True')
    end = generator.index("    cfg += tap_post_merge_exports", launch)
    assert 'cfg.append(f"export OT_TAP_RESET_SPLIT_ROUNDS = {reset_split_rounds}")' in generator[launch:end]


def test_launch_cotap_walks_back_to_tie_and_never_deletes():
    t = (HERE / "tap_reset_split.tcl").read_text()
    assert 'OT_TAP_RESET_SPLIT_LAUNCH) eq "1"' in t and "OT_TAP_RESET_SPLIT_LAUNCH_DEPTH" in t
    assert "proc back" in t and "proc launch" in t and "string match TIE*" in t
    # copies keep master and every non-clock input; a solo launcher only gets its clock pin moved
    assert "dbInst_create $blk [$l getMaster]" in t and "$lck disconnect; $lck connect [$blk findNet $t]" in t
    assert "deleteInst" not in t and "swapMaster" not in t
    assert 'puts "OT_TAP_RESET_SPLIT_LAUNCH stages' in t
    # the launch pass is gated: the default (no env) leaves the split byte-for-byte in behaviour
    run = t[t.index("proc run {}"):]
    assert run.count("if {$ldo}") == 3 and "if {!$ldo} break" in run


def test_launch_runs_after_the_whole_split_round_until_converged():
    # order fix (pkit_core5a: u_rrl_340 / u_rrl_234 gained launch-copy sinks): no launch inside the per-source loop
    t = (HERE / "tap_reset_split.tcl").read_text()
    run = t[t.index("proc run {}"):]
    loop = run[run.index("foreach inst $srcs {"):run.index("if {!$ldo} break")]
    assert "launch $blk" not in loop and "lappend pend" in loop
    assert "OT_TAP_RESET_SPLIT_ROUNDS" in run and "converged" in run


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_split_only_change_revisits_upstream_async_driver(tmp_path):
    # HEAD ep3: each original root drove one downstream async branch. Its copies add
    # reset loads to their parent even when no D-launch stage moves or is copied.
    text = (HERE / "tap_reset_split.tcl").read_text()
    run = text[text.index("proc run {}"):]
    start = run[run.index("  for {set round 1}"):run.index("  # collect sources first")]
    end = run[run.index("  if {!$ldo} break"):run.index('  puts "OT_TAP_RESET_SPLIT sources')]
    script = tmp_path / "split_fixed_point.tcl"
    script.write_text(
        "set maxr 4; set ldo 1; set ncopy 0; set nround 0; set lstat {}; set converged 0; set pend {}\n"
        + start
        + "  if {$round <= 2} {incr ncopy}\n"
        + end
        + 'puts "$nround $ncopy $converged"\n'
    )
    result = subprocess.run(["tclsh", str(script)], check=True, capture_output=True, text=True)
    assert result.stdout.strip() == "3 2 1"


def test_reset_split_max_taps_cap_is_opt_in_typed_and_exported():
    # LEP-RSPLIT-CAP-1 (HEAD-R18 11-23): HEAD E cap10 uncapped launch put u_rrl_303 on 175 taps (one AND-gated D net, 175 loads)
    expected = {"type": "integer", "minimum": 2}
    for plan_schema in (schema.SCHEMA, json.loads((HERE / "die_plan.schema.json").read_text())):
        clock = plan_schema["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]
        assert clock["properties"]["tap_reset_split_max_taps"] == expected
    g = (HERE / "gen_phys.py").read_text()
    assert 'cfg.append(f"export OT_TAP_RESET_SPLIT_MAX_TAPS = {reset_split_max_taps}")' in g
    i = g.index("reset_split_max_taps = t.get")
    assert 'get("tap_reset_split") is True and reset_split_max_taps is not None' in g[i:i + 400]
    t = (HERE / "tap_reset_split.tcl").read_text()
    # unset / 0 = no cap: every cap branch is guarded by maxt > 0, and the default is 0
    assert "OT_TAP_RESET_SPLIT_MAX_TAPS)] ? $::env(OT_TAP_RESET_SPLIT_MAX_TAPS) : 0" in t
    assert t.count("$maxt > 0") >= 4
    # launcher cap counts the launcher's own tap plus its copies; source cap counts own tap + other taps
    assert "[llength [dict get $ltaps $ln]] >= $maxt" in t and "[dict size $by] + 1 > $maxt" in t
    assert "dict incr lstat capped" in t and "incr ncapped" in t


def test_copies_get_unique_seats_before_cts():
    # QC-ALLFIX-COLL CTS-SEAT 11-23: native CTS keeps one sink per location of a clock net; on coll_core pkg15 all 80
    # CLK-open copies were same-tap same-(x,y) pairs. Every *_rtap_* instance gets a unique origin before CTS.
    t = (HERE / "tap_reset_split.tcl").read_text()
    assert "proc uniq_seats {blk}" in t
    call = 'puts "OT_TAP_RESET_SPLIT_UNIQ seats_uniquified [uniq_seats $blk]"'
    assert t.count(call) == 1 and t.index('puts "OT_TAP_RESET_SPLIT sources') < t.index(call)
    assert t.index(call) < t.index("::ot_tap_rsplit::run") and 'OT_TAP_RESET_SPLIT_UNIQ) eq "0"' in t
    assert "while {[dict exists $taken" in t


def test_reset_split_repair_is_opt_in_typed_exported_and_buffers_only():
    # LEP-RSPLIT-REPAIR-1 (HEAD-EAST-REPLAN 11-24): unbuffered launcher -> copy nets after the split (hd_lep0N -468.7 / -785.8)
    for plan_schema in (schema.SCHEMA, json.loads((HERE / "die_plan.schema.json").read_text())):
        clock = plan_schema["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]
        assert clock["properties"]["tap_reset_split_repair"] == {"type": "boolean"}
        assert clock["properties"]["tap_reset_split_repair_wire_um"] == {"type": "number", "exclusiveMinimum": 0}
    g = (HERE / "gen_phys.py").read_text()
    i = g.index('cfg.append("export OT_TAP_RESET_SPLIT_REPAIR = 1")')
    assert 'get("tap_reset_split") is True and t["clock"].get("tap_reset_split_repair") is True' in g[i - 300:i]
    t = (HERE / "tap_reset_split.tcl").read_text()
    j = t.index("::ot_tap_rsplit::run\n")
    k = t.index('$::env(OT_TAP_RESET_SPLIT_REPAIR) eq "1"')
    assert k > j   # after the split and the unique seats
    body = t[k:]
    assert "repair_design -max_wire_length $ot_rsr_wire" in body and "repair_timing" not in body
    assert ": 300}]" in body and "puts \"OT_TAP_RESET_SPLIT_REPAIR buffers" in body


def test_reset_split_depth_is_opt_in_and_default_unchanged():
    # KV-C3PC-R4 RSPLIT-DEEP: buffered reset trees deeper than 4 levels must be walkable; unset keeps depth 4
    expected = {"type": "integer", "minimum": 4}
    for plan_schema in (schema.SCHEMA, json.loads((HERE / "die_plan.schema.json").read_text())):
        p = plan_schema["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
        assert p["tap_reset_split_depth"] == expected
    assert "export OT_TAP_RESET_SPLIT_DEPTH" in (HERE / "gen_phys.py").read_text()
    t = (HERE / "tap_reset_split.tcl").read_text()
    assert "$::env(OT_TAP_RESET_SPLIT_DEPTH) : 4}" in t and "$depth < 4 &&" not in t and t.count("$depth < [maxdepth] &&") == 2


def test_sync_keep_schema_and_export():
    # SYNC-KEEP: the plan carries the knob, so a kit gets it from its generator instead of a hand edit of config.mk
    p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    disk = json.loads((HERE / "die_plan.schema.json").read_text())
    q = disk["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    assert p["tap_reset_split_sync_keep"] == q["tap_reset_split_sync_keep"] == {"type": "integer", "minimum": 2}
    g = (HERE / "gen_phys.py").read_text()
    assert "export OT_TAP_RESET_SPLIT_SYNC_KEEP = {sync_keep}" in g


def test_sync_keep_is_off_by_default_and_guards_sources_and_launchers():
    t = (HERE / "tap_reset_split.tcl").read_text()
    assert re.search(r"info exists ::env\(OT_TAP_RESET_SPLIT_SYNC_KEEP\).*: 0\}\]", t)
    assert "if {$skeep > 0 && [sync_keep $l $skeep]} {dict incr lstat unresolved; return}" in t
    assert "if {$skeep > 0 && [sync_keep $inst $skeep]} {if {$round == 1} {incr nkept}; continue}" in t


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh not installed")
def test_sync_keep_counts_register_hops_from_the_constant(tmp_path):
    # chain const -> s1 -> s2 -> o1 -> o2; with N=3 the two synchroniser stages and the first ordinary stage are kept
    t = (HERE / "tap_reset_split.tcl").read_text()
    proc = re.search(r"^ proc sync_keep \{inst n\} \{\n.*?^ \}\n", t, re.M | re.S).group(0)
    mock = """
proc const_d {i} {expr {$i eq "s1"}}
proc back {net d} {return [list [string range $net 2 end] 0 {}]}
proc pin {from op args} {return n_$from}
foreach {i from} {s2 s1 o1 s2 o2 o1} {
  interp alias {} $i {} apply {{from op name} {return d_$from}} $from
  interp alias {} d_$from {} pin $from
}
"""
    run = "foreach n {2 3} {foreach i {s1 s2 o1 o2} {puts \"$n $i [expr {[sync_keep $i $n] > 0}]\"}}\n"
    f = tmp_path / "sk.tcl"
    f.write_text(mock + proc + run)
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout.split("\n")
    kept = {(int(n), i): int(v) for n, i, v in (x.split() for x in out if x)}
    assert [kept[2, i] for i in ("s1", "s2", "o1", "o2")] == [1, 1, 0, 0]
    assert [kept[3, i] for i in ("s1", "s2", "o1", "o2")] == [1, 1, 1, 0]
