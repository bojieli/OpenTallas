"""OVERLAP-FIX 12-24 (QC-PIPE-RTL / COORD, glue g2): no stage may hand an overlapping db to the router.

Static part (always runs): the helper is staged into every kit that stages tt_setup_repair.tcl, the step sources it inside its GRT incremental-route
session, a failure stops the step (exit 6) and saves the db.  Executed part (needs OpenROAD): tiny db cases for every limit / class filter / coordinate /
check of the helper, 41 mutants of the helper (each must change the outcome of a case), the NEW BLOCK of tt_setup_repair.tcl cut out of the real file and
run on the tiny db (helper present: fixed, or exit 6 with <ODB>.overlap_fail.odb; helper absent: the SKIPPED line), and the generated run_kit.sh's CTS and
GRT steps executed with a stub openroad that exits 6 (no openroad needed for those).
OpenROAD: `openroad` on PATH (with /OpenROAD-flow-scripts/flow/platforms/asap7/lef, or OVF_PLATFORM_LEF), or OT_OVF_CMD = a shell template with {work} (a dir holding
case.tcl + helper.tcl + ...) and {env} (VAR=value ... prefix), e.g.
  OT_OVF_CMD='docker run --rm -u $(id -u):$(id -g) -v {work}:/w openroad/orfs:<tag> bash -c "source /OpenROAD-flow-scripts/env.sh; cd /w; {env} openroad -exit case.tcl"'
Without a usable OpenROAD the executed cases are SKIPPED with the literal reason "SKIPPED: no openroad ..." (shown by `pytest -rs`, counted in the summary);
OT_OVF_REQUIRE=1 turns that into a failure (the gate must set it).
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
    assert "exit 6" in stop[:400]         # a failure stops the step (CTS stage: run_kit.sh FAIL_POSTCTS CTS_REPAIR_TCL_ERROR rc 6 -> rc 4, the kit stops, 4_cts.odb unrepaired; GRT stage: FALLBACK, goes on, 'OVERLAP LEFT <n>' in the log)
    assert stop.index("exit 6") < stop.index("write_db $out")   # and no db is written as the kept result
    assert "OT_OVERLAP_FIX SKIPPED" in TT     # an old kit without the helper says so loudly


NO_OPENROAD = "SKIPPED: no openroad (set OT_OVF_CMD to a docker run template, or put openroad on PATH; OT_OVF_REQUIRE=1 makes this a failure)"


def _cmd(tmp, env):
    pref = " ".join(f"{k}={shlex.quote(str(v))}" for k, v in env.items())
    tpl = os.environ.get("OT_OVF_CMD")
    if tpl:
        return tpl.format(work=str(tmp), env=pref)
    exe = shutil.which("openroad")
    lef = os.environ.get("OVF_PLATFORM_LEF") or "/OpenROAD-flow-scripts/flow/platforms/asap7/lef"
    if exe and not Path(lef).is_dir():
        return None            # an openroad without the asap7 LEFs cannot build the fixture: not usable (reported as SKIPPED, never a silent pass)
    return f"cd {shlex.quote(str(tmp))} && {pref} {shlex.quote(exe)} -exit case.tcl" if exe else None


def _exec(tmp_path, case, helper_text, env_extra=None, files=None):
    """one OpenROAD run of case.tcl in tmp_path; returns (returncode, stdout).  helper.tcl = the helper under test, finder.tcl = the UNMUTATED helper (the
    independent verdict); paths in the env are relative to the work dir (the same in a docker mount and in a plain cwd)."""
    tmp = Path(tmp_path)
    (tmp / "helper.tcl").write_text(helper_text)
    (tmp / "finder.tcl").write_text(HELPER.read_text())
    shutil.copy(CASE, tmp / "case.tcl")
    for name, text in (files or {}).items():
        (tmp / name).write_text(text)
    env = {"OVF_CASE": case, "OVF_HELPER": "helper.tcl", "OVF_FINDER": "finder.tcl", "OVF_FAILDB": f"fail_{case}.odb"}
    if os.environ.get("OVF_PLATFORM_LEF"):
        env["OVF_PLATFORM_LEF"] = os.environ["OVF_PLATFORM_LEF"]       # a host openroad without /OpenROAD-flow-scripts
    env.update(env_extra or {})
    cmd = _cmd(tmp, env)
    if cmd is None:
        if os.environ.get("OT_OVF_REQUIRE") == "1":
            pytest.fail(NO_OPENROAD)
        pytest.skip(NO_OPENROAD)
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, timeout=900)
    return p.returncode, p.stdout + p.stderr


def _parse(out, tmp, case):
    res = re.search(r"OVF_RESULT rc=(\d+) msg=(.*)", out)
    fin = re.search(r"OVF_FINAL overlaps=(\d+) check_placement_rc=(\d+)", out)
    assert res and fin, out[-1500:]
    insts, info = {}, {}
    for m in re.finditer(r"OVF_INST (\S+) (-?\d+) (-?\d+) (\w+) (\w+) (-?\d+) (-?\d+)", out):
        insts[m.group(1)] = (int(m.group(2)), int(m.group(3)), m.group(4))
        info[m.group(1)] = (m.group(5), int(m.group(6)), int(m.group(7)))      # orient, bbox x, bbox y (lower-left)
    return dict(rc=int(res.group(1)), msg=res.group(2), overlaps=int(fin.group(1)), cp=int(fin.group(2)), insts=insts, info=info, out=out,
                faildb=(Path(tmp) / f"fail_{case}.odb").exists())


def _run(tmp_path, case, helper_text, **env_extra):
    _, out = _exec(tmp_path, case, helper_text, env_extra)
    return _parse(out, tmp_path, case)


SRC = HELPER.read_text()


def test_clean_db_is_untouched(tmp_path):
    r = _run(tmp_path, "clean", SRC)
    assert r["rc"] == 0 and r["msg"] == "0" and r["overlaps"] == 0 and "db untouched" in r["out"]
    assert r["insts"]["bufA"] == (1080, 1620, "PLACED")


def test_abutting_cells_are_not_an_overlap(tmp_path):
    r = _run(tmp_path, "abut", SRC)
    assert r["rc"] == 0 and "db untouched" in r["out"] and r["insts"]["bufA"][:2] == (648, 1620)     # bufA abuts the tap [540,648): no move


def test_buffer_on_a_locked_tap_moves_to_the_nearest_free_site(tmp_path):
    r = _run(tmp_path, "tapover", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    # the tap is [540,648); the buffer (270 wide) at 486: right of the tap x 648 (distance 162) beats left x 270 (216) and the other rows (270)
    assert r["insts"]["wire1"] == (648, 1620, "PLACED") and r["info"]["wire1"][0] == "R0"


def test_pair_of_logic_cells_moves_the_wire_buffer_only(tmp_path):
    r = _run(tmp_path, "bufpair", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    assert r["insts"]["bufB"][:2] == (1188, 1620) and r["insts"]["wireA"][:2] != (1080, 1620)


@pytest.mark.parametrize("case,status", [("firm", "FIRM"), ("locked", "LOCKED"), ("clock", "PLACED")])
def test_unmovable_cells_stop_the_stage_and_save_the_db(tmp_path, case, status):
    r = _run(tmp_path, case, SRC)
    name = {"firm": "bufF", "locked": "bufL", "clock": "bufC"}[case]
    assert r["rc"] == 1 and "OT_OVERLAP_FIX FAIL" in r["msg"] and r["faildb"]
    # the stage refuses BEFORE any move ("no movable cell"): ODB itself would refuse to move a FIRM / LOCKED instance, but with another message, after the attempt
    assert "1 overlap(s) with no movable cell" in r["msg"], r["msg"]
    assert "OVERLAP LEFT 1\n" in r["out"]     # the log line that lets a kit which goes on (GRT-stage FALLBACK) be caught by the check_placement before detailed route
    assert r["insts"][name] == (486, 1620, status)        # nothing moved
    assert r["overlaps"] == 1


def test_no_free_site_stops(tmp_path):
    r = _run(tmp_path, "nofree", SRC)
    assert r["rc"] == 1 and "no free site" in r["msg"] and r["faildb"] and re.search(r"OVERLAP LEFT [1-9]\d*\n", r["out"])


def test_offgrid_cell_alone_returns_early_without_check_placement(tmp_path):
    # no overlap of its scope: the helper moves nothing, but it must NOT call the db untouched while check_placement reports an error: 'OVERLAP NOT COVERED: n'
    r = _run(tmp_path, "offgrid", SRC)
    assert r["rc"] == 0 and "OVERLAP NOT COVERED: 1\n" in r["out"] and "(db untouched)" not in r["out"] and r["cp"] == 1 and r["overlaps"] == 0


def test_check_placement_rc_stops_the_stage_after_a_fixed_overlap(tmp_path):
    # an overlap IS found and fixed (left 0), a second cell is off the site grid: the stage reaches check_placement, which says rc 1, and must stop
    r = _run(tmp_path, "cp_after_fix", SRC)
    assert r["rc"] == 1 and "0 overlap(s) left, check_placement rc 1" in r["msg"] and r["faildb"] and r["overlaps"] == 0 and r["cp"] == 1
    assert r["insts"]["wire1"][:2] == (648, 1620)         # the overlap was fixed first
    assert "left 0 check_placement_rc 1" in r["out"] and "OVERLAP LEFT 0\n" in r["out"]


@pytest.mark.parametrize("cls,master", [("FILL", "FILLERxp5"), ("DECAP", "DECAPx1"), ("TAP_X", "custom TAP_X (not TAPCELL*)"), ("TAPCELL", "TAPCELL")])
def test_placed_filler_decap_tap_cells_are_never_moved(tmp_path, cls, master):
    # a PLACED (not locked) cell of the class at x 540, overlapped by a PLACED buffer at 486: neither is a wire* buffer, the buffer must move
    r = _run(tmp_path, "cls", SRC, OVF_CLS=cls)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0, master
    assert r["insts"]["clsC"] == (540, 1620, "PLACED"), master
    assert r["insts"]["bufP"][:2] != (486, 1620)


def test_tall_cell_blocks_both_of_its_rows(tmp_path):
    # a FIRM two-row cell (height 540) on rows 5-6 at x 648..864: the overlap's right-hand site x 648 is taken on row 6, so the buffer goes left (270)
    r = _run(tmp_path, "tall_occ", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    assert r["insts"]["wire1"][:2] == (270, 1620) and r["insts"]["tallO"][2] == "FIRM" and r["info"]["tallO"] == ("MX", 648, 1350)


def test_two_row_placed_cell_overlapping_a_tap_is_outside_the_sweep(tmp_path):
    # KNOWN SCOPE LIMIT, pinned so a change is seen: the sweep covers single-row cells only (header: "overlaps of single-row cells"), so a two-row PLACED cell
    # on a tap is neither found nor moved; the helper returns 0 but says OVERLAP NOT COVERED (check_placement rc 1) instead of "db untouched".
    r = _run(tmp_path, "tall_ovl", SRC)
    assert r["rc"] == 0 and r["msg"] == "0" and r["insts"]["tallV"][:2] == (540, 1620) and r["cp"] == 1
    assert "OVERLAP NOT COVERED: 2\n" in r["out"] and "(db untouched)" not in r["out"]      # overlap (1) + padding (1) checks of check_placement


def test_macro_off_the_row_grid_blocks_the_rows_it_covers(tmp_path):
    # a one-row macro (height 270) at y 1485 covers rows 5 and 6 at x 648..864; the buffer must not be seated on it
    r = _run(tmp_path, "macro_row", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (270, 1620) and r["insts"]["blkM"][2] == "FIRM"


def test_macro_under_a_buffer_is_outside_the_sweep(tmp_path):
    # KNOWN SCOPE LIMIT, pinned: macros are skipped by the finder, so a buffer on a macro is not found; independent check_placement rc 1
    r = _run(tmp_path, "blk_find", SRC)
    assert r["rc"] == 0 and r["insts"]["bufB2"][:2] == (486, 1620) and r["cp"] == 1
    assert re.search(r"OVERLAP NOT COVERED: [1-9]\d*\n", r["out"]) and "(db untouched)" not in r["out"]


def test_site_alignment_left_edge_is_rounded_up_and_right_edge_down(tmp_path):
    # oddL (100 wide, LOCKED) at 486..586: the free space right of it starts off the 54 grid at 586 -> the first legal x is 594 (ceil), not 540 (floor)
    r = _run(tmp_path, "align_lo", SRC)
    assert r["rc"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (594, 1620)
    # the mover is 100 wide: its right edge must stay left of the tap at 540: floor((540-100)/54)*54 = 432, not ceil = 486
    d = tmp_path / "hi"; d.mkdir()
    r = _run(d, "align_hi", SRC)
    assert r["rc"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (432, 1620)


def test_gap_exactly_the_cell_width_fits_one_site_less_does_not(tmp_path):
    r = _run(tmp_path, "exactfit", SRC)                      # free gap [540,810) = 270 = the width of BUFx2
    assert r["rc"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (540, 1620)
    d = tmp_path / "less"; d.mkdir()
    r = _run(d, "onesite_less", SRC)                         # free gap [540,756) = 216: one site less
    assert r["rc"] == 1 and "no free site" in r["msg"] and r["faildb"]


def test_two_equally_distant_sites_the_lower_x_wins(tmp_path):
    # DOCUMENTED TIE CHOICE: sites are scanned rows bottom to top, gaps left to right, and only a strictly smaller distance replaces the best, so a tie keeps
    # the first found = same row, lower x.  Mover at 540 between free gaps [270,540) and [810,1080): x 270 (distance 270) and x 810 (270) -> 270.
    r = _run(tmp_path, "tie", SRC)
    assert r["rc"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (270, 1620)


def test_the_nearer_site_wins_when_it_is_to_the_right(tmp_path):
    r = _run(tmp_path, "nearright", SRC)                     # free gaps [0,270) (distance 540) and [810,1080) (270): the x term decides
    assert r["rc"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (810, 1620)


def test_mover_ends_in_the_orientation_and_row_of_its_target(tmp_path):
    # row 6 (R0) is full; the only gap is in row 7 (MX): the cell must end MX with its bbox ON row 7 (y 1890), legal for check_placement.
    # (before the setLocation fix the helper used setOrigin with the row's bottom: an MX row's origin is its TOP, so the cell landed one row low)
    r = _run(tmp_path, "mxrow", SRC)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    assert r["info"]["wire1"] == ("MX", 540, 1890)
    assert "disp 0.324 um" in r["out"], r["out"][-600:]       # 54 + one row (270) in dbu/1000, measured on the bbox corner (getLocation)


@pytest.mark.parametrize("hole,rows", [(8, 5), (9, 6)])
def test_target_row_within_reach_is_used(tmp_path, hole, rows):
    # mover in row 3 (MX), the only free gap in row `hole` (R0) = `rows` rows away: reached (the search is +-6 rows), the orientation becomes the target row's (R0 row 8, MX row 9)
    r = _run(tmp_path, "reach", SRC, OVF_ROW=3, OVF_HOLEROW=hole)
    assert r["rc"] == 0 and r["overlaps"] == 0 and r["cp"] == 0
    assert r["info"]["wire1"] == ("MX" if hole % 2 else "R0", 540, hole * 270)


def test_target_row_seven_rows_away_fails_with_no_free_site(tmp_path):
    r = _run(tmp_path, "reach", SRC, OVF_ROW=3, OVF_HOLEROW=10)
    assert r["rc"] == 1 and "no free site within 6 rows for wire1" in r["msg"] and r["faildb"]
    assert r["info"]["wire1"] == ("MX", 486, 810)             # not moved (row 3, bbox corner)


def test_move_that_changes_another_cell_stops_the_stage(tmp_path):
    # simulated defect of the move step (the case wraps ot_ov_free_move so that it also moves bufZ): the overlap is fixed, but a cell that is no mover changed
    r = _run(tmp_path, "sab_scene", SRC, OVF_SAB="other")
    assert r["rc"] == 1 and "1 other cells changed" in r["msg"] and r["faildb"]
    assert r["insts"]["bufZ"][:2] == (1080, 540)             # the db saved is the one with the stray move


def test_overlap_left_after_the_move_stops_the_stage_even_if_check_placement_is_silent(tmp_path):
    # simulated defects: the move does nothing and check_placement returns rc 0: only the helper's own sweep sees the one overlap left
    r = _run(tmp_path, "sab_scene", SRC, OVF_SAB="noop_blind")
    assert r["rc"] == 1 and "1 overlap(s) left, check_placement rc 0" in r["msg"] and r["faildb"] and r["overlaps"] == 1 and "OVERLAP LEFT 1\n" in r["out"]


def test_unknown_option_is_an_error(tmp_path):
    r = _run(tmp_path, "clean", SRC, OVF_ARGS="-bogus 1")
    assert r["rc"] == 1 and "unknown option -bogus" in r["msg"] and r["overlaps"] == 0 and r["insts"]["bufA"][:2] == (1080, 1620)


# ---- mutants: every guard must change the outcome of a case (a guard that nothing observes is inert) -----------------------------------------------------
def _sig(r):
    return (r["rc"], r["msg"], r["faildb"], r["overlaps"], r["cp"], tuple(sorted(r["insts"].items())), tuple(sorted(r["info"].items())),
            tuple(l for l in r["out"].splitlines() if l.startswith("OVERLAP ") or "(db untouched" in l))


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
FIND_H = "if {[$mm isBlock] || [$mm getHeight] > 300} continue"
OCC_H = "if {[$mm isBlock] || [$mm getHeight] > 300} {\n      dict for"
TC = {}      # case -> env for the mutant table
MUTANTS = [
    # --- the PR's own guard mutants
    ("tap_moved", [(KIND, "")], "tapplaced", {}),                       # a PLACED tap would be moved
    ("firm_moved", [(STATUS, "")], "firm", {}),
    ("locked_moved", [(STATUS, "")], "locked", {}),
    ("clock_cell_moved", [(CLOCK, "")], "clock", {}),
    ("no_move", [(MOVE, "if {[catch {set err 0} err]} { set fail $err } else {")], "tapover", {}),
    ("no_recheck_and_no_move", [(MOVE, "if {[catch {set err 0} err]} { set fail $err } else {"), (RECHECK, "")], "tapover", {}),
    ("nonzero_does_not_stop", [(ERR, "    return -1")], "firm", {}),
    ("no_fail_db", [("    if {$faildb ne \"\"} { catch {write_db $faildb}; puts \"OT_OVERLAP_FIX $stage failed db saved: $faildb\" }\n", "")], "firm", {}),
    # --- the 8 mutants of the review that were already red (kept so the table is complete: 27)
    ("abutting_is_overlap", [("$x0 < $curx", "$x0 <= $curx")], "abut", {}),
    ("distance_without_y", [("abs($x-$x0)+abs($ry-$y0)", "abs($x-$x0)")], "tall_occ", {}),
    ("lo_clamp_dropped", [("if {$x < $lo} {set x $lo}; ", "")], "nearright", {}),
    ("hi_clamp_dropped", [("if {$x > $hi} {set x $hi}", "")], "exactfit", {}),
    ("movers_not_excluded_from_occupancy", [("    if {[$i getName] in $mn} continue\n", "")], "tapover", {}),
    ("fail_db_option_renamed", [("-fail_db {set faildb $v}", "-faildb {set faildb $v}")], "firm", {}),
    # --- the 19 that survived
    ("single_row_height_filter_300_to_3000_in_finder", [(FIND_H, FIND_H.replace("300", "3000"))], "tall_ovl", {}),
    ("single_row_height_filter_300_to_3000_in_occupancy", [(OCC_H, OCC_H.replace("300", "3000"))], "tall_occ", {}),
    ("rowsrange_6_to_0", [("{rowsrange 6}", "{rowsrange 0}")], "reach", {"OVF_ROW": 3, "OVF_HOLEROW": 8}),
    ("rowsrange_6_to_2", [("{rowsrange 6}", "{rowsrange 2}")], "reach", {"OVF_ROW": 3, "OVF_HOLEROW": 8}),
    ("rowsrange_6_to_5", [("{rowsrange 6}", "{rowsrange 5}")], "reach", {"OVF_ROW": 3, "OVF_HOLEROW": 9}),
    ("rowsrange_6_to_8", [("{rowsrange 6}", "{rowsrange 8}")], "reach", {"OVF_ROW": 3, "OVF_HOLEROW": 10}),
    ("TAP_prefix_dropped", [(" || [string match TAP* $n]", "")], "cls", {"OVF_CLS": "TAP_X"}),
    ("FILL_prefix_dropped", [(" || [string match FILL* $n]", "")], "cls", {"OVF_CLS": "FILL"}),
    ("DECAP_prefix_dropped", [(" || [string match DECAP* $n]", "")], "cls", {"OVF_CLS": "DECAP"}),
    ("macro_isBlock_dropped_from_occupancy", [(OCC_H, OCC_H.replace("[$mm isBlock] || ", ""))], "macro_row", {}),
    ("site_align_lo_ceil_to_floor", [("int(ceil(double($g0-$rx)/$sw))", "int(floor(double($g0-$rx)/$sw))")], "align_lo", {}),
    ("site_align_hi_floor_to_ceil", [("int(floor(double($g1-$w-$rx)/$sw))", "int(ceil(double($g1-$w-$rx)/$sw))")], "align_hi", {}),
    ("exact_fit_gap_rejected", [("if {$hi < $lo} continue", "if {$hi <= $lo} continue")], "exactfit", {}),
    ("tie_break_lt_to_le", [("$d < $bestd", "$d <= $bestd")], "tie", {}),
    ("distance_without_x", [("abs($x-$x0)+abs($ry-$y0)", "abs($ry-$y0)")], "nearright", {}),
    ("setOrient_dropped", [("$i setOrient $ror; ", "")], "mxrow", {}),
    ("setOrient_dropped_mx_to_r0", [("$i setOrient $ror; ", "")], "reach", {"OVF_ROW": 3, "OVF_HOLEROW": 8}),
    ("other_cells_changed_guard_off", [("if {$other} { set fail \"$other other cells changed\" }", "")], "sab_scene", {"OVF_SAB": "other"}),
    ("final_check_left_ne0_to_gt1", [("$left != 0 ||", "$left > 1 ||")], "sab_scene", {"OVF_SAB": "noop_blind"}),
    ("check_placement_rc_dropped", [(" || $rc != 0)", ")")], "cp_after_fix", {}),
    ("not_covered_line_dropped", [('puts "OVERLAP NOT COVERED: $cn"; ', '')], "offgrid", {}),
    ("not_covered_says_untouched", [('if {$crc != 0} {', 'if {0} {')], "tall_ovl", {}),
    ("not_covered_count_wrong", [('puts "OVERLAP NOT COVERED: $cn"', 'puts "OVERLAP NOT COVERED: 1"')], "tall_ovl", {}),
    ("cp_count_not_summed", [("incr n $c }", "set n $c }")], "tall_ovl", {}),
    ("overlap_left_line_dropped", [('    puts "OVERLAP LEFT $left"\n', '')], "firm", {}),
    ("overlap_left_count_wrong", [('puts "OVERLAP LEFT $left"', 'puts "OVERLAP LEFT 0"')], "firm", {}),
    ("unknown_option_accepted", [("default {error \"ot_overlap_fix: unknown option $k\"}", "default {}")], "clean", {"OVF_ARGS": "-bogus 1"}),
]


@pytest.mark.parametrize("name,edits,case,env", MUTANTS, ids=[m[0] for m in MUTANTS])
def test_mutant_turns_red(tmp_path_factory, name, edits, case, env):
    control = _run(tmp_path_factory.mktemp("c"), case, SRC, **env)
    mutant = _run(tmp_path_factory.mktemp("m"), case, _edit(SRC, edits), **env)
    assert _sig(mutant) != _sig(control), f"mutant {name} survived on case {case}: its guard is inert"


# EQUIVALENT mutants: no case can tell them apart, and the test says why (so they are not mistaken for an untested guard)
def test_tapcell_prefix_is_covered_by_the_tap_prefix(tmp_path_factory):
    # TAPCELL* is a subset of TAP*: dropping only the TAPCELL* term changes nothing
    m = [(" || [string match TAPCELL* $n]", "")]
    for case, env in (("cls", {"OVF_CLS": "TAPCELL"}), ("tapplaced", {}), ("tapover", {})):
        a = _run(tmp_path_factory.mktemp("c"), case, SRC, **env)
        b = _run(tmp_path_factory.mktemp("m"), case, _edit(SRC, m), **env)
        assert _sig(a) == _sig(b), case


def test_isblock_in_kind_fixed_is_dead_unless_the_finder_lets_macros_through(tmp_path_factory):
    # ot_ov_find skips macros, so ot_ov_kind_fixed never sees one: dropping isBlock there is equivalent ...
    k = [("return [expr {[$m isBlock] || [string match TAPCELL*", "return [expr {[string match TAPCELL*")]
    f = [(FIND_H, FIND_H.replace("[$mm isBlock] || ", ""))]
    a = _run(tmp_path_factory.mktemp("a"), "blk_find", SRC)
    b = _run(tmp_path_factory.mktemp("b"), "blk_find", _edit(SRC, k))
    assert _sig(a) == _sig(b)
    # ... and the finder's own isBlock term is live (a macro under a buffer is then found; the buffer moves) ...
    c = _run(tmp_path_factory.mktemp("c"), "blk_find", _edit(SRC, f))
    assert _sig(c) != _sig(a) and c["insts"]["blkF"][:2] == (540, 1620) and c["insts"]["bufB2"][:2] != (486, 1620)
    # ... and once the finder lets macros through, the isBlock term of kind_fixed is what keeps the macro in place
    d = _run(tmp_path_factory.mktemp("d"), "blk_find", _edit(SRC, f + k))
    assert _sig(d) != _sig(c) and d["insts"]["blkF"][:2] != (540, 1620)


# ---- tt_setup_repair.tcl: the new block EXECUTED on the tiny db (cut out of the real file) -----------------------------------------------------------------
def _tt(tmp_path, case, helper="present", tt_text=None, **env):
    tmp = Path(tmp_path)
    files = {"tt_setup_repair.tcl": tt_text if tt_text is not None else (HERE / "tt_setup_repair.tcl").read_text()}
    helper_file = "helper.tcl" if helper == "present" else "no_such_ot_overlap_fix.tcl"
    rc, out = _exec(tmp, case, SRC, dict(OVF_MODE="tt", OVF_TT="tt_setup_repair.tcl", OVF_TT_HELPER=helper_file, OVF_ODB="step.odb", OVF_OUT="step_out.odb", **env), files)
    fin = re.search(r"OVF_FINAL overlaps=(\d+) check_placement_rc=(\d+)", out)
    insts = {m.group(1): (int(m.group(2)), int(m.group(3)), m.group(4)) for m in re.finditer(r"OVF_INST (\S+) (-?\d+) (-?\d+) (\w+) (\w+) (-?\d+) (-?\d+)", out)}
    return dict(rc=rc, out=out, overlaps=int(fin.group(1)) if fin else None, cp=int(fin.group(2)) if fin else None, insts=insts,
                failodb=(tmp / "step.odb.overlap_fail.odb").exists(), written=(tmp / "step_out.odb").exists(), continued="OVF_TT_CONTINUED" in out)


def test_tt_step_with_the_helper_fixes_the_overlap_and_goes_on(tmp_path):
    r = _tt(tmp_path, "tapover")
    assert r["rc"] == 0 and r["continued"] and r["written"] and not r["failodb"], r["out"][-1200:]
    assert r["overlaps"] == 0 and r["cp"] == 0 and r["insts"]["wire1"][:2] == (648, 1620)
    assert "OT_OVERLAP_FIX tt_setup_repair overlaps 1 moved 1" in r["out"] and "SKIPPED" not in r["out"]


def test_tt_step_with_an_unmovable_overlap_exits_6_and_writes_the_overlap_fail_db(tmp_path):
    r = _tt(tmp_path, "firm")
    assert r["rc"] == 6, r["out"][-1200:]
    assert r["failodb"] and not r["written"] and not r["continued"]
    assert "OVERLAP LEFT 1\n" in r["out"]       # in the step's own log (what the GRT-stage FALLBACK leaves behind)
    assert "OT_TT_SETUP_REPAIR OT_OVERLAP_FIX FAIL tt_setup_repair" in r["out"] and "OT_OVERLAP_FIX STOP: the step ends without a kept db" in r["out"]


def test_tt_step_without_the_helper_says_skipped_and_goes_on(tmp_path):
    r = _tt(tmp_path, "tapover", helper="absent")
    assert r["rc"] == 0 and r["continued"] and r["written"] and not r["failodb"]
    assert "OT_OVERLAP_FIX SKIPPED: ot_overlap_fix.tcl is not staged in this kit" in r["out"]
    assert r["overlaps"] == 1           # nothing was fixed, loudly


TT_MUTANTS = [
    ("tt_exit6_to_exit0", [("exit 6\n}", "exit 0\n}")], "firm", "present"),
    ("tt_fail_db_dropped", [(' -fail_db "$::env(ODB).overlap_fail.odb"', "")], "firm", "present"),
    ("tt_skipped_line_dropped", [('puts "OT_OVERLAP_FIX SKIPPED:', 'puts -nonewline ""; set ::ot_dummy "OT_OVERLAP_FIX SKIPPED:')], "tapover", "absent"),
    ("tt_failure_not_recorded", [("{ puts \"OT_TT_SETUP_REPAIR $::ot_ov_stop\" } else { set ::ot_ov_stop \"\" }", "{ puts \"OT_TT_SETUP_REPAIR $::ot_ov_stop\"; set ::ot_ov_stop \"\" } else { set ::ot_ov_stop \"\" }")], "firm", "present"),
    ("tt_helper_not_sourced", [("      source /work/ot_overlap_fix.tcl\n", "")], "tapover", "present"),
]


@pytest.mark.parametrize("name,edits,case,helper", TT_MUTANTS, ids=[m[0] for m in TT_MUTANTS])
def test_tt_block_mutant_turns_red(tmp_path_factory, name, edits, case, helper):
    base = (HERE / "tt_setup_repair.tcl").read_text()
    a = _tt(tmp_path_factory.mktemp("c"), case, helper)
    b = _tt(tmp_path_factory.mktemp("m"), case, helper, tt_text=_edit(base, edits))
    key = lambda r: (r["rc"], r["failodb"], r["written"], r["continued"], r["overlaps"], "SKIPPED" in r["out"], "OT_OVERLAP_FIX STOP" in r["out"])
    assert key(a) != key(b), f"mutant {name} survived"


# ---- run_kit.sh: the real CTS-stage and GRT-stage steps of the generated runner, executed with a stub `openroad` that exits 6 --------------------------------
def _runner_blocks():
    txt = GEN
    start = txt.index('RUN_KIT = r"""')
    end = txt.index('"""', start + 20)
    rk = txt[start:end]
    c0 = rk.index("    if [ \\$rc = 0 ] && [ -z \\\"\\$OT_S1\\\" ] && [ -z \\\"\\$G5X\\\" ] && [ -f /work/tt_setup_repair.tcl ]")
    c1 = rk.index("fi; fi; fi; \\\n", rk.index("OT_TT_SETUP_REPAIR FALLBACK keep step", c0)) + len("fi; fi; fi; \\\n")
    g0 = rk.index("  if [ \\$rc = 0 ] && [ -n \\\"\\$HM\\\" ] && { [ $GOAL = route ] || [ $GOAL = grt ] || [ $GOAL = finish ]; } && [ -f /work/tt_setup_repair.tcl ] && grep -Eq '^(grt|both)'")
    g1 = rk.index("fi; fi; fi; fi; \\\n", rk.index("class=tt_setup_repair_fallback", g0)) + len("fi; fi; fi; fi; \\\n")
    return rk[c0:c1], rk[g0:g1]


