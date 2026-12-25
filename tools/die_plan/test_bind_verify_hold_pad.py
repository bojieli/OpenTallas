"""C-VERIFY-HB4-STUB: bind_verify reads a bind whose cells carry the HOLDFORM-1 HB4 hold pad (ot_dp_hd)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_verify as V  # noqa: E402
import gen_rtl  # noqa: E402


def test_hb4_stub_only_when_the_bind_cells_use_it(tmp_path):
    cells = tmp_path / "bind_cells.sv"
    cells.write_text(gen_rtl.HOLD_CELLS)
    (f,) = V.tech_cell_stubs([str(cells)], tmp_path)
    assert "module HB4xp67_ASAP7_75t_R(input A, output Y);" in Path(f).read_text()
    cells.write_text("module ot_dp_lk; endmodule\n")
    assert V.tech_cell_stubs([str(cells)], tmp_path) == []


def test_hold_pad_is_a_zero_stage_wire():
    (r,) = [r for r in V.VERIFY_RULES["transport"] if r["module"] == "ot_dp_hd"]
    assert r["map"] == {"y": "a"} and r["stages"] == 0
    assert "ot_dp_hd" in V.BIND_CELLS
