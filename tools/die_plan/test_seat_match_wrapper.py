"""Seat keys of a kit whose top wraps the bound module carry u_bound.; seat_match reads the bound file, so it must drop the prefix."""
import seat_match

BOUND = """module top_bound(input clk);
  leaf u_leaf (.clk(clk));
endmodule
"""
LEAF = "\n  reg [3:0] line;\n  always @(posedge clk) line <= 0;\n"


def judge(*keys, text=BOUND):
    v = seat_match.judge({k: [0, 0] for k in keys}, text, modules={"leaf": LEAF})
    return [v[k] for k in keys]


def test_prefixed_key_resolves():
    assert judge("u_bound.u_leaf.line[0]", "u_bound.u_leaf.line[1]") == ["OK", "OK"]


def test_wrong_name_under_prefix_still_fails():
    assert judge("u_bound.u_gone.line[0]", "u_bound.u_leaf.nothing[0]") == ["DEAD-INST", "UNKNOWN"]


def test_text_that_holds_u_bound_is_not_stripped():
    assert judge("u_bound.u_leaf.line[0]", text="module w(); other u_bound (); leaf u_leaf (); endmodule") != ["OK"]
