"""word_offset_check: the contract on a three-partition fixture (sender ta, receiver tb with an own leaf, next hop tc).

Every test builds the bound RTL and the plans in a temp dir; nothing is a snapshot of a real bind.
"""
import json

import pytest

import word_offset_check as W

STUBS = """
module leaf_src (input wire ck, output wire [15:0] out, output wire [3:0] y); endmodule
module leaf_own (input wire ck, output wire [7:0] out); endmodule
module leaf_sink (input wire ck, input wire [15:0] word, input wire [7:0] mix, input wire [5:0] ymix,
                  input wire [7:0] one); endmodule
module leaf_far (input wire ck, input wire [15:0] fw); endmodule
"""


def chain(bus, w, n, src):
    """n stations + the boundary flop of out bus `bus`, as bind.py / kit_istations write them"""
    out, d, ea = [], src, "rst_n"
    for k in range(n):
        out.append(f"    wire [{w - 1}:0] {bus}_is{k}_q;\n    wire {bus}_is{k}_eq;")
        out.append(f"    ot_dp_st #(.W({w})) u_ist_{bus}_{k} (.clk(clk), .rst_n(rst_n), .d({d}), .ea({ea}), "
                   f".q({bus}_is{k}_q), .eq({bus}_is{k}_eq));  // kit_istations: FIRM plan station")
        d, ea = f"{bus}_is{k}_q", f"{bus}_is{k}_eq"
    out.append(f"    ot_dp_st #(.W({w})) u_bout_{bus} (.clk(clk), .rst_n(rst_n), .d({d}), .ea({ea}), "
               f".q({bus}[{w - 1}:0]), .eq({bus}[{w}]));")
    return "\n".join(out)


def rtl_ta(n_p=2, n_p2=1, n_y=1):
    return f"""// GENERATED fixture
`timescale 1ns/1ps
module ta_part (
    input  wire clk,
    input  wire arst_n,
    output wire [8:0] o_x_p,   // lane LX1, 4 cycles
    output wire [8:0] o_x_p_2,
    output wire [4:0] o_y
);
    wire rst_n;
    wire [15:0] w_src_out;
    wire [3:0] w_src_y;
    leaf_src u_src (.ck(clk), .out(w_src_out), .y(w_src_y));
{chain("o_x_p", 8, n_p, "w_src_out[7:0]")}
{chain("o_x_p_2", 8, n_p2, "w_src_out[15:8]")}
{chain("o_y", 4, n_y, "w_src_y")}
endmodule
"""


def rtl_tb(lpad=2):
    pads = "\n".join(f"    wire [0:0] pd3_i_x_p_{b}_t_7;\n    ot_dp_dly_keep #(.W(1), .D(3)) u_pd3_i_x_p_{b}_t_7 "
                     f"(.clk(clk), .d(i_x_p_q[{b}]), .q(pd3_i_x_p_{b}_t_7));  // landing pad trunk" for b in range(8))
    padword = ", ".join(f"pd3_i_x_p_{b}_t_7[0]" for b in reversed(range(8)))
    return f"""module tb_part (
    input  wire clk,
    input  wire [8:0] i_x_p,
    input  wire [8:0] i_x_p_2,
    input  wire [4:0] i_y,
    output wire [16:0] o_fwd
);
    wire rst_n;
    wire [7:0] w_own_out;
    wire [7:0] i_x_p_q, i_x_p_2_q;
    wire i_x_p_eq, i_x_p_2_eq;
    wire [3:0] i_y_b, i_y_q;
    wire i_y_eb, i_y_eq;
    leaf_own u_own (.ck(clk), .out(w_own_out));
    ot_dp_st #(.W(8)) u_bin_i_x_p (.clk(clk), .rst_n(rst_n), .d(i_x_p[7:0]), .ea(i_x_p[8]), .q(i_x_p_q), .eq(i_x_p_eq));
    ot_dp_st #(.W(8)) u_bin_i_x_p_2 (.clk(clk), .rst_n(rst_n), .d(i_x_p_2[7:0]), .ea(i_x_p_2[8]), .q(i_x_p_2_q), .eq(i_x_p_2_eq));
    ot_dp_st #(.W(4)) u_bin_i_y (.clk(clk), .rst_n(rst_n), .d(i_y[3:0]), .ea(i_y[4]), .q(i_y_b), .eq(i_y_eb));
    ot_dp_dly #(.W(5), .D({lpad})) u_lpad_i_y (.clk(clk), .d({{i_y_eb, i_y_b}}), .q({{i_y_eq, i_y_q}}));  // lane pad: latency table 5 cycles
{pads}
    leaf_sink u_sink (
        .ck(clk),
        .word({{i_x_p_2_q, i_x_p_q}}),
        .mix({{w_own_out[3:0], i_x_p_q[7:4]}}),
        .ymix({{i_y_q[1:0], w_own_out[3:0]}}),
        .one({{{padword}}})
    );
{chain("o_fwd", 16, 1, "{w_own_out, i_x_p_2_q}")}
endmodule
"""