def _kit_step(tmp_path, which, shim_rc, mutate=None):
    """runs the generated runner's step text as the runner does (inside a double-quoted bash -c), /work -> the temp dir; stub openroad: exit shim_rc"""
    w = Path(tmp_path)
    cts, grt = _runner_blocks()
    block = cts if which == "cts" else grt
    if mutate:
        block = _edit(block, mutate)
    block = block.replace("/work/", f"{w}/")
    odbname = "4_cts.odb" if which == "cts" else "5_1_grt.odb"
    res = w / "run" / "results" / "asap7" / "d" / "base"
    res.mkdir(parents=True)
    (res / odbname).write_text("ORIGINAL")
    (w / "tt_setup_repair.tcl").write_text("# stub\n")
    (w / "tt_setup_repair.on").write_text("both\n")
    shutil.copy(HERE / "tt_setup_keep.py", w / "tt_setup_keep.py")
    (w / "bin").mkdir()
    stub = w / "bin" / "openroad"
    stub.write_text(f"""#!/bin/bash
echo "stub openroad $* MEASURE=${{OT_TT_SETUP_MEASURE:-}}" >> {w}/stub.log
if [ "${{OT_TT_SETUP_MEASURE:-}}" = 1 ]; then echo "OT_TT_SETUP_REPAIR measure TT setup wns -5.00 tns -20.00"; exit 0; fi
echo "OT_TT_SETUP_REPAIR before TT setup wns -10.00 tns -50.00"
echo REPAIRED > "$OUT"       # a failing step may leave a partial output: the runner must remove it
exit {shim_rc}
""")
    stub.chmod(0o755)
    inner = f'rc=0; HM=1; OT_S1=; G5X=; {block} echo RC_AFTER=\\$rc'
    script = w / "outer.sh"
    script.write_text(f'GOAL=route\nbash -c "{inner}"\n')
    p = subprocess.run(["bash", str(script)], capture_output=True, text=True, timeout=120, env={"PATH": f"{w}/bin:{os.environ['PATH']}", "HOME": str(w)})
    log = lambda n: (w / n).read_text() if (w / n).exists() else ""
    return dict(out=p.stdout + p.stderr, rc_after=(re.search(r"RC_AFTER=(\d+)", p.stdout) or [None, None])[1], odb=(res / odbname).read_text(), tt_left=(res / (odbname + ".tt")).exists(),
                fallback=log("tt_setup_repair_fallback.log"), failpost=(w / "FAIL_POSTCTS").exists(), stub=log("stub.log"))


