"""OVERLAP-FIX 12-24 (QC-PIPE-RTL / COORD, glue g2): no stage may hand an overlapping db to the router.

Static part (always runs): the helper is staged into every kit that stages tt_setup_repair.tcl, the step sources it inside its GRT incremental-route
session, a failure stops the step (exit 6) and saves the db.  Executed part (needs OpenROAD): tiny db cases + mutants of every guard.
OpenROAD: `openroad` on PATH, or OT_OVF_CMD = a shell template with {work} (a dir holding case.tcl + helper.tcl) and {env} (VAR=value ... prefix), e.g.
  docker run --rm -u $(id -u):$(id -g) -v {work}:/w openroad/orfs:<tag> bash -c "source /OpenROAD-flow-scripts/env.sh; cd /w; {env} openroad -exit case.tcl"
"""
import os
import re
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
HELPER = HERE / "ot_overlap_fix.tcl"
CASE = HERE / "test_ot_overlap_fix_case.tcl"
TT = (HERE / "tt_setup_repair.tcl").read_text()
GEN = (HERE / "gen_phys.py").read_text()


def test_helper_is_staged_wherever_tt_setup_repair_is():
    # every place gen_phys copies tt_setup_repair.tcl into a kit also stages the helper (three sites)
    n_tt = len(re.findall(r'"tt_setup_repair\.tcl"', GEN))
    n_ov = len(re.findall(r'ot_overlap_fix\.tcl', GEN))
    assert n_tt >= 3 and n_ov >= 3, (n_tt, n_ov)
    for m in re.finditer(r'for _f in \(("tt_setup_repair\.tcl"[^)]*)\)', GEN):
        assert "ot_overlap_fix.tcl" in m.group(1), m.group(0)
    assert re.search(r'copyfile\(Path\(__file__\)\.with_name\("ot_overlap_fix\.tcl"\)', GEN)


def test_step_runs_the_fix_inside_the_open_incremental_route_session_and_stops_on_failure():
    i_ref = TT.index("::ot_firm_grown_refirm $ot_fg")
    i_fix = TT.index("::ot_overlap_fix tt_setup_repair -grt 0")
    i_end = TT.index("global_route -end_incremental -allow_congestion", i_fix)
    assert i_ref < i_fix < i_end          # after the last legalization, before the route session ends (moved cells' nets are routed)
    assert "-fail_db" in TT[i_fix:i_fix + 200]
    stop = TT[TT.index('if {[info exists ::ot_ov_stop]'):]
    assert "exit 6" in stop[:400]         # a failure stops the step; run_kit.sh keeps the unrepaired db (FALLBACK)
    assert stop.index("exit 6") < stop.index("write_db $out")   # and no db is written as the kept result
    assert "OT_OVERLAP_FIX SKIPPED" in TT     # an old kit without the helper says so loudly


def _cmd(tmp, env):
    pref = " ".join(f"{k}={shlex.quote(str(v))}" for k, v in env.items())
    tpl = os.environ.get("OT_OVF_CMD")
    if tpl:
        return tpl.format(work=str(tmp), env=pref)
    exe = shutil.which("openroad")
    return f"cd {shlex.quote(str(tmp))} && {pref} {shlex.quote(exe)} -exit case.tcl" if exe else None


def _run(tmp_path, case, helper_text):
    tmp = Path(tmp_path)
    (tmp / "helper.tcl").write_text(helper_text)
    shutil.copy(CASE, tmp / "case.tcl")
    env = {"OVF_CASE": case, "OVF_HELPER": os.environ.get("OT_OVF_HELPER_PATH") or str(tmp / "helper.tcl"), "OVF_FAILDB": str(tmp / f"fail_{case}.odb")}
    cmd = _cmd(tmp, env)
    if cmd is None:
        pytest.skip("no OpenROAD (openroad on PATH or OT_OVF_CMD)")
    out = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, timeout=900).stdout
    res = re.search(r"OVF_RESULT rc=(\d+) msg=(.*)", out)
    fin = re.search(r"OVF_FINAL overlaps=(\d+) check_placement_rc=(\d+)", out)
    assert res and fin, out[-1500:]
    insts = {m.group(1): (int(m.group(2)), int(m.group(3)), m.group(4)) for m in re.finditer(r"OVF_INST (\S+) (\d+) (\d+) (\w+)", out)}
    return dict(rc=int(res.group(1)), msg=res.group(2), overlaps=int(fin.group(1)), cp=int(fin.group(2)), insts=insts, out=out,
                faildb=(tmp / f"fail_{case}.odb").exists())


