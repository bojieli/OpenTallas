"""Run with python3 -m pytest -q tools/die_plan/test_dpl_row_seed.py."""
import base64
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dpl_unstick as U  # noqa: E402
from dpl_row_seed import cut, seeds  # noqa: E402


def test_cut_disjoint_fragments_and_repeated_obstacles():
    row = [(0, 3), (5, 7), (9, 13)]
    cut(row, 2, 11)
    cut(row, 1, 11)
    assert row == [(0, 1), (11, 13)]
    cut(row, 11, 13)
    assert row == [(0, 1)]


def test_fence_is_exclusive_and_clipped_to_real_fragments():
    # Both cells start inside. The member must avoid the central gap.
    assert seeds(["G 2 4 40", "F 5 2 17 6", "R 13 2 21 6", "R 1 2 7 6",
                  "M 7 2 11 6 1", "M 7 2 11 6 0"]) == [(13, 2), (1, 2)]


def test_partial_site_blockage_spans_two_rows():
    assert seeds(["G 2 4 10", "R 1 2 9 6", "R 1 6 9 10", "B 2 5 4 7",
                  "M 1 2 5 6 0", "M 1 6 5 10 0"]) == [(5, 2), (5, 6)]


def test_wide_first_and_stable_ties():
    assert seeds(["G 1 4 10", "R 0 0 3 4", "R 6 0 8 4",
                  "M 0 0 1 4 0", "M 0 0 1 4 0", "M 0 0 3 4 0"]) == [(6, 0), (7, 0), (0, 0)]


def test_skip_too_narrow_right_fragment_and_choose_nearer_than_left():
    assert seeds(["G 1 2 20", "R 0 0 8 2", "R 11 0 12 2", "R 13 0 25 2",
                  "M 10 0 18 2 0"]) == [(13, 0)]


def test_even_distance_prefers_upper_row_and_rounds_half_up():
    assert seeds(["G 2 4 3", "R 1 0 9 4", "R 1 4 9 8", "M 2 2 4 6 0"]) == [(3, 4)]


@pytest.mark.parametrize("fault", [
    "R 0 0 4 4", "R 5 4 9 8", "M 0 0 1 4 0", "M 0 0 2 8 0", "M 0 0 2 4 1",
    "B 0 0 4 4", "M 20 0 22 4 0", "M 0 0 8 4 0",
])
def test_fail_closed(fault):
    with pytest.raises(ValueError):
        seeds(["G 2 4 4", "R 0 0 4 4", fault, "M 0 0 2 4 0"])