def test_runner_cts_step_exit_6_keeps_the_unrepaired_db_and_stops_the_kit_with_a_fail_postcts_line(tmp_path):
    # exit 6 of the step (overlap STOP) is a non-zero step rc like any other: 4_cts.odb stays UNREPAIRED, the temp db is removed, a FAIL_POSTCTS marker is
    # written and rc becomes 4 (the kit stops there; it does NOT continue with the repaired-or-not db and does NOT hang).  NOTE: this is a stop, not the
    # FALLBACK (kit goes on) the GRT-stage step does.
    r = _kit_step(tmp_path, "cts", 6)
    assert "tt_setup_repair.tcl" in r["stub"], r["out"]
    assert r["rc_after"] == "4" and r["odb"] == "ORIGINAL" and not r["tt_left"] and r["failpost"], r["out"]
    assert "FAIL_POSTCTS CTS_REPAIR_TCL_ERROR tt_setup_repair step rc 6" in r["fallback"]


def test_runner_cts_step_exit_0_keeps_the_repaired_db(tmp_path):
    r = _kit_step(tmp_path, "cts", 0)        # control: the same step text with a stub that repairs and reloads better -> the repaired db replaces 4_cts.odb
    assert r["rc_after"] == "0" and r["odb"].strip() == "REPAIRED" and not r["tt_left"] and not r["failpost"], r["out"]


