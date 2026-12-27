"""Seat keys of a kit whose top wraps the bound module carry u_bound.; seat_match reads the bound file, so it must drop that prefix,
once, and only when the kit really instantiates the bound module as u_bound."""
import seat_match

BOUND = """module top_bound(input clk);
  leaf u_leaf (.clk(clk));
endmodule
"""
LEAF = """module leaf(input clk);
  reg [3:0] line;
  always @(posedge clk) line <= 0;
endmodule
"""
WRAP = """module top(input clk);
  top_bound #(.K(3'b000)) u_bound (.clk(clk));
endmodule
"""


def scan(tmp_path, *keys, wrapper=True):
    rtl = tmp_path / "top" / "rtl"
    rtl.mkdir(parents=True)
    (rtl / "top_bound.sv").write_text(BOUND)
    (rtl / "leaf.sv").write_text(LEAF)
    if wrapper:
        (rtl / "top.sv").write_text(WRAP)
    (rtl.parent / "istations.tcl").write_text("rs_place_all [dict create " + " ".join("{%s} {1 1}" % k for k in keys) + "]\n")
    v = seat_match.kit_scan(rtl.parent)["keys"]
    return [v[k] for k in keys]


def test_prefixed_key_resolves_in_a_wrapped_kit(tmp_path):
    assert scan(tmp_path, "u_bound.u_leaf.line[0]", "u_bound.u_leaf.line[1]") == ["OK", "OK"]


def test_wrong_name_under_prefix_still_fails(tmp_path):
    assert scan(tmp_path, "u_bound.u_gone.line[0]", "u_bound.u_leaf.nothing[0]") == ["DEAD-INST", "UNKNOWN"]


def test_prefixed_key_without_a_wrapper_fails(tmp_path):
    assert scan(tmp_path, "u_bound.u_leaf.line[0]", wrapper=False) == ["DEAD-INST"]


def test_prefix_is_stripped_once(tmp_path):
    assert scan(tmp_path, "u_bound.u_bound.u_leaf.line[0]") == ["DEAD-INST"]
