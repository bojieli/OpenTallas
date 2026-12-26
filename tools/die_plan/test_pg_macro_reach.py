"""PG-AUDIT/EARLYCHK: only a measured unconnected macro supply pin shape stops a build; everything else is report-only."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_macro_reach as R  # noqa: E402

W = "W\tVDD\t{}\t{}\t{}\t{}\t{}"
V = "V\tVDD\t{}\t{}\t{}\t{}\t{}\t{}"
T = "T\tVDD\t{}\t{}\t{}\t{}\t{}"
M = "M\tVDD\t{}\tsram\tVDD\t{}\t{}\t{}\t{}\t{}\t{}\t{}"          # inst open port layer box


def grid():
    """main grid: M5 rail + M6 strap joined by a via, with a block terminal on the strap; plus a second strap"""
    return ["I\tu0\tsram\t2",
            W.format("M2", 0, 0, 100000, 20), W.format("M2", 0, 1000, 100000, 1020),
            W.format("M6", 50000, 0, 50100, 90000), V.format("M2", "M6", 50000, 0, 50100, 20),
            V.format("M2", "M6", 50000, 1000, 50100, 1020), T.format("M6", 50000, 89000, 50100, 90000)]


def judge(lines):
    return R.judge(list(lines) + ["END"])


def pin(inst="u0", port=0, x=20000, open_=0, layer="M4"):
    return M.format(inst, open_, port, layer, x, 40000, x + 100, 41000)


def tap(x=20000):
    """pdngen via from the pin up to an M5 rail that reaches the M6 strap"""
    return [V.format("M4", "M5", x, 40000, x + 100, 40100), W.format("M5", x, 40000, 50100, 40100),
            V.format("M5", "M6", 50000, 40000, 50100, 40100)]


def test_powered_macro_passes():
    r = judge(grid() + tap() + [pin()])
    assert (r["verdict"], r["pin_shapes"], r["unconnected_pin_shapes"]) == ("PASS", 1, 0)


def test_unpowered_macro_stops():                      # the failing control: pin rails with no via at all
    r = judge(grid() + tap() + [pin(), pin("u1", 0, 70000), pin("u1", 1, 80000)])
    assert r["verdict"] == "STOP" and r["macros_unconnected"] == 1
    assert r["unconnected"] == [dict(inst="u1", master="sram", pin="VDD", net="VDD", pin_shapes=2, unconnected=2)]
    assert "u1 (sram) pin VDD net VDD: 2/2" in "\n".join(R.report(r, "floorplan"))


def test_floating_grid_over_macro_stops():             # straps and vias over the pins that never reach the grid
    lines = grid() + [pin(x=70000), V.format("M4", "M5", 70000, 40000, 70100, 40100), W.format("M5", 70000, 40000, 71000, 40100)]
    assert judge(lines)["verdict"] == "STOP"


def test_crossing_on_other_layer_is_not_a_connection():
    assert judge(grid() + [W.format("M5", 20000, 40000, 50100, 40100), pin()])["verdict"] == "STOP"


def test_shapes_of_one_port_are_connected_inside_the_macro():
    assert judge(grid() + tap() + [pin(), pin(x=80000)])["verdict"] == "PASS"
    assert judge(grid() + tap() + [pin(), pin(port=1, x=80000)])["verdict"] == "STOP"


def test_island_with_own_terminal_is_report_only():    # KV PHY VSS / HEAD hd_serdes
    isl = [pin(x=70000), V.format("M4", "M7", 70000, 40000, 70100, 40100), W.format("M7", 70000, 40000, 70100, 45000),
           T.format("M7", 70000, 44000, 70100, 45000)]
    r = judge(grid() + isl)
    assert r["verdict"] == "PASS" and r["nets"]["VDD"]["islands_with_own_terminal"] == 1
    assert any("island" in n for n in r["notes"])


def test_main_grid_without_terminals_counts_as_connected():
    lines = [x for x in grid() + tap() + [pin()] if not x.startswith("T")]
    assert judge(lines)["verdict"] == "PASS"


def test_floating_stub_is_report_only():
    r = judge(grid() + tap() + [pin(), W.format("M3", 90000, 90000, 90100, 90100)])
    assert r["verdict"] == "PASS" and r["nets"]["VDD"]["floating_pieces_without_macro_pin"] == 1


def test_macro_without_supply_pin_and_open_iterm_on_grid_are_report_only():
    r = judge(grid() + tap() + ["I\tu9\tbare\t0", pin(open_=1)])
    assert r["verdict"] == "PASS" and any("bare" in n for n in r["notes"]) and any("no net" in n for n in r["notes"])


def test_open_iterm_touching_nothing_stops():
    assert judge(grid() + [pin(open_=1)])["verdict"] == "STOP"
    assert judge(grid() + ["O\tu1\tsram\tVDDX\t4"])["verdict"] == "STOP"


def test_cli_stop_writes_verdict_and_marker_and_never_overwrites(tmp_path, capsys):
    d = tmp_path / "d.tsv"
    d.write_text("\n".join(grid() + [pin(), "END"]) + "\n")
    assert R.main(["judge", str(d), "--stage", "floorplan", "--out", str(tmp_path)]) == R.STOP_RC
    first = (tmp_path / "pg_macro_reach_floorplan.json").read_text()
    assert json.loads(first)["verdict"] == "STOP"
    assert "FAIL_PREFLOOR pg_macro_unpowered" in (tmp_path / "FAIL_PREFLOOR").read_text()
    d.write_text("\n".join(grid() + tap() + [pin(), "END"]) + "\n")
    assert R.main(["judge", str(d), "--stage", "floorplan", "--out", str(tmp_path)]) == 0
    assert (tmp_path / "pg_macro_reach_floorplan.json").read_text() == first
    assert json.loads((tmp_path / "pg_macro_reach_floorplan.2.json").read_text())["verdict"] == "PASS"


@pytest.mark.parametrize("body", [None, "garbage\n", "W\tVDD\tM2\tx\n", "\n".join(grid() + [pin()]) + "\n"])   # last: truncated
def test_a_check_that_cannot_run_is_report_only(tmp_path, capsys, body):
    d = tmp_path / "d.tsv"
    if body is not None:
        d.write_text(body)
    assert R.main(["judge", str(d), "--stage", "place", "--out", str(tmp_path)]) == 0
    assert "NOT_RUN (report only)" in capsys.readouterr().out
    assert not (tmp_path / "FAIL_PREFLOOR").exists()


PDN = "source x\npdngen\nsource_step_tcl POST PDN\nreport_design_area\n\norfs_write_db $::env(RESULTS_DIR)/2_4_floorplan_pdn.odb\n"
DPL = ("if { $result != 0 } {\n  orfs_write_db $::env(RESULTS_DIR)/3_5_place_dp-failed.odb\n}\n"
       "orfs_write_db $::env(RESULTS_DIR)/3_5_place_dp.odb\n")


def test_patch_hooks_before_the_stage_db_write(tmp_path):
    (tmp_path / "pdn.tcl").write_text(PDN)
    (tmp_path / "detail_place.tcl").write_text(DPL)
    R.patch(tmp_path, "/work")
    for name, stage, db in (("pdn.tcl", "floorplan", "2_4_floorplan_pdn"), ("detail_place.tcl", "place", "3_5_place_dp")):
        s = (tmp_path / name).read_text()
        assert s.index(f"ot_pg_macro_reach {stage} /work") < s.index(f"orfs_write_db $::env(RESULTS_DIR)/{db}.odb")
    before = (tmp_path / "pdn.tcl").read_text()
    assert all("already patched" in x for x in R.patch(tmp_path, "/work")) and (tmp_path / "pdn.tcl").read_text() == before


def test_patch_with_unknown_scripts_is_report_only(tmp_path):
    (tmp_path / "pdn.tcl").write_text("nothing here\n")
    out = R.patch(tmp_path, "/work")
    assert all("NOT_RUN (report only)" in x for x in out) and (tmp_path / "pdn.tcl").read_text() == "nothing here\n"


def test_make_wrapper_installs_the_hook_and_kits_get_the_files(tmp_path):
    import core_flow
    kit, scripts = tmp_path / "kit", tmp_path / "scripts"
    kit.mkdir(), scripts.mkdir()
    core_flow.stage_grt183(kit)
    assert all((kit / f).is_file() for f in core_flow.PG_MACRO_REACH_FILES)
    (kit / "config.mk").write_text("")
    (scripts / "pdn.tcl").write_text(PDN)
    (scripts / "detail_place.tcl").write_text(DPL)
    env = dict(os.environ, OT_GRT183_WORK=str(kit), OT_GRT183_SCRIPTS=str(scripts))
    sh = shutil.which("bash")
    r = subprocess.run([sh, str(kit / "grt183_make.sh"), "true"], env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "ot_pg_macro_reach floorplan" in (scripts / "pdn.tcl").read_text()
    # an old kit (no helper files): the wrapper leaves the scripts alone
    (kit / "pg_macro_reach.py").unlink()
    (scripts / "pdn.tcl").write_text(PDN)
    r = subprocess.run([sh, str(kit / "grt183_make.sh"), "true"], env=env, capture_output=True, text=True)
    assert r.returncode == 0 and (scripts / "pdn.tcl").read_text() == PDN


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("case,want_rc,want", [("dumpcrash", 0, "dump failed: odb broke"), ("nomacro", 0, "PASS: no hard macro"),
                                              ("tool", 0, "judge failed"), ("nopython", 0, "NOT_RUN (report only)"),
                                              ("partial", 0, "dump failed"), ("pass", 0, "PASS: 1 hard macro"),
                                              ("stop", 1, "OT_PG_MACRO_REACH STOP place")])
def test_tcl_hook_stops_only_on_a_measured_unconnected_pin(tmp_path, case, want_rc, want):
    if case == "tool":
        (tmp_path / "pg_macro_reach.py").write_text("raise SystemExit(3)\n")
    elif case != "nopython":
        shutil.copyfile(HERE / "pg_macro_reach.py", tmp_path / "pg_macro_reach.py")
    lines = grid() + (tap() if case == "pass" else []) + [pin()] + ([] if case == "partial" else ["END"])
    body = "\n".join(f'puts $f "{x}"' for x in (s.replace("\t", "\\t") for s in lines))
    dump = {"dumpcrash": 'error "odb broke"', "partial": body + '\nerror "odb broke half way"'}.get(case, body)
    macros = "" if case == "nomacro" else "u0"
    t = tmp_path / "t.tcl"
    t.write_text(f"source {HERE / 'pg_macro_reach.tcl'}\nproc ot_pg_mr_macros {{}} {{return {{{macros}}}}}\n"
                 f"proc ot_pg_mr_dump {{f m}} {{\n{dump}\n}}\nproc write_db {{f}} {{puts \"WROTE $f\"}}\n"
                 f"ot_pg_macro_reach place {tmp_path} {tmp_path}/failed.odb\n")
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert r.returncode == want_rc and want in r.stdout + r.stderr, r.stdout + r.stderr
    assert ("WROTE" in r.stdout) == (case == "stop")


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("jog_file,stage,off,want_rc", [(True, "floorplan", False, 0),     # jog runs, macro reaches the grid -> PASS
                                                       (False, "floorplan", False, 1),    # failing control: no jog file -> the sealed macro STOPs
                                                       (True, "floorplan", True, 1),      # OT_PG_JOG=0 -> STOP (jog inert)
                                                       (True, "place", False, 1)])        # jog is a floorplan-stage step only
def test_jog_runs_before_the_floorplan_judge_and_is_what_connects_a_sealed_macro(tmp_path, jog_file, stage, off, want_rc):
    """S81-DSDV-REP 12-05: ot_s81sl_xrt1 VDD pins are sealed under the macro's M6 obstruction (no M5->M6 via exists).  The stub jog
    below stands for pg_macro_jog.tcl's ot_pg_macro_jog: once it ran, the dump shows the pin connected."""
    shutil.copyfile(HERE / "pg_macro_reach.py", tmp_path / "pg_macro_reach.py")
    if jog_file:
        (tmp_path / "pg_macro_jog.tcl").write_text("proc ot_pg_macro_jog {} {\n set ::jogged 1\n puts OT_PG_JOG_RAN\n}\n")
    unconn = "\n".join(f'puts $f "{x}"' for x in (s.replace("\t", "\\t") for s in grid() + [pin()] + ["END"]))
    conn = "\n".join(f'puts $f "{x}"' for x in (s.replace("\t", "\\t") for s in grid() + tap() + [pin()] + ["END"]))
    t = tmp_path / "t.tcl"
    t.write_text(f"source {HERE / 'pg_macro_reach.tcl'}\nproc ot_pg_mr_macros {{}} {{return u0}}\n"
                 f"proc ot_pg_mr_dump {{f m}} {{\n if {{[info exists ::jogged]}} {{\n{conn}\n}} else {{\n{unconn}\n}}\n}}\n"
                 f"proc write_db {{f}} {{}}\nif {{{int(off)}}} {{set ::env(OT_PG_JOG) 0}}\n"
                 f"ot_pg_macro_reach {stage} {tmp_path} {tmp_path}/failed.odb\n")
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    out = r.stdout + r.stderr
    assert r.returncode == want_rc, out
    assert ("OT_PG_JOG_RAN" in out) == (jog_file and stage == "floorplan" and not off), out