def test_runner_grt_step_exit_6_falls_back_to_the_unrepaired_db_and_goes_on(tmp_path):
    r = _kit_step(tmp_path, "grt", 6)
    assert "tt_setup_repair.tcl" in r["stub"], r["out"]
    assert r["rc_after"] == "0" and r["odb"] == "ORIGINAL" and not r["tt_left"], r["out"]
    assert "OT_TT_SETUP_REPAIR FALLBACK grt step rc 6" in r["fallback"] and "class=tt_setup_repair_fallback" in r["fallback"]


def test_runner_grt_step_exit_0_keeps_the_repaired_db(tmp_path):
    r = _kit_step(tmp_path, "grt", 0)
    assert r["rc_after"] == "0" and r["odb"].strip() == "REPAIRED" and not r["tt_left"] and "FALLBACK" not in r["fallback"], r["out"]


RK_MUTANTS = [
    ("rk_cts_nonzero_rc_ignored", "cts", [("[ -f /work/probe_through.on ] || rc=4;", "[ -f /work/probe_through.on ] || true;")], "rc_after"),
    ("rk_cts_tmp_db_kept", "cts", [("elif [ \\$trc != 0 ] || [ ! -s \\\"\\$TC4.tt\\\" ]; then rm -f \\\"\\$TC4.tt\\\";", "elif [ \\$trc != 0 ] || [ ! -s \\\"\\$TC4.tt\\\" ]; then ")], "tt_left"),
    ("rk_grt_failed_db_kept", "grt", [("else rm -f \\\"\\$TG5.tt\\\" ", "else ")], "tt_left"),
]


@pytest.mark.parametrize("name,which,edits,field", RK_MUTANTS, ids=[m[0] for m in RK_MUTANTS])
def test_runner_mutant_turns_red(tmp_path_factory, name, which, edits, field):
    a = _kit_step(tmp_path_factory.mktemp("c"), which, 6)
    b = _kit_step(tmp_path_factory.mktemp("m"), which, 6, mutate=edits)
    assert a[field] != b[field], f"mutant {name} survived"
