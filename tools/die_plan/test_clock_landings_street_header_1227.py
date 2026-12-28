"""The street wrapper appends its ports after a header whose last port carries a // comment: the comma must not fall inside it."""
import shutil
import subprocess

import pytest

import clock_landings as CL
from clock_landings import Landings, LandingError
from test_clock_landings import vehicle

LEAF = ("module b_mod (\n input wire clk,\n input wire [4:0] y,\n output wire ft9_o   // ft ft9: 9 station(s),\n);\n"
        " assign ft9_o = 1'b0;\nendmodule\n")


def emit():
    c = Landings(*vehicle())
    c.legs_by_type = {"B": [dict(in_bus="y", out_bus="z", stages=0, sites_um=[], slot=0)]}
    return c._street_rtl("B", LEAF, "B")


def test_street_header_keeps_its_commas():
    out = emit()
    assert "output wire ft9_o, // ft ft9: 9 station(s),\n    input wire fclk_in_y" in out


def test_street_output_parses(tmp_path):
    tool = shutil.which("yosys")
    if not tool:
        pytest.skip("no yosys on this host")
    f = tmp_path / "b.sv"
    f.write_text(emit())
    r = subprocess.run([tool, "-q", "-p", f"read_verilog -sv {f}"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-1000:]


def test_missing_comma_refuses():
    with pytest.raises(LandingError, match="no comma"):
        CL._append_ports("B", "module m (\n output wire a   // x,\n    input wire b", [])


def test_no_comment_and_no_extra_are_unchanged():
    h = "module m (\n input wire clk"
    assert CL._append_ports("B", h, []) == h
    assert CL._append_ports("B", h, ["    input wire a", "    input wire b"]) == h + ",\n    input wire a,\n    input wire b"