def test_pg_macro_jog_ships_in_every_kit_and_is_a_floorplan_input(tmp_path):
    import core_flow
    assert "pg_macro_jog.tcl" in core_flow.PG_MACRO_REACH_FILES and (HERE / "pg_macro_jog.tcl").is_file()
    kit = tmp_path / "kit"
    kit.mkdir()
    core_flow.stage_grt183(kit)
    assert (kit / "pg_macro_jog.tcl").is_file()
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_resume
    assert kit_resume.RUNNER_ROOTS["pg_macro_jog.tcl"] == "floorplan"


def strap(length, vias):
    """a core supply strap on M4, `length` long, with vias up to the grid at the y places given"""
    lines = grid() + [M.format("u0", 0, 0, "M4", 20000, 0, 20100, length)]
    for y in vias:
        lines += [V.format("M4", "M5", 20000, y, 20100, y + 100), W.format("M5", 20000, y, 50100, y + 100),
                  V.format("M5", "M6", 50000, y, 50100, y + 100)]
    return lines


@pytest.mark.parametrize("length,vias,stretches,longest", [
    (80000, [1000, 40000, 75000], 0, 0),
    (200000, [1000, 40000], 1, 159.9),          # nothing above the last 160 um
    (200000, [80000], 2, 120.0),                # both ends
    (200000, [1000, 100000, 195000], 2, 99.0)])
