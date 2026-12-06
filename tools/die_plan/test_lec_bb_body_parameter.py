"""A hard-macro stub must accept parameters its own source declares in the module body (serdes PMA LAT, 12-06)."""
import lec


def test_body_parameter_is_a_formal_parameter(tmp_path):
    p = tmp_path / "pma_bb.v"
    p.write_text("(* blackbox *)\nmodule pma (\n    input wire ck,\n    input wire [3:0] d,\n    output wire [3:0] q\n);\n"
                 "    parameter LAT = 4;\n    parameter [1:0] MODE = 2'd1, DEPTH = 8;\n    localparam HID = 3;\n"
                 "    // parameter COMMENTED = 1;\nendmodule\nmodule other; parameter NOPE = 1; endmodule\n")
    assert lec.blackbox_formal_parameters(dict(VERILOG_FILES=str(p)), tmp_path, {"pma"}) == {"pma": ["DEPTH", "LAT", "MODE"]}


def test_header_and_body_parameters_merge_and_reach_the_stub(tmp_path):
    p = tmp_path / "m.sv"
    p.write_text("module hard #(parameter W = 8, parameter int AL = 6) (input ck, output [7:0] q);\n  parameter ML = 7;\nendmodule\n")
    found = lec.blackbox_formal_parameters(dict(VERILOG_FILES=str(p)), tmp_path, {"hard"})
    assert found == {"hard": ["AL", "ML", "W"]}
    stub = lec.stub_verilog({"hard": [("ck", "input", 1, 0), ("q", "output", 8, 0)]}, None, found)
    assert "parameter AL = 0, ML = 0, W = 0;" in stub


def test_macro_without_parameters_gets_none(tmp_path):
    p = tmp_path / "m.sv"
    p.write_text("module hard (input ck); localparam N = 4; endmodule\n")
    assert lec.blackbox_formal_parameters(dict(VERILOG_FILES=str(p)), tmp_path, {"hard"}) == {}
