import copy

import pytest

import kv_hubwi_parent_stations as G

WRAP = {"qkd_hr_core_prompt": """
module qkd_hr_core_prompt(ck, u_control__service_ready, u_control__die_rst_n, u_control__x);
    input wire ck;
    input wire u_control__service_ready;
    output wire u_control__die_rst_n;
    output wire u_control__x;
endmodule
"""}
SRC = """module top (clk, svc, die_rst_n, x);
  input clk;
  wire clk;
  wire svc;
  wire die_rst_n;
  wire x;
  qkd_hr_core_prompt host__qkd_hr_core_prompt (
    .ck(clk),
    .u_control__service_ready(svc),
    .u_control__die_rst_n(die_rst_n),
    .u_control__x(x)
  );
endmodule
"""
GATE = dict(inst="host__qkd_hr_core_prompt", port="u_control__service_ready",
            reset=dict(inst="host__qkd_hr_core_prompt", port="u_control__die_rst_n"), cycles=128)
BASE = dict(stations=[dict(inst="host__qkd_hr_core_prompt", prefixes=["u_control__x"], stages=1)])


def test_default_spec_is_unchanged():
    a, _ = G.generate_text(SRC, WRAP, BASE)
    assert "kvhw_settle" not in a
    b, _ = G.generate_text(SRC, WRAP, dict(BASE, settle_gates=[]))
    assert a == b


def test_gate_sits_on_the_core_input_with_the_die_reset():
    out, rec = G.generate_text(SRC, WRAP, dict(BASE, settle_gates=[GATE]))
    w = "kvhw_sg_qkd_hr_core_prompt__u_control__service_ready"
    assert f".u_control__service_ready({w})" in out
    assert f"kvhw_settle #(.N(128)) u_{w} (.clk(clk), .arst_n(die_rst_n ), .d(svc ), .q({w}));" in out
    assert out.index(f"u_{w} (") < out.index("\nendmodule") and "module kvhw_settle" in out
    assert [r["kind"] for r in rec["rows"]].count("settle_gate") == 1


def test_refusals():
    for bad in (dict(GATE, port="u_control__x"), dict(GATE, port="nope"),
                dict(GATE, reset=dict(inst=GATE["inst"], port="u_control__service_ready")), dict(GATE, cycles=1)):
        with pytest.raises(G.GenError):
            G.generate_text(SRC, WRAP, dict(copy.deepcopy(BASE), settle_gates=[bad]))