def test_supply_strap_over_core_without_via_warns_and_never_stops(length, vias, stretches, longest):
    r = judge(strap(length, vias))
    assert r["verdict"] == "PASS"
    text = "\n".join(R.report(r, "floorplan"))
    if not stretches:
        assert r["strap_gaps"] == [] and "without via" not in text
        return
    assert [(g["inst"], g["layer"], g["stretches"], g["longest_um"]) for g in r["strap_gaps"]] == [("u0", "M4", stretches, longest)]
    assert f"WARNING (report only): supply strap over core without via for more than 50 um: {stretches} stretch(es) on 1 core(s)" in text


def test_a_shape_reached_only_through_its_port_is_counted_in_a_note():
    r = judge(grid() + tap() + [pin(), pin(x=80000)])
    assert r["verdict"] == "PASS" and r["port_only_pin_shapes"] == 1
    assert any("only through another shape of the same LEF port" in n for n in r["notes"])
    assert judge(grid() + tap() + [pin()])["port_only_pin_shapes"] == 0


def test_a_pin_on_a_layer_that_is_no_metal_number_does_not_break_the_strap_report():
    lines = strap(200000, [80000]) + [M.format("u0", 0, 0, "Pad", 60000, 0, 60100, 200000)]
    r = judge(lines)                                        # int("ad") would turn the whole check into NOT_RUN
    assert [(g["layer"], g["stretches"]) for g in r["strap_gaps"]] == [("M4", 2)]
