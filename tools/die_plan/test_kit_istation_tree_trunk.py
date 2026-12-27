"""KV-PV 12-27: station_trees on a bus whose face value is also read by a shared landing-pad trunk
(bind_pad_tail_split u_pd<K>_..) must give that read a tree node, and still refuse any other unowned read."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_istation_forms as KF  # noqa: E402

TYPE = {"buses": [{"name": "i_x", "dir": "in", "width": 4}],
        "internal_stations": [{"conn": "bus:i_x", "regs_um": [[10, 0], [20, 0]]}]}
ENTRY = {"bus": "i_x",
         "nodes": [{"id": "n0", "parent": None, "site_um": [10, 0]}, {"id": "n1", "parent": "n0", "site_um": [20, 0]},
                   {"id": "n2", "parent": "n0", "site_um": [20, 5]}],
         "readers": [{"node": "n1", "name": "lo", "bits": [[0, 1]], "prefix": ["lo_"]},
                     {"node": "n2", "name": "hi", "bits": [[2, 3]], "prefix": ["hi_"]}]}


def _rtl(read):
    return ("module m(input clk, input rst_n);\n"
            "    wire [3:0] i_x_q;\n"
            "    ot_dp_dly #(.W(5), .D(2)) u_lpad_i_x (.clk(clk), .d({i_x_eb, i_x_b}), .q({i_x_eq, i_x_q}));\n"
            f"    {read}\n"
            "endmodule\n")


def _run(read):
    return KF.station_tree("t", TYPE, ENTRY, _rtl(read), {}, [], [], lambda tn, b, txt, man: b["width"])


def test_trunk_read_takes_the_node_of_its_bit():
    for bit, node in ((1, "n1"), (2, "n2")):
        out = _run(f"ot_dp_dly_keep #(.W(1), .D(9)) u_pd9_i_x_{bit}_t_101 (.clk(clk), .d(i_x_q[{bit}]), .q(pd9_{bit}));")
        line = next(ln for ln in out.split("\n") if "u_pd9_" in ln)
        assert f"i_x_t{node}_q" in line and "i_x_q[" not in line


def test_trunk_of_a_bit_its_prefix_owner_does_not_declare():
    """kv3_pv_v6: a reader whose prefix matches the trunk (u_pd) declares other bits; the trunk takes a node of its bit."""
    ENTRY["readers"].append({"node": "n1", "name": "pads", "bits": [[0, 1]], "prefix": ["u_pd"]})
    try:
        out = _run("ot_dp_dly_keep #(.W(1), .D(9)) u_pd9_i_x_2_t_101 (.clk(clk), .d(i_x_q[2]), .q(pd9_2));")
    finally:
        ENTRY["readers"].pop()
    line = next(ln for ln in out.split("\n") if "u_pd9_" in ln)
    assert "i_x_tn2_q" in line and "i_x_q[" not in line


def test_trunk_after_an_instance_that_does_not_close_on_its_own_line():
    """kv3_pv_v6: the scan still holds the context of the instance above; the one-line trunk must not take its owner."""
    ENTRY["readers"].append({"node": "n1", "name": "pads", "bits": [[0, 1]], "prefix": ["u_pd"]})
    try:
        out = _run("ot_dp_st #(.W(1)) u_pd_x (\n      .clk(clk));\n"
                   "    ot_dp_dly_keep #(.W(1), .D(9)) u_pd9_i_x_2_t_101 (.clk(clk), .d(i_x_q[2]), .q(pd9_2));")
    finally:
        ENTRY["readers"].pop()
    line = next(ln for ln in out.split("\n") if "u_pd9_" in ln)
    assert "i_x_tn2_q" in line and "i_x_q[" not in line


def test_other_unowned_read_still_refused():
    with pytest.raises(KF.FormError, match="not owned by exactly one tree reader"):
        _run("assign stray = i_x_q[1];")
