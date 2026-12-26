"""cland_relay_count: the start line of a region holds only counted registers.  Every wrong form must be refused."""
import copy
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cland_relay_count as C  # noqa: E402

PLAN = {"partitions": [{"name": "svc_3", "type": "A"}, {"name": "svc_3_att", "type": "B"}],
        "partition_types": {"A": {"landing_relay_tx_stages": 2}, "B": {"landing_relay_rx_stages": 1}},
        "clock": {"landing_network": {"edges": [
            {"id": "cland_relay__svc_3_att", "src": {"part": "svc_3", "bus": "cland_rstart_out"},
             "dst": {"part": "svc_3_att", "bus": "cland_rstart_in"}}]}}}
TABLE = {"count_aligned": {"parts": {"svc_3": {"role": "origin", "stages": 0, "src": None},
                                     "svc_3_att": {"role": "relay", "stages": 5, "src": "svc_3"}}}}
TOP = """module top();
    wire clock_landing_rstart_svc_3;
    A u_svc_3 (
        .clk(c),
        .cland_rstart_out(clock_landing_rstart_svc_3));
    B u_svc_3_att (
        .clk(c),
        .cland_rstart_in(%s));
%sendmodule
"""
# the lines clock_landings.py emits for an origin with 2 tx stages and for a second block with 1 rx stage
ORG = """module A(input wire clk, output wire cland_rstart_out);
    ot_dp_landing_root #(.SETTLE(9)) u_cland_origin (.clk(clk), .rst_raw_n(r), .start(cland_start), .start_d(cland_start_d));
    wire cland_rstart_p0;
    ot_dp_landing_relay u_cland_rstart_tx_p0 (.clk(clk), .rst_raw_n(r), .d(cland_start), .q(cland_rstart_p0));
    wire cland_rstart_p1;
    ot_dp_landing_relay u_cland_rstart_tx_p1 (.clk(clk), .rst_raw_n(r), .d(cland_rstart_p0), .q(cland_rstart_p1));
    ot_dp_landing_relay u_cland_rstart_tx (.clk(clk), .rst_raw_n(r), .d(cland_rstart_p1), .q(cland_rstart_out));
endmodule
"""
REL = """module B(input wire clk, input wire cland_rstart_in);
    wire cland_rstart_rx_p0;
    (* keep = "true" *) ot_dp_landing_relay u_cland_rstart_rx_p0 (.clk(clk), .rst_raw_n(r), .d(cland_rstart_in), .q(cland_rstart_rx_p0));
    (* keep = "true" *) ot_dp_landing_relay u_cland_rstart_rx (.clk(clk), .rst_raw_n(r), .d(cland_rstart_rx_p0), .q(cland_start));
endmodule
"""
NET = "clock_landing_rstart_svc_3"


def run(plan=PLAN, table=TABLE, top=TOP % (NET, ""), a=ORG, b=REL, want=None):
    (part, msg, err), = C.check(plan, table, top, {"A": a, "B": b}, want)
    assert part == "svc_3_att"
    return err


def test_right_form_passes():
    assert run(want={"svc_3_att": 5}) == []


@pytest.mark.parametrize("cell,d,q", [("ot_dp_landing_relay", "d", "q"), ("ot_die_mon_relay", "ready_i", "ready_o"),
                                      ("DFFHQNx1_ASAP7_75t_R", "D", "QN")])
def test_one_extra_register_on_the_die_fails(cell, d, q):
    e = run(top=TOP % ("n1", f"    {cell} u_x (.clk(c), .{d}({NET}), .{q}(n1));\n"))
    assert len(e) == 1 and "1 uncounted register(s) on the line: u_x" in e[0]


def test_buffer_and_assign_are_no_registers():
    assert run(top=TOP % ("n2", f"    BUFx8_ASAP7_75t_R u_b (.A({NET}), .Y(n1));\n    assign n2 = n1;\n")) == []


def test_unknown_driver_and_foreign_net_are_refused():
    assert "ends at ?n1" in run(top=TOP % ("n1", f"    some_cell u_x (.in({NET}), .out(n1));\n"))[0]
    assert run(top=TOP % ("other", ""))
    assert "not found" in run(top="module top(); endmodule")[0]


def test_planned_die_register_fails():
    p = copy.deepcopy(PLAN)
    p["clock"]["landing_network"]["edges"][0]["relays"] = [{"xy_um": [1, 2]}]
    assert "1 uncounted die register(s) planned" in run(plan=p)[0]


