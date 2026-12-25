"""dpl_unstick kit hook.  Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_dpl_unstick.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dpl_unstick as U  # noqa: E402


def kit(tmp_path, text):
    (tmp_path / "config.mk").write_text(text)
    return tmp_path


def test_diamond_kit_gets_the_hook_last_and_once(tmp_path):
    k = kit(tmp_path, "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {856 2912}\n"
                      "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n")
    assert U.install(k) and U.install(k)
    cfg = (k / "config.mk").read_text()
    assert cfg.count("PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl") == 1
    chain = (k / U.CHAIN).read_text().split("\n")
    assert chain[1:3] == ["source /work/face_flops_release.tcl", "source /work/dpl_unstick.tcl"]
    assert "OT_DPL_UNSTICK" in (k / U.TCL).read_text()


def test_other_legalizer_kit_is_unchanged(tmp_path):
    k = kit(tmp_path, "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n")
    assert not U.install(k) and not (k / U.TCL).exists()
    assert (k / "config.mk").read_text() == "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n"


def test_spread_fragmented_rows_and_partial_site_blockage():
    from dpl_unstick_spread import seeds

    data = """R 1 2 4 2 4 s
R 11 2 4 2 4 s
B 4 1 6 3
M 3 2 7 6 s
M 3 2 7 6 s
"""
    assert seeds(data.splitlines()) == [(11, 2), (15, 2)]


def test_spread_reserves_wide_cells_first():
    from dpl_unstick_spread import seeds

    data = """R 0 0 3 1 4 s
R 6 0 1 1 4 s
M 3 0 4 4 s
M 3 0 6 4 s
"""
    assert seeds(data.splitlines()) == [(6, 0), (0, 0)]


def test_spread_rejects_incomplete_or_incompatible_grid():
    import pytest
    from dpl_unstick_spread import seeds

    for fault in ["R 1 0 1 1 2 other",
                  "M 0 0 1 4 s", "M 0 0 1 2 other", "R 0 1 1 1 2 s"]:
        with pytest.raises(ValueError):
            seeds(["R 0 0 1 1 2 s", fault, "M 0 0 1 2 s"])


def test_spread_keeps_distant_or_blocked_anchors():
    from dpl_unstick_spread import seeds

    # The nearest available fragmented row is 129 rows away.
    assert seeds(["R 0 0 3 1 4 s", "B 0 0 3 4", "R 0 516 3 1 4 s",
                  "M 0 0 1 4 s"]) == [None]
    assert seeds(["R 0 0 1 1 4 s", "M 0 0 1 4 s"]) == [None]


def test_spread_uses_whole_footprint_and_reserves_kept_anchors():
    from dpl_unstick_spread import seeds

    # Occupied x=3..5 touches sites [2,4) and [4,6). A wide cell
    # cannot fit. Its seed [6,10) stays protected against the narrow cell.
    assert seeds(["R 0 0 5 2 4 s", "B 3 0 5 4", "M 6 0 10 4 s",
                  "M 4 0 6 4 s"]) == [None, (0, 0)]

def test_spread_is_generation_only(tmp_path, monkeypatch):
    import base64
    import pytest

    cfg = "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n"
    old = kit(tmp_path, cfg)
    monkeypatch.delenv("OT_DPL_SPREAD", raising=False)
    assert U.install(old)
    assert b"proc ot_unstick::spread" not in (old / U.TCL).read_bytes()
    monkeypatch.setenv("OT_DPL_SPREAD", "1")
    with pytest.raises(ValueError, match="fresh kit"):
        U.install(old)
    new = tmp_path / "new"
    new.mkdir()
    assert U.install(kit(new, cfg)) and U.install(new)
    body = (new / U.TCL).read_bytes()
    assert b"proc ot_unstick::spread" in body
    assert base64.b64encode((U.HERE / "dpl_unstick_spread.py").read_bytes()) in body


def test_vertical_rows_and_fenced_design_refused():
    import subprocess

    prog = """
source dpl_unstick_spread.tcl
proc block {op} {
    if {$op eq "getRows"} {return row}
    return {}
}
proc row {op} {
    if {$op eq "getSite"} {return site}
    if {$op eq "getDirection"} {return VERTICAL}
    error "unexpected row query"
}
proc site {op} {return CORE}
proc fenced {op} {return some_region}
foreach design {block fenced} {
    catch {ot_unstick::spread $design {inst 1}} msg
    puts $msg
}
"""
    proc = subprocess.run(["tclsh"], input=prog, text=True, capture_output=True,
                          cwd=U.HERE, check=True)
    assert "horizontal" in proc.stdout and "regions/groups" in proc.stdout
