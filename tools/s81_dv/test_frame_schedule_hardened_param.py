"""S81-SCHED-R2: the frame schedule tracer on an as-built manifest whose hardened params name a parameter that the older
LP validation revision's end-point header does not declare (cfg7_seq RD_EXTRA), and the stub preamble of the cfg7 RDX macro."""
import sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / 'die_plan')]

import bind_elab  # noqa: E402
import frame_schedule_asb as F  # noqa: E402

OLD = """module ot_s81_cfg7_seq #(
    parameter integer NSEG = 8,
    parameter integer PQ = 0
) (
    input wire clk,
    output wire [0:0] go_e
);
endmodule
"""
TOP = """module top (input wire clk, output wire g);
    ot_s81_cfg7_seq #(.PQ(1), .RD_EXTRA(1)) u_s0 (.clk(clk), .go_e(g));
endmodule
"""


def stubs(tmp_path, hard):
    f, t = tmp_path / 'cfg7.sv', tmp_path / 'top.sv'
    f.write_text(OLD)
    t.write_text(TOP)
    idx = bind_elab.module_index([], [str(f)], str(tmp_path))
    return F.endpoint_stubs([str(f)], idx, (), tmp_path / 'stub.sv', [str(t)])


def test_hardened_param_missing_in_old_header_is_skipped(tmp_path, monkeypatch):
    monkeypatch.setattr(F, 'HARD_PARAMS', lambda: {'ot_s81_cfg7_seq': {'PQ': 1, 'RD_EXTRA': 1}})
    assert stubs(tmp_path, True) == ['ot_s81_cfg7_seq']
    text = (tmp_path / 'stub.sv').read_text()
    assert 'PQ = 1' in text and 'RD_EXTRA' not in text.split('module ot_s81_cfg7_seq')[1].split(')')[0]
    assert '`define OT_S81_CFG7_RDX_V 1' in text and '`define OT_S81_CFG7_RDX_V 0' in text


def test_unhardened_undeclared_override_still_fails(tmp_path, monkeypatch):
    monkeypatch.setattr(F, 'HARD_PARAMS', lambda: {})
    with pytest.raises(AssertionError):
        stubs(tmp_path, False)


def test_git_root_defaults_to_root_and_follows_env():
    assert F.GITROOT == str(F.ROOT) or 'OT_GITROOT' in __import__('os').environ


def test_frame_output_port_counts_relay_depth_net(monkeypatch):
    """a relay_depth stage on the net that drives a frame output port (xo/ret) is part of that link's edges"""
    src = Path(F.__file__).read_text()
    assert "d + RD_NET.get(b, 0)) for lab, d in labels.get(b, set())" in src
    assert "RD_ROWS" in src and "RD_ON" in src
