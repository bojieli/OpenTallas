"""clock_free_bays: routing obstructions of the database reach the map (DIE-HEAD 12-24).
ODB write_def drops them, so the dump script appends a BLOCKAGES section; the map warns only when M2-M7 obstructions are NOT read."""
import ast
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_free_bays as B  # noqa: E402


def test_dump_script_is_valid_python_and_appends_blockages():
    ast.parse(B.ODB_DUMP.replace("@ODB@", "x.odb").replace("@CELLS@", "[]"))
    assert "BLOCKAGES" in B.ODB_DUMP and "getObstructions" in B.ODB_DUMP and "obs_m2_m7" in B.ODB_DUMP


def test_warning_only_for_dropped_m2_m7():
    assert B.dropped_obstruction_warning({"obs_m2_m7": 0}, {"obstructions": 0}) is None          # hd_tile: 5751 on M8 only
    assert B.dropped_obstruction_warning({"obs_m2_m7": 804}, {"obstructions": 804}) is None      # all read from the DEF
    w = B.dropped_obstruction_warning({"obs_m2_m7": 804}, {"obstructions": 0})
    assert w and "804" in w and "obstruction" in w                                                # dropped: named


def test_warning_breaks_when_the_rule_breaks():
    # mutation check: a rule that warns on any obstruction would fire for the M8-only case
    assert B.dropped_obstruction_warning({"obs_m2_m7": 0, "obstructions": 5751}, {"obstructions": 0}) is None


def _appended_section(rects):
    """the exact lines the ODB dump appends (re-created from its source text, one per obstruction)"""
    src = B.ODB_DUMP
    assert "'   - LAYER %s RECT ( %d %d ) ( %d %d ) ;'" in src and "'BLOCKAGES %d ;' % len(obs)" in src
    lines = ["   - LAYER %s RECT ( %d %d ) ( %d %d ) ;" % r for r in rects]
    return "BLOCKAGES %d ;\n" % len(lines) + "\n".join(lines) + "\nEND BLOCKAGES\n"


def test_the_appended_section_is_read_by_the_map_as_metal(tmp_path):
    import test_clock_free_bays as T
    T.make(tmp_path)
    sec = _appended_section([("M5", 5400, 0, 8000, 270), ("M8", 0, 0, 10800, 1080)])
    d = (tmp_path / "t.def").read_text().replace("END DESIGN", sec + "END DESIGN")
    (tmp_path / "t.def").write_text(d)
    size, cls = B.read_lef_sizes([tmp_path / "x_sc7p5t.lef"])
    m = B.BayMap(B.build_map(tmp_path / "t.def", "t", size, cls, {}, "stack"))
    assert m.free(0, 0) and not m.free(5832, 0)         # M5 obstruction blocks the bay, the M8 one does not
    assert m.d["stats"]["obstructions"] == 1
    # without the appended section (what write_def alone gives) the same bay reads free: the bug this change fixes
    (tmp_path / "t.def").write_text(d.replace(sec, ""))
    m0 = B.BayMap(B.build_map(tmp_path / "t.def", "t", size, cls, {}, "stack"))
    assert m0.free(5832, 0) and m0.d["stats"]["obstructions"] == 0
