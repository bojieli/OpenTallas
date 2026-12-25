"""const_id_legs: constant driver cones are proven; anything else is not (KV-IDSTRAP)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import const_id_legs as C

ACC = set(C.REVIEWED)


def port(d, bits):
    return {"direction": d, "bits": bits}


def cell(t, params=None, **conns):
    dirs = {k: ("output" if k in ("y", "q", "eq", "o", "Y") else "input") for k in conns}
    return {"type": t, "parameters": params or {}, "port_directions": dirs, "connections": conns}


def net(src=None, mid=None, top_extra=None, k=3, src_v="00001"):
    """top: hub(id src) -> pc part(input a -> st -> landing -> id_add K -> dly -> core.pc__pc)"""
    hub = {"ports": {"o": port("output", [2, 3, 4, 5, 6])},
           "cells": {"u_src": src or cell("ot_dp_id_src", {"V": src_v, "W": "101"}, y=[2, 3, 4, 5, 6])}}
    pc_cells = {
        "u_land": cell("ot_dp_clk_landing_cas", d=[2, 3, 4, 5, 6], q=[7, 8, 9, 10, 11], clk=[20], strap_k=[21]),
        "u_st": cell("ot_dp_st", d=[7, 8, 9, 10, 11], q=[12, 13, 14, 15, 16], clk=[20], rst_n=[22]),
        "u_add": cell("ot_dp_id_add", {"K": k}, a=[12, 13, 14, 15, 16], y=[17, 18, 19, 23, 24]),
        "u_dly": cell("$paramod\\ot_dp_dly\\W=s32'101", d=[17, 18, 19, 23, 24], q=[25, 26, 27, 28, 29], clk=[20]),
        "kvpc0": cell("qkd_kvs_pcc", pc__pc=[25, 26, 27, 28, 29], clk=[20])}
    pc_cells.update(mid or {})
    pc = {"ports": {"a": port("input", [2, 3, 4, 5, 6]), "clk": port("input", [20])}, "cells": pc_cells}
    tc = {"u_hub": cell("hub", o=[2, 3, 4, 5, 6]), "u_pc": cell("pc", a=[2, 3, 4, 5, 6], clk=[9])}
    tc["u_hub"]["port_directions"] = {"o": "output"}
    tc.update(top_extra or {})
    top = {"ports": {"clk": port("input", [9]), "pad": port("input", [30, 31, 32, 33, 34])}, "cells": tc}
    box = {"attributes": {"blackbox": "1"}, "ports": {}, "cells": {}}
    return {"modules": {"top": top, "hub": hub, "pc": pc, "qkd_kvs_pcc": box}}


def run(n, acc=ACC):
    legs = C.check(C.Design(n, acc, top="top"), r"pc__pc")
    assert len(legs) == 1
    return legs[0]


def test_constant_chain_is_proven_with_its_value():
    r = run(net())
    assert r["proven"] and r["value"] == 1 + 3 and r["partition"] == "u_pc" and r["core"] == "kvpc0"
    assert any("ot_dp_id_src" in o for o in r["origins"])


def test_add_wraps_and_negative_k():
    assert run(net(src_v="11111", k=1))["value"] == 0
    assert run(net(src_v="00000", k=-1))["value"] == 31


def test_die_input_source_is_not_proven():
    n = net(top_extra={"u_hub": cell("ot_dp_st", d=[30, 31, 32, 33, 34], q=[2, 3, 4, 5, 6])})
    r = run(n)
    assert not r["proven"] and "die input pad" in r["reasons"][0]


def test_unknown_module_sequential_cell_undriven_and_multidriver_are_not_proven():
    q = [2, 3, 4, 5, 6]
    assert "module counter" in run(net(src=cell("counter", y=q)))["reasons"][0]
    dff = cell("$dff", Q=q, D=q, CLK=[20])
    dff["port_directions"] = {"Q": "output", "D": "input", "CLK": "input"}
    assert "sequential" in run(net(src=dff))["reasons"][0]
    assert "no driver" in run(net(src=cell("ot_dp_id_src", {"V": "0"}, y=[40, 41, 42, 43, 44])))["reasons"][0]
    two = net(mid={"u_other": cell("ot_dp_st", d=[2, 2, 2, 2, 2], q=[12, 13, 14, 15, 16])})
    assert "multiple driver" in run(two)["reasons"][0]
    x = net(src=cell("ot_dp_st", d=["x"] * 5, q=q))
    assert not run(x)["proven"]


def test_one_nonconstant_bit_fails_the_whole_leg():
    n = net(mid={"u_st": cell("ot_dp_st", d=[7, 8, 9, 10, 20], q=[12, 13, 14, 15, 16])})
    assert not run(n)["proven"]


def test_loop_is_not_proven():
    q = [2, 3, 4, 5, 6]
    assert "loop" in run(net(src=cell("ot_dp_st", d=q, q=q)))["reasons"][0]


def test_combinational_logic_is_traced_but_never_evaluated_as_proven():
    g = cell("$not", A=[40, 40, 40, 40, 40], Y=[2, 3, 4, 5, 6])
    n = net(src=g)
    n["modules"]["hub"]["cells"]["u_k"] = cell("ot_dp_id_src", {"V": "1"}, y=[40])
    r = run(n)
    assert not r["proven"] and "unevaluated $not" in r["reasons"][0]
    n["modules"]["hub"]["cells"]["u_k"] = cell("mystery", y=[40])
    assert "module mystery" in run(n)["reasons"][0]


def test_literal_is_a_constant_and_long_chain_does_not_recurse():
    mid, prev = {}, ["1", "0", "0", "0", "0"]
    for i in range(3000):
        q = list(range(1000 + 5 * i, 1005 + 5 * i))
        mid[f"u_c{i}"] = cell("ot_dp_dly", d=prev, q=q)
        prev = q
    mid["u_st"] = cell("ot_dp_st", d=prev, q=[12, 13, 14, 15, 16])
    assert run(net(mid=mid))["value"] == 1 + 3


def test_unreviewed_module_text_is_not_accepted(tmp_path):
    lib = Path(__file__).resolve().parents[2] / "rtl" / "lib" / "ot_dp_id.sv"
    ok, bad = C.reviewed(C.source_shas([lib]))
    assert {"ot_dp_id_src", "ot_dp_id_add", "ot_dp_id_rot"} <= ok
    edited = tmp_path / "ot_dp_id.sv"
    edited.write_text(lib.read_text().replace("assign y = V;", "assign y = V ^ en;"))
    ok, bad = C.reviewed(C.source_shas([edited]))
    assert "ot_dp_id_src" not in ok and "not reviewed" in bad["ot_dp_id_src"]
    r = run(net(), acc=ACC - {"ot_dp_id_src"})
    assert not r["proven"]


def test_main_landing_and_register_sources_are_reviewed():
    common = Path(__file__).resolve().parents[2] / "rtl" / "common"
    ok, bad = C.reviewed(C.source_shas(list(common.glob("*.sv"))))
    assert "ot_dp_clk_landing_cas" in ok, bad


def test_directions_come_from_source_and_a_clash_is_dropped(tmp_path):
    a, b = tmp_path / "a.sv", tmp_path / "b.sv"
    a.write_text("module m (input wire clk, output wire [1:0] q); endmodule\nmodule n(input d); endmodule\n")
    b.write_text("module n(output d); endmodule\n")
    got = C.source_directions([a, b])
    assert got == {"m": {"clk": "input", "q": "output"}}
    data = {"modules": {"top": {"cells": {"u": {"type": "m", "connections": {"clk": [1], "q": [2]}},
                                          "v": {"type": "n", "connections": {"d": [3]}}}}}}
    assert C.add_directions(data, got) == ["n"]
    assert data["modules"]["top"]["cells"]["u"]["port_directions"] == {"clk": "input", "q": "output"}
    assert "port_directions" not in data["modules"]["top"]["cells"]["v"]


def test_parameterised_port_widths_have_directions():
    text = """module ot_x #(parameter integer W = 1, parameter integer D = 4) (
    input  wire         clk, rst_n,
    input  wire [W-1:0] d,  // comment input fake
    input  wire [$clog2(D)+3:0] strap_k,
    (* keep *) output reg [W-1:0] q, output wire eq);
    function automatic f; input d_not_a_port_clash; f = 0; endfunction
endmodule"""
    assert C.port_directions(text) == {"ot_x": {"clk": "input", "rst_n": "input", "d": "input", "strap_k": "input",
                                                "q": "output", "eq": "output"}}