RTL_TC = """module tc_part (input wire clk, input wire [16:0] i_fwd);
    wire rst_n;
    wire [15:0] i_fwd_q;
    wire i_fwd_eq;
    ot_dp_st #(.W(16)) u_bin_i_fwd (.clk(clk), .rst_n(rst_n), .d(i_fwd[15:0]), .ea(i_fwd[16]), .q(i_fwd_q), .eq(i_fwd_eq));
    leaf_far u_far (.ck(clk), .fw(i_fwd_q));
endmodule
"""


def plan(n_p=2, n_p2=1, n_y=1, y_table=5, extra_port=False):
    def row(bus, n):
        return {"conn": "bus:" + bus, "regs_um": [[10.0 * k, 0.0] for k in range(n)]}
    ports = [("LX1", "A", "o_x_p", "B", "i_x_p"), ("LX2", "A", "o_x_p_2", "B", "i_x_p_2"), ("LY", "A", "o_y", "B", "i_y"),
             ("LF", "B", "o_fwd", "C", "i_fwd")]
    if extra_port:
        ports.append(("LNEW", "A", "o_x_p_3", "B", "i_x_p_3"))
    cyc = {"LX1": 2 + n_p, "LX2": 2 + n_p2, "LY": y_table, "LF": 3, "LNEW": 2}
    return {"schema": "opentallas.die_plan.v1",
            "partitions": [{"name": "A", "type": "ta"}, {"name": "B", "type": "tb"}, {"name": "C", "type": "tc"}],
            "ports": [{"id": lid + "_0", "src": {"part": s, "bus": sb}, "dst": {"part": d, "bus": db}} for lid, s, sb, d, db in ports],
            "lanes": [{"id": lid, "ports": [lid + "_0"]} for lid, *_ in ports],
            "latency": {"lanes": {lid: {"cycles": cyc[lid]} for lid, *_ in ports}},
            "partition_types": {"ta": {"internal_stations": [row("o_x_p", n_p), row("o_x_p_2", n_p2), row("o_y", n_y)]},
                                "tb": {"internal_stations": [row("o_fwd", 1)]}, "tc": {}}}


@pytest.fixture
def bind(tmp_path):
    out = tmp_path / "out"
    for t, text in (("ta", rtl_ta()), ("tb", rtl_tb()), ("tc", RTL_TC)):
        d = out / "native_internal_stations" / t
        d.mkdir(parents=True)
        (d / f"{t}_part.sv").write_text(text)
    (out / "asbuilt_lib_stubs.sv").write_text(STUBS)
    (out / "bind_lane_asbuilt.json").write_text(json.dumps({"lanes": [
        {"lane": "LY", "table": 5, "source": {"bound_ist": 1}}, {"lane": "LX1", "table": 4, "source": {"bound_ist": 2}},
        {"lane": "LX2", "table": 3, "source": {"bound_ist": 1}}, {"lane": "LF", "table": 3, "source": {"bound_ist": 1}}]}))

    def run(new, base=None, argv=()):
        b, n = tmp_path / "base.json", tmp_path / "new.json"
        b.write_text(json.dumps(base or plan()))
        n.write_text(json.dumps(new))
        rep = tmp_path / "rep.json"
        rc = W.main(["--bind-out", str(out), "--base", str(b), "--plan", str(n), "--out", str(rep), *argv])
        return rc, (json.loads(rep.read_text()) if rep.exists() else None)
    run.out = out
    return run


def offenders(rep, model="frozen", cls=None):
    return sorted(r["part"] + " " + r["class"] + " " + r["group"].split(" ")[0] for r in rep["rows"]
                  if r["offender_" + model] and (cls is None or r["class"] == cls))


def test_expression_bit_order():
    m = W.Module("module m (input wire [3:0] a, input wire b, output wire [9:0] y);\n wire [1:0] c;\nendmodule\n", {})
    assert m.bits("{a[3:2], b, c, {2{b}}, 1'b0}") == [None, ("b", 0), ("b", 0), ("c", 0), ("c", 1), ("b", 0), ("a", 2), ("a", 3)]
    assert m.bits("a") == [("a", k) for k in range(4)]
    with pytest.raises(ValueError):
        m.bits("a + b")


def test_same_rows_nothing_to_check(bind):
    rc, rep = bind(plan())
    assert rc == 0 and rep is None


