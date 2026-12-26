"""Header ports beside `ifdef / `else / `endif lines (12-26, QC-REBUILD-A): die_port_bind.parse_modules dropped the port in front of such a line,
and with it the direction the next ports inherit; an open input there passed the bind."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import die_port_bind as D  # noqa: E402

PLAIN = """module lf_a #(parameter integer ID = 0, parameter W = 3) (input wire clk, output reg [7:0] o, p
, input wire [W:0] f_in, g_in, output wire f_out
, input wire f_x
);
endmodule
"""


def one(t):
    return D.parse_modules(t, "x.sv")[0]


@pytest.mark.parametrize("at,line", [(", parameter W", "\n`ifdef F\n"), ("\n, input wire [W:0]", "\n`ifdef F"), (", output wire f_out", "\n`endif\n`ifndef G\n"),
                                     ("\n);", "\n`endif"), ("\n, input wire f_x", "\n`elsif F2"), ("g_in", "\n`else\n"), ("input wire clk", "`ifdef F ")])
def test_a_directive_anywhere_changes_nothing(at, line):
    a, b = one(PLAIN), one(PLAIN.replace(at, line + at, 1))
    assert (a.ports, a.order, a.params) == (b.ports, b.order, b.params) and not b.port_parse_errors and not b.port_branches
    assert a.ports["f_x"] == ("input", []) and a.ports["p"] == ("output", [("7", "0")]) and a.width("g_in", a.env({"W": 1})) == 2


def test_a_port_declared_twice_is_named():
    m = one("module b (input wire c,\n`ifdef A\n input wire [7:0] x,\n`else\n input wire [3:0] x,\n`endif\n input wire d);\nendmodule\n")
    assert m.order == ["c", "x", "d"] and m.port_branches == {"x"} and m.ports["x"] == ("input", [("3", "0")])
    m = one("module b (\n`ifdef A\n input wire [3:0] x,\n`else\n input wire [3:0] x,\n`endif\n input wire d);\nendmodule\n")
    assert m.order == ["x", "d"] and not m.port_branches


def test_other_backticks_stay():
    m = one("module b (input wire [`endif_w-1:0] a, input wire [`W-1:0] b);\nendmodule\n")
    assert m.ports["a"][1] == [("`endif_w-1", "0")] and m.ports["b"][1] == [("`W-1", "0")]