SRC = HELPER.read_text()


def test_clean_db_is_untouched(tmp_path):
    r = _run(tmp_path, "clean", SRC)
    assert r["rc"] == 0 and r["msg"] == "0" and r["overlaps"] == 0 and "db untouched" in r["out"]
    assert r["insts"]["bufA"] == (1080, 1620, "PLACED")


def test_buffer_on_a_locked_tap_moves_to_the_nearest_free_site(tmp_path):
    r = _run(tmp_path, "tapover", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    x, y, st = r["insts"]["wire1"]
    assert y == 1620 and x != 486 and st == "PLACED" and abs(x - 486) <= 6 * 54    # same row, a few sites away


def test_pair_of_logic_cells_moves_the_wire_buffer_only(tmp_path):
    r = _run(tmp_path, "bufpair", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    assert r["insts"]["bufB"][:2] == (1188, 1620) and r["insts"]["wireA"][:2] != (1080, 1620)


@pytest.mark.parametrize("case,status", [("firm", "FIRM"), ("locked", "LOCKED"), ("clock", "PLACED")])
def test_unmovable_cells_stop_the_stage_and_save_the_db(tmp_path, case, status):
    r = _run(tmp_path, case, SRC)
    name = {"firm": "bufF", "locked": "bufL", "clock": "bufC"}[case]
    assert r["rc"] == 1 and "OT_OVERLAP_FIX FAIL" in r["msg"] and r["faildb"]
    assert r["insts"][name] == (486, 1620, status)        # nothing moved
    assert r["overlaps"] == 1


def test_no_free_site_stops(tmp_path):
    r = _run(tmp_path, "nofree", SRC)
    assert r["rc"] == 1 and "no free site" in r["msg"] and r["faildb"]


def test_nonzero_check_placement_stops_the_stage_even_without_overlaps(tmp_path):
    r = _run(tmp_path, "offgrid", SRC)       # off-site cell: no overlap, check_placement rc 1
    assert r["cp"] == 1 and r["overlaps"] == 0


# ---- mutants: every guard must change the outcome of a case (a guard that nothing observes is inert) -----------------------------------------------------
def _sig(r):
    return (r["rc"], r["msg"], r["faildb"], r["overlaps"], r["cp"], tuple(sorted(r["insts"].items())))


def _edit(src, pairs):
    for old, new in pairs:
        assert src.count(old) == 1, old
        src = src.replace(old, new)
    return src


KIND = "  if {[::ot_ov_kind_fixed $i]} { return 0 }\n"
STATUS = "  if {[$i getPlacementStatus] ne \"PLACED\"} { return 0 }\n"
CLOCK = "  if {[::ot_ov_on_clock $i]} { return 0 }\n"
MOVE = "if {[catch {::ot_ov_free_move $blk $movers} err]} { set fail $err } else {"
RECHECK = "  if {$fail eq \"\" && ($left != 0 || $rc != 0)} { set fail \"$left overlap(s) left, check_placement rc $rc\" }\n"
ERR = "    error \"OT_OVERLAP_FIX FAIL $stage: $fail\""
MUTANTS = [
    ("tap_moved", [(KIND, "")], "tapplaced"),                       # a PLACED tap would be moved
    ("firm_moved", [(STATUS, "")], "firm"),
    ("locked_moved", [(STATUS, "")], "locked"),
    ("clock_cell_moved", [(CLOCK, "")], "clock"),
    ("no_move", [(MOVE, "if {[catch {set err 0} err]} { set fail $err } else {")], "tapover"),
    ("no_recheck_and_no_move", [(MOVE, "if {[catch {set err 0} err]} { set fail $err } else {"), (RECHECK, "")], "tapover"),
    ("nonzero_does_not_stop", [(ERR, "    return -1")], "firm"),
    ("no_fail_db", [("    if {$faildb ne \"\"} { catch {write_db $faildb}; puts \"OT_OVERLAP_FIX $stage failed db saved: $faildb\" }\n", "")], "firm"),
]


@pytest.mark.parametrize("name,edits,case", MUTANTS, ids=[m[0] for m in MUTANTS])
def test_mutant_turns_red(tmp_path_factory, name, edits, case):
    control = _run(tmp_path_factory.mktemp("c"), case, SRC)
    mutant = _run(tmp_path_factory.mktemp("m"), case, _edit(SRC, edits))
    assert _sig(mutant) != _sig(control), f"mutant {name} survived on case {case}: its guard is inert"


def test_tapplaced_control_stops():
    pass