@pytest.mark.parametrize("typ,key", [("A", "landing_relay_tx_stages"), ("B", "landing_relay_rx_stages")])
def test_stage_added_to_a_type_without_a_new_table_fails(typ, key):
    p = copy.deepcopy(PLAN)
    p["partition_types"][typ][key] += 1
    e = run(plan=p)
    assert any("table counts 5" in x for x in e) and any("body" in x for x in e)


def test_extra_or_missing_register_in_a_body_fails():
    extra = REL.replace(".d(cland_rstart_in)", ".d(m)").replace(
        "    wire cland", "    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_y (.clk(clk), .rst_n(r), .d(cland_rstart_in), .q(m));\n    wire cland", 1)
    assert "3 registers, counted 1 + 1" in run(b=extra)[0]
    assert "2 registers, counted 1 + 2" in run(a=ORG.replace(".d(cland_rstart_p1)", ".d(cland_rstart_p0)"))[0]


def test_wrong_agreed_depth_and_missing_line_fail():
    assert "agreed depth 6, table 5" in run(want={"svc_3_att": 6})[0]
    p = copy.deepcopy(PLAN)
    p["clock"]["landing_network"]["edges"] = []
    assert "no cland_relay edge in the plan" in run(plan=p, top=None)[0]
    assert C.check(PLAN, TABLE, None, None, {"svc_9_att": 9})[1][2] == ["not a relay in the table"]


def test_body_of_a_type_on_no_line_is_refused():
    rows = C.check(PLAN, TABLE, None, {"A": ORG, "Z": REL})
    assert rows[-1][0] == "Z" and "nothing of it was checked" in rows[-1][2][0]


@pytest.mark.parametrize("n,rc,word", [(0, 0, "CLAND_RELAY PASS"), (1, 1, "CLAND_RELAY FAIL")])
def test_command_line(tmp_path, capsys, n, rc, word):
    p = copy.deepcopy(PLAN)
    p["clock"]["landing_network"]["edges"][0]["relays"] = [{}] * n
    for f, d in (("p", p), ("t", TABLE)):
        (tmp_path / f).write_text(json.dumps(d))
    assert C.main(["--plan", str(tmp_path / "p"), "--table", str(tmp_path / "t")]) == rc
    assert word in capsys.readouterr().out


LAST = "ot_dp_landing_relay u_cland_rstart_rx (.clk(clk), .rst_raw_n(r), .d(cland_rstart_rx_p0), .q(cland_start));"
assert LAST in REL


@pytest.mark.parametrize("extra,word", [
    ("    ot_dp_landing_relay u_z (.clk(clk), .rst_raw_n(r), .d(s0), .q(cland_start));\n", "3 registers, counted 1 + 1"),
    ("    always @(posedge clk) cland_start <= s0;\n", "ends at ?cland_start")])
def test_register_behind_the_last_receive_stage_fails(extra, word):
    e = run(b=REL.replace(LAST, LAST.replace("cland_start)", "s0)") + "\n" + extra))
    assert len(e) == 1 and word in e[0]


@pytest.mark.parametrize("par", ["#(.STAGES(3))", "#(.W(1), .N(2))", "#(3)"])
def test_register_with_other_parameters_is_refused(par):
    assert "parameters" in run(b=REL.replace(LAST, LAST.replace("relay u_", f"relay {par} u_")))[0]
    assert "parameters" in run(a=ORG.replace("relay u_cland_rstart_tx (", f"relay {par} u_cland_rstart_tx ("))[0]


@pytest.mark.parametrize("ifdef", [False, True])
@pytest.mark.parametrize("swap", [False, True])
def test_two_drivers_and_ifdef_are_refused(ifdef, swap):
    two = [f"    ot_die_mon_relay u_x (.clk(c), .ready_i({NET}), .ready_o(clock_landing_n1));\n",
           f"    BUFx8_ASAP7_75t_R u_b (.A({NET}), .Y(clock_landing_n1));\n"]
    two = two[::-1] if swap else two
    txt = "`ifdef X\n" + two[0] + "`else\n" + two[1] + "`endif\n" if ifdef else "".join(two)
    e = run(top=TOP % ("clock_landing_n1", txt))
    assert ("`ifdef" if ifdef else "two drivers") in e[0]


@pytest.mark.parametrize("d,ok", [("cland_rstart_rx_p0", True), ("cland_rstart_in", False)])
def test_early_start_copy_is_one_register_ahead(d, ok):
    e = run(b=REL.replace("endmodule", f"    assign cland_start_d = {d};\nendmodule"))
    assert e == [] if ok else "cland_start_d has 0 registers" in e[0]


def test_body_with_ifdef_is_refused():
    assert "`ifdef" in run(b=REL.replace("endmodule", "`ifdef X\n`endif\nendmodule"))[0]