def test_trace_counts_stages_across_partitions(bind):
    chk = W.Check(bind.out, W.Plan(_write(bind, plan())), W.Plan(_write(bind, plan())))
    o, depth, keys = chk.trace("B", "i_x_p_q", 0)
    assert o == ("leaf", "A", "u_src", "out") and depth == 4          # 2 stations + out flop + in flop
    assert keys.count(("ist", "A", "o_x_p")) == 2
    o, depth, keys = chk.trace("C", "i_fwd_q", 15)                     # the receiver's own leaf, forwarded
    assert o == ("leaf", "B", "u_own", "out") and depth == 3
    o, depth, keys = chk.trace("C", "i_fwd_q", 0)                      # sender leaf through two partitions
    assert o == ("leaf", "A", "u_src", "out") and depth == 3 + 3
    assert ("lpad", "B", "i_y") in chk.trace("B", "i_y_q", 0)[2]


def _write(bind, p):
    f = bind.out / f"p{id(p)}.json"
    f.write_text(json.dumps(p))
    return f


def test_one_piece_of_a_word_moves(bind):
    """the planted fault: one of the two station rows that feed leaf port `word` gets +1"""
    rc, rep = bind(plan(n_p=3))
    assert rc == 1
    off = offenders(rep, cls="PORT")
    assert "B PORT u_sink.word" in off
    assert "B PORT u_sink.mix" in off                 # the receiver's own leaf bits cannot follow the row
    assert "B PORT u_sink.one" not in off             # 8 bits of one piece: moved together
    word = next(r for r in rep["rows"] if r["group"].startswith("u_sink.word"))
    assert sorted((p["bits"], p["frozen"][1] - p["frozen"][0]) for p in word["pieces"]) == [(8, 0), (8, 1)]
    assert sorted(p["frozen"] for p in word["pieces"]) == [[3, 3], [4, 5]]


def test_all_pieces_move_together_is_clean_for_that_word(bind):
    rc, rep = bind(plan(n_p=3, n_p2=2))
    off = offenders(rep)
    assert "B PORT u_sink.word" not in off
    assert "B PORT u_sink.mix" in off and rc == 1     # still torn against the own leaf


def test_own_leaf_mix_is_carried_to_the_next_partition(bind):
    """o_fwd of B = {own leaf, piece of lane LX2}: the row of LX2 moves, the word reaches the leaf of C torn"""
    rc, rep = bind(plan(n_p2=3))
    off = offenders(rep)
    assert "C PORT u_far.fw" in off and "B LANE o_fwd" in off and "B REG u_ist_o_fwd_0" in off
    assert "C" in rep["partitions"]


def test_untouched_partition_is_not_followed(bind):
    rc, rep = bind(plan(n_p=3))                       # o_x_p does not reach C
    assert "C" not in rep["partitions"]


def test_lane_pad_absorbs_in_table_model_only(bind):
    """o_y gets a station, the table stays 5: a new bind shortens the lane pad 2 -> 1 (table), a kept receiver does not"""
    rc, rep = bind(plan(n_y=2))
    assert "B PORT u_sink.ymix" in offenders(rep, "frozen")
    assert "B PORT u_sink.ymix" not in offenders(rep, "table")
    assert rc == 1
    rc, rep = bind(plan(n_y=2), argv=["--model", "table"])
    assert rc == 0
    rc, rep = bind(plan(n_y=2, y_table=6), argv=["--model", "table"])     # repriced: the pad stays, the word shifts
    assert rc == 1 and "B PORT u_sink.ymix" in offenders(rep, "table")


def test_lane_pad_cannot_go_below_zero(bind):
    rc, rep = bind(plan(n_y=4), argv=["--model", "table"])                # needs D = -1: the lane is late by 1
    assert rc == 1 and "B PORT u_sink.ymix" in offenders(rep, "table")


def test_plant_option_equals_a_changed_plan(bind):
    rc, rep = bind(plan(), argv=["--plant", "ta:o_x_p:+1"])
    assert rc == 1 and "B PORT u_sink.word" in offenders(rep) and rep["planted"] == ["ta:o_x_p:+1"]
    with pytest.raises(SystemExit):
        bind(plan(), argv=["--plant", "ta:no_such_bus:+1"])


def test_self_check_reports_a_bind_of_another_plan(bind):
    rc, rep = bind(plan(n_p=3, extra_port=True), base=plan(n_p=1))
    sc = rep["self_check"]
    assert any("o_x_p_3" in x and "LNEW" in x for x in sc["plan_ports_without_rtl_port"])
    assert sc["rows_differ_from_bound"] == ["ta.o_x_p: base plan 1, bound RTL 2"]


def test_leaf_direction_without_module_header(bind):
    (bind.out / "asbuilt_lib_stubs.sv").write_text("")
    rc, rep = bind(plan(n_p=3))
    assert rc == 1 and "B PORT u_sink.word" in offenders(rep, cls="PORT")
