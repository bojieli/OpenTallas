"""A define tested only by a generated hard-macro header reaches the kit VERILOG_DEFINES."""
import json

import gen_phys as G
import native_bb as N


def test_define_from_generated_header(tmp_path):
    (tmp_path / "kit_rtl.json").write_text(json.dumps({"defines": ["DSFD_CRS4_LGATE", "UNUSED"]}))
    bb = tmp_path / "m_bb.v"
    bb.write_text("(* blackbox *)\nmodule m #(\n`ifdef DSFD_CRS4_LGATE\n parameter integer LGATE = 1\n`else\n"
                  " parameter integer LGATE = 0\n`endif\n) (input a);\nendmodule\n")
    got = G.bb_header_defines(None, tmp_path / "files.f", [bb])
    assert got == ["DSFD_CRS4_LGATE"]
    assert N.header_params(bb.read_text(), set(got))["m"]["LGATE"] == ("int", 1)


def test_no_header_define_is_unchanged(tmp_path):
    (tmp_path / "kit_rtl.json").write_text(json.dumps({"defines": ["DSFD_CRS4_LGATE"]}))
    bb = tmp_path / "m_bb.v"
    bb.write_text("(* blackbox *)\nmodule m (input a);\nendmodule\n")
    keep = ["OT_X"]
    assert G.bb_header_defines(keep, tmp_path / "files.f", [bb]) is keep
    assert G.bb_header_defines(None, tmp_path / "files.f", []) is None
