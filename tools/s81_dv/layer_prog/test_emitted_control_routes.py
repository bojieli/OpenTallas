import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog.emitted_control_routes import ControlView  # noqa: E402
from layer_prog.emitted_leaf_routes import Wiring  # noqa: E402


def test_grouped_lane_pad_keeps_word_and_epoch_bits_and_counts_only_once():
    wiring = Wiring("""
    wire [3:0] lane_data;
    wire lane_epoch;
    wire [3:0] lane_q;
    wire lane_epoch_q;
    wire [3:0] local_q;
    ot_dp_dly #(.W(5), .D(11)) u_lpad_ctl (.clk(clk), .d({lane_epoch, lane_data}), .q({lane_epoch_q, lane_q}));
    ot_dp_dly #(.W(4), .D(2)) u_local (.clk(clk), .d(lane_q), .q(local_q));
    """)
    terminals = {"lane_data", "lane_epoch"}
    for bit in range(4):
        assert wiring.trace(("local_q", bit), terminals) == ("lane_data", bit, 13)
        assert wiring.trace(("local_q", bit), terminals, count_lane_padding=False) == (
            "lane_data", bit, 2)
    assert wiring.trace(("lane_epoch_q", 0), terminals) == ("lane_epoch", 0, 11)
    assert wiring.trace(("lane_epoch_q", 0), terminals, count_lane_padding=False) == (
        "lane_epoch", 0, 0)


def test_control_crossing_uses_bound_landing_total_plus_local_delay():
    text = """
    input wire [4:0] in_lane, // 4 data + epoch [4]: lane CTL, 13 cycles: tx -> rx
    wire [3:0] lane_b;
    wire lane_eb;
    wire [3:0] lane_q;
    wire lane_eq;
    wire [3:0] sink_q;
    ot_dp_st #(.W(4)) u_bin_in_lane (.d(in_lane[3:0]), .q(lane_b), .ea(in_lane[4]), .eq(lane_eb));
    ot_dp_dly #(.W(5), .D(11)) u_lpad_in_lane (.d({lane_eb, lane_b}), .q({lane_eq, lane_q}));
    ot_dp_dly #(.W(4), .D(2)) u_local (.d(lane_q), .q(sink_q));
    """
    view = object.__new__(ControlView)
    view.parts = {"rx": {"wiring": Wiring(text), "text": text}}
    view.units = {
        "tx": {"canonical": "tx_atomic"},
        "rx": {"part": "rx", "ports": {"cmd": "sink_q"}},
    }
    view.lanes = [{
        "dst": "rx", "bus_in": "in_lane", "lane": "CTL", "width": 4,
        "bound_stages": 13, "source_bits": [["leaf", "tx_atomic", "cmd", i] for i in range(4)],
    }]
    view.checked = []
    assert view.cross("tx", "cmd", "rx", "cmd", width=4) == 15


def test_bk_path_uses_measured_local_edges_and_emitted_variant():
    view = object.__new__(ControlView)
    view.units = {"bk": {
        "part": "bk_sel",
        "params": {"TX_SRAM": "1'b1", "SELE": "1"},
        "ports": {"ik": "S_core_ik[2:0]", "eg_n": "S_core_eg_n[0]"},
    }}
    part = {
        "params": {"S_core_ik": "3'b100"},
        "text": "parameter [0:0] S_core_eg_n = 1'b0,",
    }
    view.parts = {"bk_sel": part}
    record = {
        "edges": {"vi_n_to_vo_s": 5, "vi_n_sampling_to_vo_s": 4},
        "params": {"TX_SRAM": 1, "SELE": 1},
        "defines": ["OT_BKQ_ECO3"],
        "straps": {"ik": 4, "eg_n": 0},
    }
    defines = {"OT_BKQ_ECO3"}
    assert view.bk_edges(record, defines) == 5
    assert view.bk_edges({"edges": {"vi_n_to_vo_s": 3}}, set()) == 3
    with pytest.raises(ValueError, match="active defines"):
        view.bk_edges(record, set())
    with pytest.raises(ValueError, match="qualified BK parameter differs: TX_SRAM"):
        view.bk_edges(dict(record, params={"TX_SRAM": 0}), defines)
    part["params"]["S_core_ik"] = "3'b101"
    with pytest.raises(ValueError, match="qualified BK strap differs: ik"):
        view.bk_edges(record, defines)