def test_opt_in_seals_helper_in_kit(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_DPL_SPREAD", raising=False)
    monkeypatch.delenv("OT_DPL_ROW_SEED", raising=False)
    for name in ("default", "seeded"):
        kit = tmp_path / name
        kit.mkdir()
        (kit / "config.mk").write_text("export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n")
        if name == "default":
            assert U.install(kit)
            assert (kit / U.TCL).read_bytes() == (U.HERE / U.TCL).read_bytes()
            monkeypatch.setenv("OT_DPL_ROW_SEED", "1")
            with pytest.raises(ValueError, match="fresh kit"):
                U.install(kit)
        else:
            assert U.install(kit) and U.install(kit)
            body = (kit / U.TCL).read_bytes()
            assert body.startswith((U.HERE / U.TCL).read_bytes())
            assert base64.b64encode((U.HERE / "dpl_row_seed.py").read_bytes()) in body
            monkeypatch.setenv("OT_DPL_SPREAD", "1")
            with pytest.raises(ValueError, match="choose only one"):
                U.install(kit)
            monkeypatch.delenv("OT_DPL_SPREAD")
            monkeypatch.delenv("OT_DPL_ROW_SEED")
            with pytest.raises(ValueError, match="fresh kit"):
                U.install(kit)


def test_pressure_reserves_constrained_neighborhood_first():
    # The narrow cell can only use the left span. The wider cell can use the
    # right span too, but wide-first exhausts the left one before it gets there.
    lines = ["G 1 1 16", "R 0 0 4 1", "R 20 0 24 1"]
    lines.extend(f"R 8 {y} 10 {y+1}" for y in range(5))
    lines.extend(["M 8 0 12 1 0", "M 0 0 3 1 0"])
    with pytest.raises(ValueError, match="no row span"):
        seeds(lines)
    assert seeds(lines, pressure=True) == [(20, 0), (0, 0)]
    with pytest.raises(ValueError, match="no row span"):
        seeds(lines + ["M 0 0 3 1 0"], pressure=True)


def test_pressure_keeps_fence_domains_and_odd_grid():
    lines = ["G 3 4 32", "F 7 0 13 4", "R 1 0 19 4", "B 1 0 7 4",
             "M 8 0 14 4 0", "M 15 0 21 4 1"]
    assert seeds(lines, pressure=True) == [(13, 0), (7, 0)]


@pytest.mark.parametrize("mode", ["1", "pressure"])
def test_installed_tcl_runs_with_serialized_geometry(tmp_path, monkeypatch, mode):
    import subprocess

    monkeypatch.setenv("OT_DPL_ROW_SEED", mode)
    monkeypatch.delenv("OT_DPL_SPREAD", raising=False)
    (tmp_path / "config.mk").write_text("export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n")
    assert U.install(tmp_path)
    # Load only the new extension. The original hook runs on the real database first.
    body = (tmp_path / U.TCL).read_bytes()[len((U.HERE / U.TCL).read_bytes()):]
    assert (b"$output --pressure" in body) == (mode == "pressure")
    (tmp_path / "rows.tcl").write_bytes(body)
    program = """
namespace eval ord {}
proc ord::get_db_block {} {return block}
proc block {op} {
    dict get {getRows row getRegions {} getGroups {} getInsts cell
              getBlockages {} getDbUnitsPerMicron 1000} $op
}
proc row {op} {
    dict get {getSite site getDirection HORIZONTAL getOrient R0 getSpacing 2 getBBox span} $op
}
proc site {op} {dict get {getName s getClass CORE getWidth 2 getHeight 4} $op}
proc span {op} {dict get {xMin 0 yMin 0 xMax 8 yMax 4} $op}
proc footprint {op} {dict get {xMin 1 yMin 0 xMax 3 yMax 4} $op}
proc master {op} {dict get {isBlock 0 getSite site} $op}
proc cell {op args} {
    if {$op eq "setLocation"} {puts "MOVE $args"; return}
    dict get {getName inst getPlacementStatus PLACED getMaster master getBBox footprint
              getLocation {1 0} getOrient R0} $op
}
set ::env(OT_DPL_UNSTICK) 0
source rows.tcl
set ::env(OT_DPL_UNSTICK) 1
source rows.tcl
"""
    (tmp_path / "test.tcl").write_text(program)
    proc = subprocess.run(["tclsh", "test.tcl"], cwd=tmp_path, check=True, text=True, capture_output=True)
    assert proc.stdout.splitlines() == ["MOVE 2 0", "OT_DPL_ROW_SEED moved 1 of 1 movable cells before legalization"]


def test_pressure_mode_is_sealed_without_runtime_environment(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_DPL_SPREAD", raising=False)
    monkeypatch.setenv("OT_DPL_ROW_SEED", "pressure")
    (tmp_path / "config.mk").write_text("export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n")
    assert U.install(tmp_path) and U.install(tmp_path)
    cfg = (tmp_path / "config.mk").read_bytes()
    contents = (tmp_path / U.TCL).read_bytes()
    monkeypatch.setenv("OT_DPL_ROW_SEED", "1")
    with pytest.raises(ValueError, match="fresh kit"):
        U.install(tmp_path)
    assert (tmp_path / "config.mk").read_bytes() == cfg
    assert (tmp_path / U.TCL).read_bytes() == contents


@pytest.mark.parametrize("line", [
    "export PRE_DETAIL_PLACE_TCL := /work/user.tcl",
    "export PRE_DETAIL_PLACE_TCL += /work/user.tcl",
    "export PRE_DETAIL_PLACE_TCL ?= /work/user.tcl",
    "PRE_DETAIL_PLACE_TCL = /work/user.tcl",
    "export PRE_DETAIL_PLACE_TCL = $(PRE)",
    "export PRE_DETAIL_PLACE_TCL = /work/user.tcl;exit",
    "export PRE_DETAIL_PLACE_TCL = /work/missing.tcl",
    "export PRE_DETAIL_PLACE_TCL = /work/../user.tcl",
    "export PRE_DETAIL_PLACE_TCL = /work/user.tcl \\",
    "ifeq (x,x)\nexport PRE_DETAIL_PLACE_TCL = /work/user.tcl\nendif",
    "override export PRE_DETAIL_PLACE_TCL = /work/user.tcl\nexport PRE_DETAIL_PLACE_TCL = /work/user.tcl",
    "override export DETAIL_PLACEMENT_ARGS := -use_diamond_legalizer",
    "export DETAIL_PLACEMENT_ARGS = -other # -use_diamond_legalizer",
    "override export DETAIL_PLACEMENT_ARGS =\nexport DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer",
])
def test_pressure_rejects_ambiguous_make_before_mutation(tmp_path, monkeypatch, line):
    monkeypatch.setenv("OT_DPL_ROW_SEED", "pressure")
    cfg = tmp_path / "config.mk"
    (tmp_path / "user.tcl").write_text("puts original\n")
    text = f"export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n{line}\n"
    cfg.write_text(text)
    if "# -use_diamond" in line:
        assert not U.install(tmp_path)
    else:
        with pytest.raises(ValueError):
            U.install(tmp_path)
    assert cfg.read_text() == text
    assert not (tmp_path / U.CHAIN).exists() and not (tmp_path / U.TCL).exists()


def test_pressure_keeps_original_literal_hook_and_detects_stale_chain(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_DPL_ROW_SEED", "pressure")
    (tmp_path / "user.tcl").write_text("puts original\n")
    (tmp_path / "config.mk").write_text(
        "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n"
        "override export PRE_DETAIL_PLACE_TCL = /work/user.tcl # source first\n")
    assert U.install(tmp_path) and U.install(tmp_path)
    chain = tmp_path / U.CHAIN
    assert chain.read_text().splitlines()[-2:] == ["source /work/user.tcl", "source /work/dpl_unstick.tcl"]
    chain.write_text("source /work/dpl_unstick.tcl\n")
    with pytest.raises(ValueError, match="fresh kit"):
        U.install(tmp_path)
