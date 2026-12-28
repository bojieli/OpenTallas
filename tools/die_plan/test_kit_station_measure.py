"""QC-KIT-MEASURE: register stages counted on a kit's synthesized netlist, and their credit in bind verify.  Controls
(each must give less or no credit): a missing stage, a station that is synthesized around, a station in a module the
block does not hold, a station not in series, another instance behind the port, the wrong block module."""
import hashlib
import sys
from pathlib import Path
from types import SimpleNamespace as N

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_verify as V  # noqa: E402
import kit_station_measure as K  # noqa: E402


def flop(name, d, q):
    return (f"  DFFHQNx1_ASAP7_75t_R \\{name}/q$_DFF_P_  (.CLK(clk), .D({d}), .QN(\\{q}_n ));\n"
            f"  INVx1_ASAP7_75t_R \\{q}_i  (.A(\\{q}_n ), .Y({q}));\n")


def net(body, extra="", top="blk"):
    return (f"module {top}(clk, x_o);\n  input clk;\n  output [0:0] x_o;\n  wire [0:0] x_o;\n  wire a; wire b; wire s;\n"
            f"  leafm \\u_bound.u_u_red  (.c_o(s));\n{body}endmodule\n{extra}")


PINS = dict(leafm=dict(c_o="OUTPUT"))
GOOD = flop("u_bound.u_ist_x_o_0", "s", "a") + flop("u_bound.u_ist_x_o_1", "a", "b") + flop("u_bound.u_bout_x_o", "b", "x_o[0]")


def walk(body, **kw):
    return K.measure(K.Netlist(net(body, **kw), PINS, "blk"))["x_o"][0]


def test_stages_are_counted_in_series_back_to_the_macro():
    n, stop = walk(GOOD)
    assert n == 3 and stop[:2] == ["macro", "u_bound.u_u_red"]


def test_missing_synthesized_around_and_parallel_stations_are_not_counted():
    missing = flop("u_bound.u_ist_x_o_0", "s", "b") + flop("u_bound.u_bout_x_o", "b", "x_o[0]")
    assert walk(missing)[0] == 2
    around = GOOD.replace(".D(a), .QN(\\b_n )", ".D(s), .QN(\\b_n )")          # stage 0 is there but bypassed
    assert walk(around)[0] == 2
    parallel = GOOD.replace(".D(a),", ".D(s),") + flop("u_bound.u_ist_x_o_9", "s", "a9")
    assert walk(parallel)[0] == 2


def test_a_station_in_a_module_the_block_does_not_hold_adds_nothing():
    other = "module unused(clk);\n  input clk;\n" + flop("u_bound.u_ist_x_o_7", "s", "a") + "endmodule\n"
    assert walk(flop("u_bound.u_bout_x_o", "s", "x_o[0]"), extra=other)[0] == 1
    with pytest.raises(ValueError):
        K.Netlist(net(GOOD, top="other_block"), PINS, "blk")


def test_logic_and_own_registers_end_the_chain():
    own = flop("u_bound.u_u_red.state", "s", "a") + flop("u_bound.u_bout_x_o", "a", "x_o[0]")
    assert walk(own) == [1, ["flop", "u_bound.u_u_red.state/q$_DFF_P_"]]
    gate = "  AND2x2_ASAP7_75t_R g (.A(s), .B(s), .Y(a));\n" + flop("u_bound.u_bout_x_o", "a", "x_o[0]")
    assert walk(gate) == [1, ["gate", "g"]]


class _G:
    def __init__(self, src):
        self.src = src

    def source(self, n):
        return self.src


def _credit(kit_bit, leaf="u_u_red", bound=1):
    F = N(cells=[N(path="p.u_bout_x_o", ports={"q": [7]}), N(path="p." + leaf, ports={})])
    return V.measured_face_credit(F, _G(("pin", 1, "c_o", 0, bound)), {0: ("p", "x_o")}, {"p": {"x_o": [kit_bit]}},
                                  {"p": {"u_u_red", "u_u_red_b", "u_other"}})


def test_credit_is_kit_minus_bound_only_at_the_same_leaf():
    out, rec = _credit(walk(GOOD))
    assert out == {0: {0: 2}} and rec["bits_not_matched"] == 0
    for bad in (dict(leaf="u_other"), dict(leaf="u_u_red_b"), dict(bound=4)):
        out, rec = _credit(walk(GOOD), **bad)
        assert out == {0: {0: 0}} and rec["bits_not_matched"] == 1, bad
    out, rec = _credit([3, ["port", "i[0]"]])
    assert out == {0: {0: 0}}


def test_measured_face_replaces_the_prediction():
    from test_bind_verify_kitcore import _chain
    from test_bind_verify_kit_pricing import _cmp
    G = _chain("u_bout_o")
    kit = V.KitSourceCredit(G, {("p", "o"): (2, "L0")})
    ci = next(iter(kit.cells))
    assert _cmp(G, kit, 3, 4)[0] is True and kit.rests_on_prediction(3) is True
    for n, ok in ((2, True), (1, False)):
        kit = V.KitSourceCredit(G, {("p", "o"): (2, "L0")})
        kit.measured = {ci: {0: n}}
        assert _cmp(G, kit, 3, 4)[0] is ok and kit.rests_on_prediction(3) is False


def test_netlist_sha_is_required(tmp_path):
    (tmp_path / "n.v").write_text(net(GOOD))
    good = hashlib.sha256((tmp_path / "n.v").read_bytes()).hexdigest()
    with pytest.raises(ValueError):
        V.measure_kit(dict(netlist="n.v", sha256="0" * 64), tmp_path, "blk")
    (tmp_path / "m.lef").write_text("MACRO leafm\n  PIN c_o\n    DIRECTION OUTPUT ;\n  END c_o\nEND leafm\n")
    assert V.measure_kit(dict(netlist="n.v", sha256=good, lefs=["m.lef"]), tmp_path, "blk")["out"]["x_o"][0][0] == 3


def _in(body, extra=""):
    text = (f"module blk(clk, x_i);\n  input clk;\n  input [0:0] x_i;\n  wire a; wire b; wire c;\n{body}endmodule\n{extra}")
    return K.measure_inputs(K.Netlist(text, dict(leafm=dict(c_i="INPUT")), "blk"))["x_i"][0]


RX = flop("u_bound.u_bin_x_i", "x_i[0]", "a") + flop("u_bound.u_ist_x_i_0", "a", "b") \
    + "  leafm \\u_bound.u_u_red  (.c_i(b));\n"


def test_input_stages_are_counted_to_every_consumer():
    assert _in(RX) == [[2, ["macro", "u_bound.u_u_red", "c_i", 0]]]
    missing = flop("u_bound.u_bin_x_i", "x_i[0]", "a") + "  leafm \\u_bound.u_u_red  (.c_i(a));\n"
    assert [n for n, _ in _in(missing)] == [1]
    short_branch = RX + "  AND2x2_ASAP7_75t_R g (.A(x_i[0]), .B(x_i[0]), .Y(c));\n"
    assert sorted({n for n, _ in _in(short_branch)}) == [0, 2]
    unused = "module other(a);\n  input a;\n" + flop("u_bound.u_ist_x_i_9", "a", "z") + "endmodule\n"
    assert [n for n, _ in _in(RX, unused)] == [2]


class _Gd:
    """bound die: net 1 (from the other partition, 3 stages) -> u_bin -> net 2 -> leaf q.u_u_red"""
    def __init__(self, extra=0, load="leaf"):
        self.kind = ["transport", load]
        self.spec = [dict(map=dict(q="d"), drop_in=["clk"]), None]
        self.loads = {1: [(0, "d", 0)], 2: [(1, "c_i", 0)]}
        self.extra = extra

    def source(self, n):
        return ("pin", 9, "o", 0, {1: 3, 2: 4 + self.extra}[n])


def _dcredit(kit_bit, leaf="u_u_red", **kw):
    F = N(cells=[N(path="q.u_bin_x_i", ports=dict(d=[1], q=[2], clk=[5])), N(path="q." + leaf, ports={})])
    return V.measured_dest_credit(F, _Gd(**kw), {0: ("q", "x_i")}, {"q": {"x_i": [kit_bit]}},
                                  {"q": {"u_u_red", "u_other"}})


def test_receiver_credit_only_at_one_depth_and_the_same_leaves():
    out, rec = _dcredit(_in(RX))
    assert out == {0: {0: 1}} and rec["bits_not_matched"] == 0
    gate = RX + "  AND2x2_ASAP7_75t_R g (.A(x_i[0]), .B(x_i[0]), .Y(c));\n"
    for kit, kw in ((_in(gate), {}), (_in(RX), dict(leaf="u_other")), (_in(RX), dict(extra=2)),
                    (_in(RX), dict(load="glue")), (None, {})):
        out, rec = _dcredit(kit, **kw)
        assert out == {0: {0: 0}} and rec["bits_not_matched"] == 1, (kit, kw)


def test_tile_name_forms_match_only_one_leaf_with_the_same_pin_and_bit():
    stop = ["macro", "u_bound.u_t12", "n_y", 5]
    leaves = {"u_u_t_1_2", "u_u_t_2_1"}
    assert V.kit_relates(stop, "u_u_t_1_2", leaves, ("n_y", 5)) == "exact"
    for leaf, pin in (("u_u_t_2_1", ("n_y", 5)), ("u_u_t_1_2", ("n_y", 6)), ("u_u_t_1_2", ("s_y", 5))):
        assert V.kit_relates(stop, leaf, leaves, pin) == "no", (leaf, pin)
    twice = {"u_u_t_1_12", "u_u_t_11_2"}          # both read t112: no match
    for leaf in twice:
        assert V.kit_relates(["macro", "u_bound.u_t112", "n_y", 5], leaf, twice, ("n_y", 5)) == "no"


def test_declared_core_cycle_is_added_but_stays_predicted_and_unrelated_bits_are_not_measured():
    F = N(cells=[N(path="p.u_bout_x_o", ports={"q": [7]}), N(path="p.u_u_red", ports={})])
    g = _G(("pin", 1, "c_o", 0, 1))
    args = (F, g, {0: ("p", "x_o")})
    out, rec = V.measured_face_credit(*args, {"p": {"x_o": [walk(GOOD), [0, ["const", "0"]]]}}, {"p": {"u_u_red"}},
                                      {("p", "x_o"): 1})
    assert out == {0: {0: 3}} and rec["declared"] == {0: {0}} and rec["bits_extra_in_kit"] == 1
    out, rec = V.measured_face_credit(*args, {"p": {"x_o": [[2, ["gate", "_01_"]]]}}, {"p": {"u_u_red"}})
    assert out == {0: {}} and rec["bits_unrelated"] == 1
    out, rec = _dcredit([[0, ["gate", "u_bound.u_cland_x_i/_6_"]]])
    assert out == {0: {}} and rec["bits_unrelated"] == 1


def test_unmeasured_and_declared_bits_keep_the_predicted_verdict():
    from test_bind_verify_kitcore import _chain
    G = _chain("u_bout_o")
    for measured, declared, pred in (({}, {}, True), ({0: 2}, {0}, True), ({0: 2}, {}, False)):
        kit = V.KitSourceCredit(G, {("p", "o"): (2, "L0")})
        ci = next(iter(kit.cells))
        kit.measured, kit.declared = {ci: measured}, {ci: declared}
        assert kit.credit(3)[0] == 2 and kit.rests_on_prediction(3) is pred


def test_station_register_named_with_a_dot_is_counted_and_a_core_register_is_not():
    for name in ("u_bound.u_lob_x__u_r0_0.q$_DFF_P_", "u_bound.u_lpad_b_i.q[3]$_DFF_P_", "u_bound.u_ist_x_0/q$_DFF_P_"):
        assert K.is_station(name), name
    for name in ("u_bound.u_u_red.orr[2][32]$_DFF_P_", "u_bound.u_core.u_stream.so_w[0]$_DFF_P_"):
        assert not K.is_station(name), name


def _relay_die(modules):
    """lockq (cell 0, q = net 10) -> relays -> net of the sink"""
    cells = [N(path="p.u_rst_lockq", module="ot_dp_lockq", ports=dict(q=[10]))]
    drv = {10: [(0, "q", 0)]}
    for i, m in enumerate(modules, 1):
        cells.append(N(path=f"x.u_rrl_{i}", module=m, ports=dict(d=[9 + i], q=[10 + i])))
        drv[10 + i] = [(i, "q", 0)]
    G = N(drv=drv, kind=["transport"] * len(cells), spec=[dict(map=dict(q="d"))] * len(cells))
    return N(cells=cells), G, 10 + len(modules)


def test_reset_qualifier_reaches_a_sink_through_reset_relays_only():
    for mods, ok in ((("ot_dp_rrelay", "ot_dp_rgate", "ot_dp_rrelay"), True), (("ot_dp_rrelay", "ot_dp_st"), False),
                     (("ot_dp_dly",), False)):
        F, G, net = _relay_die(mods)
        assert V._reset_relays_only(F, G, net, 0, len(mods)) is ok, mods
    F, G, net = _relay_die(("ot_dp_rrelay",))
    assert not V._reset_relays_only(F, G, net, 7, 1)
    assert V.kit_cannot_relate("p.u_u_frs", ["macro", "u_bound.u_cland_rs_s0", "q", 512])
    assert not V.kit_cannot_relate("p.u_u_frs", ["macro", "u_bound.u_u_red", "q", 0])


def test_only_the_exact_instance_pin_and_bit_is_measured():
    for stop in (["macro", "u_bound.u_u_red", "other_o", 0], ["macro", "u_bound.u_u_red", "other_o", 9],
                 ["macro", "u_bound.u_u_red", "c_o", 4]):
        out, rec = _credit([3, stop])
        assert out == {0: {0: 0}} and rec["bits_not_matched"] == 1, stop
    for stop in (["flop", "u_bound.u_u_red.r[9]$_DFF_P_"], ["gate", "u_bound.u_u_red.g1"],
                 ["macro", "u_bound.u_u_red.u_sub", "c_o", 0]):
        out, rec = _credit([3, stop])
        assert out == {0: {}} and rec["bits_unrelated"] == 1 and rec["bits_not_matched"] == 0, stop
    out, rec = _dcredit([[1, ["macro", "u_bound.u_u_red", "zz", 0]]])
    assert out == {0: {0: 0}} and rec["bits_not_matched"] == 1
    out, rec = _dcredit([[1, ["flop", "u_bound.u_u_red.r$_DFF_P_"]]])
    assert out == {0: {}} and rec["bits_unrelated"] == 1


def test_unrelated_bits_below_plan_are_reported():
    F = N(cells=[N(path="p.u_bout_x_o", ports={"q": [7]}), N(path="p.u_u_red", ports={})])
    args = (F, _G(("pin", 1, "c_o", 0, 0)), {0: ("p", "x_o")})
    for n, below in ((0, 1), (2, 0)):
        _, rec = V.measured_face_credit(*args, {"p": {"x_o": [[n, ["gate", "_01_"]]]}}, {"p": {"u_u_red"}}, None, {0: 2})
        assert (rec["bits_unrelated"], rec["bits_unrelated_below_plan"]) == (1, below)
        assert bool(rec["unrelated_examples"]) is bool(below)
    F = N(cells=[N(path="q.u_bin_x_i", ports=dict(d=[1], q=[2], clk=[5])), N(path="q.u_u_red", ports={})])
    _, rec = V.measured_dest_credit(F, _Gd(), {0: ("q", "x_i")}, {"q": {"x_i": [[[0, ["gate", "_6_"]]]]}},
                                    {"q": {"u_u_red"}}, {0: 4})
    assert (rec["bits_unrelated"], rec["bits_unrelated_below_plan"]) == (1, 1)


class _G2(_Gd):
    """bound die with two sinks behind u_bin: q.u_u_red.c_i and q.u_other.c_i"""
    def __init__(self):
        super().__init__()
        self.kind = ["transport", "leaf", "leaf"]
        self.spec += [None]
        self.loads[2] = [(1, "c_i", 0), (2, "c_i", 0)]


def test_receiver_needs_every_sink_and_one_depth():
    F = N(cells=[N(path="q.u_bin_x_i", ports=dict(d=[1], q=[2], clk=[5])), N(path="q.u_u_red", ports={}),
                 N(path="q.u_other", ports={})])

    def run(ends):
        return V.measured_dest_credit(F, _G2(), {0: ("q", "x_i")}, {"q": {"x_i": [ends]}},
                                      {"q": {"u_u_red", "u_other"}})[0]
    a, b = ["macro", "u_bound.u_u_red", "c_i", 0], ["macro", "u_bound.u_other", "c_i", 0]
    assert run([[2, a], [2, b]]) == {0: {0: 1}}
    assert run([[2, a], [0, b]]) == {0: {0: 0}}
    assert run([[2, a]]) == {0: {0: 0}}


def test_multiply_driven_net_stops_the_walk():
    body = flop("u_bound.u_bout_x_o", "a", "x_o[0]") + flop("u_bound.u_ist_x_o_0", "s", "a") \
        + "  assign a = s;\n"
    assert walk(body)[1] == ["multi"]


@pytest.mark.parametrize("pin", ["CON", "SN", "GCLK", "H", "L"])
def test_complex_cell_outputs_are_outputs(pin):
    body = f"  FAx1_ASAP7_75t_R g (.A(s), .{pin}(a));\n" + flop("u_bound.u_bout_x_o", "a", "x_o[0]")
    assert walk(body) == [1, ["gate", "g"]]


def test_a_station_flop_reached_on_another_pin_is_not_a_data_path():
    body = "  DFFASRHNQNx1_ASAP7_75t_R \\u_bound.u_ist_x_i_0/q$_DFF_  (.CLK(clk), .D(c), .RESETN(x_i[0]), .QN(a));\n" \
        + "  leafm \\u_bound.u_u_red  (.c_i(a));\n"
    assert _in(body) == [[0, ["gate", "u_bound.u_ist_x_i_0/q$_DFF_"]]]


def test_a_flip_flop_named_like_the_leaf_is_not_a_macro_pin():
    assert V.kit_relates(["flop", "u_bound.u_u_red"], "u_u_red", {"u_u_red"}, ("c_o", 0)) == "instance"


def test_a_block_whose_name_only_extends_the_leaf_is_another_block():
    for stop in (["flop", "u_bound.u_u_red_b.r$_DFF_P_"], ["gate", "u_bound.u_u_red_b"],
                 ["macro", "u_bound.u_u_red_b", "c_o", 0]):
        assert V.kit_relates(stop, "u_u_red", {"u_u_red"}, ("c_o", 0)) == "no", stop
        out, rec = _credit([3, stop])
        assert rec["bits_not_matched"] == 1, stop


FUP = """module fup (input wire [1:0] chr_c, input wire [1:0] hr_c, input wire ck, output wire [1:0] ch_up_o,
  output wire [1:0] hr_o, output reg q_o);
  always @(posedge ck) begin if (hr_c[0]) q_o <= chr_c[0]; end
  assign ch_up_o = chr_c; assign hr_o = hr_c & chr_c;
endmodule
"""


def test_only_whole_vector_assigns_are_combinational_pass_throughs(tmp_path):
    (tmp_path / "a.sv").write_text(FUP)
    assert V.comb_assigns([tmp_path / "a.sv"]) == {"fup": {"ch_up_o": "chr_c"}}
    for bad in (FUP.replace("assign ch_up_o = chr_c;", "assign ch_up_o = chr_c; assign ch_up_o = hr_c;"),
                FUP.replace("assign ch_up_o", "`ifdef X\n assign ch_up_o"), FUP + FUP):
        (tmp_path / "b.sv").write_text(bad)
        assert V.comb_assigns([tmp_path / "b.sv"]) == {}, bad
    assert V.base_module("$paramod$0f3a\\fup") == "fup" and V.base_module("$paramod\\fup\\W=2") == "fup"


def _fe_die():
    """p.u_bin_x_fw_i (net 1,2 -> 3,4) -> p.u_core.chr_c; p.u_core.ch_up_o -> p.u_bout_cmd_wo"""
    cells = [N(path="p.u_bin_x_fw_i", module="ot_dp_st", ports=dict(d=[1, 2], q=[3, 4])),
             N(path="p.u_core", module="fup", ports=dict(chr_c=[3, 4], ch_up_o=[5, 6])),
             N(path="p.u_bout_cmd_wo", module="ot_dp_st", ports=dict(d=[5, 6], q=[7, 8]))]
    G = N(drv={3: [(0, "q", 0)], 4: [(0, "q", 1)]}, kind=["transport", "leaf", "transport"],
          spec=[dict(map=dict(q="d")), None, dict(map=dict(q="d"))],
          source=lambda n: ("pin", 1, "ch_up_o", n - 7, 0))
    return N(cells=cells), G


@pytest.mark.parametrize("stops,unverified,failed", [
    (("x_fw_i[0]", "x_fw_i[1]"), 2, 0),
    (("x_fw_i[1]", "x_fw_i[0]"), 0, 2),           # swapped bits: a real miswire still fails
    (("x_other_i[0]", "x_other_i[1]"), 0, 2),     # the wrong block input still fails
])
def test_comb_core_bits_are_unverified_only_on_the_exact_feeding_bit(stops, unverified, failed):
    F, G = _fe_die()
    out, rec = V.measured_face_credit(F, G, {2: ("p", "cmd_wo")}, {"p": {"cmd_wo": [[18, ["port", x]] for x in stops]}},
                                      {"p": {"u_core"}}, assigns={"fup": {"ch_up_o": "chr_c"}})
    assert (rec["bits_unverified_comb_core"], rec["bits_not_matched"]) == (unverified, failed)
    assert out == {2: {k: 0 for k in range(failed)}}                # unverified bits are never measured


def test_a_registered_leaf_output_is_not_excused():
    F, G = _fe_die()
    out, rec = V.measured_face_credit(F, G, {2: ("p", "cmd_wo")}, {"p": {"cmd_wo": [[18, ["port", "x_fw_i[0]"]]] * 2}},
                                      {"p": {"u_core"}}, assigns={})
    assert (rec["bits_unverified_comb_core"], rec["bits_not_matched"]) == (0, 2)


def test_no_clean_pass_while_an_unverified_bit_exists():
    assert V.final_verdict(True, dict(unverified_comb_core_bits=1)) == ("PASS_UNVERIFIED_COMB_CORE", 3)
    assert V.final_verdict(True, dict(unverified_comb_core_bits=0)) == ("PASS", 0)
    assert V.final_verdict(False, dict(unverified_comb_core_bits=1)) == ("FAIL", 1)


def test_only_a_walk_that_ends_on_an_input_port_is_excused():
    F, G = _fe_die()
    s = ("pin", 1, "ch_up_o", 0, 0)
    assigns = {"fup": {"ch_up_o": "chr_c"}}
    assert V.through_comb_core(F, G, assigns, "p", s, ["port", "x_fw_i[0]"]) is True
    assert V.through_comb_core(F, G, assigns, "p", s, ["gate", "x_fw_i[0]"]) is False


@pytest.mark.parametrize("body", [
    "if (P) begin : g flop u (.d(chr_c), .q(ch_up_o)); end else begin : h assign ch_up_o = chr_c; end",
    "if (P) flop u (.d(chr_c), .q(x)); else assign ch_up_o = chr_c;",
    "case (P) 0: assign ch_up_o = chr_c; endcase",
    "for (i = 0; i < 1; i = i + 1) assign ch_up_o = chr_c;",
    "generate assign ch_up_o = chr_c; endgenerate",
    "flop u (.d(chr_c), .q(ch_up_o)); assign ch_up_o = chr_c;",
    "assign {x, ch_up_o} = chr_c; assign ch_up_o = chr_c;",
    "assign x = chr_c, ch_up_o = chr_c; assign ch_up_o = chr_c;",
    "begin assign ch_up_o = chr_c; end",
])
def test_a_possibly_registered_or_twice_driven_output_is_not_a_pass_through(tmp_path, body):
    (tmp_path / "a.sv").write_text("module fup (input wire [1:0] chr_c, output wire [1:0] ch_up_o);\n  " + body
                                   + "\nendmodule\n")
    assert V.comb_assigns([tmp_path / "a.sv"]) == {}


def test_only_the_block_input_next_to_the_leaf_counts():
    """p.u_bin_loop_i -> neighbour -> p.u_bin_x_fw_i -> core: the output taken from loop_i bypasses both"""
    cells = [N(path="p.u_bin_x_fw_i", module="ot_dp_st", ports=dict(d=[1, 2], q=[3, 4])),
             N(path="p.u_core", module="fup", ports=dict(chr_c=[3, 4], ch_up_o=[5, 6])),
             N(path="p.u_bout_cmd_wo", module="ot_dp_st", ports=dict(d=[5, 6], q=[7, 8])),
             N(path="n.u_ft_x_0", module="ot_dp_st", ports=dict(d=[9, 10], q=[1, 2])),
             N(path="p.u_bin_loop_i", module="ot_dp_st", ports=dict(d=[11, 12], q=[9, 10]))]
    drv = {3: [(0, "q", 0)], 4: [(0, "q", 1)], 1: [(3, "q", 0)], 2: [(3, "q", 1)], 9: [(4, "q", 0)], 10: [(4, "q", 1)]}
    G = N(drv=drv, kind=["transport", "leaf", "transport", "transport", "transport"],
          spec=[dict(map=dict(q="d")), None] + [dict(map=dict(q="d"))] * 3,
          source=lambda n: ("pin", 1, "ch_up_o", n - 7, 0))
    for port, want in (("loop_i", (0, 2)), ("x_fw_i", (2, 0))):
        _, rec = V.measured_face_credit(N(cells=cells), G, {2: ("p", "cmd_wo")},
                                        {"p": {"cmd_wo": [[3, ["port", f"{port}[{k}]"]] for k in range(2)]}},
                                        {"p": {"u_core"}}, assigns={"fup": {"ch_up_o": "chr_c"}})
        assert (rec["bits_unverified_comb_core"], rec["bits_not_matched"]) == want, port


def test_multiply_driven_core_input_and_replicated_cells():
    F, G = _fe_die()
    s = ("pin", 1, "ch_up_o", 0, 0)
    G.drv[3] = [(0, "q", 0), (0, "q", 1)]
    assert V.through_comb_core(F, G, {"fup": {"ch_up_o": "chr_c"}}, "p", s, ["port", "x_fw_i[0]"]) is False
    F, G = _fe_die()
    F.cells += [N(path="p.u_fan", module="ot_dp_st", ports=dict(d=[3], q=[20, 21]))]
    F.cells[1].ports["chr_c"] = [20, 21]
    G.drv.update({20: [(3, "q", 0)], 21: [(3, "q", 1)]})
    G.kind.append("transport")
    G.spec.append(dict(map=dict(q="d"), replicate=True))
    assert V.through_comb_core(F, G, {"fup": {"ch_up_o": "chr_c"}}, "p", ("pin", 1, "ch_up_o", 1, 0),
                               ["port", "x_fw_i[0]"]) is True


def test_unverified_bits_below_plan_are_reported():
    F, G = _fe_die()
    _, rec = V.measured_face_credit(F, G, {2: ("p", "cmd_wo")},
                                    {"p": {"cmd_wo": [[0, ["port", "x_fw_i[0]"]], [9, ["port", "x_fw_i[1]"]]]}},
                                    {"p": {"u_core"}}, planned={2: 9}, assigns={"fup": {"ch_up_o": "chr_c"}})
    assert (rec["bits_unverified_comb_core"], rec["bits_unverified_below_plan"]) == (2, 1)
    assert rec["unverified_examples"][0][1:3] == [0, 9]


@pytest.mark.parametrize("body", ["generate wire w; assign ch_up_o = chr_c; endgenerate",
                                  "if (P) wire w; assign ch_up_o = chr_c;",
                                  "for (i = 0; i < 1; i = i + 1) wire w; assign ch_up_o = chr_c;"])
def test_a_module_with_generate_or_a_module_level_condition_is_refused(tmp_path, body):
    (tmp_path / "a.sv").write_text(f"module fup (input wire chr_c, output wire ch_up_o);\n  {body}\nendmodule\n")
    assert V.comb_assigns([tmp_path / "a.sv"]) == {}


def test_the_clocked_reset_block_of_the_fe_core_does_not_hide_its_pass_throughs(tmp_path):
    (tmp_path / "a.sv").write_text("""module fup (input wire ck, input wire [1:0] chr_c, input wire [1:0] hr_c,
    output wire [1:0] ch_up_o, output wire [1:0] hr_o, output reg [1:0] q);
    assign hr_o = hr_c; assign ch_up_o = chr_c;
    wire [3:0] rst;
    rsync u_rl (.ck(ck), .rst(rst));
    wire setid = q[0] && q[1] == 1'd1;
    always @(posedge ck or negedge rst[0])
        if (!rst[0]) begin q[0] <= 1'b0; end
        else begin q[0] <= chr_c[0]; end
    always @(posedge ck) begin q[1] <= chr_c[1]; end
endmodule
""")
    assert V.comb_assigns([tmp_path / "a.sv"]) == {"fup": {"hr_o": "hr_c", "ch_up_o": "chr_c"}}


def _pad(legb="x_i[0]", extra="", legc="p", sel="strap_r8pad_s"):
    """x_i[0] through a count-strap pad (a 2:1 mux: leg A one pad flop deep, leg B direct) into the face station"""
    pad = "u_bound.u_r8b_strap_r8pad_s"
    text = ("module blk(clk, x_i, z_i, strap_r8pad_s, x_o);\n  input clk;\n  input [1:0] x_i;\n  input z_i;\n"
            "  input strap_r8pad_s;\n  output [0:0] x_o;\n  wire [0:0] x_o;\n  wire a; wire p; wire m; wire ns;\n"
            + extra + flop(pad + "_f.r", "x_i[0]", "p")
            + f"  INVx1_ASAP7_75t_R \\{pad}/_0_  (.A({sel}), .Y(ns));\n"
            + f"  AO22x1_ASAP7_75t_R \\{pad}/_1_  (.A1({legc}), .A2(ns), .B1({legb}), .B2({sel}), .Y(m));\n"
            + flop("u_bound.u_bout_x_o", "m", "x_o[0]") + "endmodule\n")
    return K.measure(K.Netlist(text, PINS, "blk"))["x_o"][0]


def test_a_strap_pad_whose_every_leg_comes_from_one_input_bit_names_that_bit():
    assert _pad() == [1, ["gate", "u_bound.u_r8b_strap_r8pad_s/_1_", "x_i[0]"]]


def _and(inst, a, y="o"):
    return f"  AND2x2_ASAP7_75t_R \\{inst}  (.A({a}), .B({a}), .Y({y}));\n"


@pytest.mark.parametrize("fault", [
    dict(legb="x_i[1]"),                                    # miswired leg: another bit
    dict(legc="x_i[1]"),                                    # the other leg miswired
    dict(legb="z_i"),                                       # a second source
    dict(sel="z_i"),                                        # select not a strap: a second input
    dict(legb="1'h0"),                                      # a data leg tied off
    dict(legb="strap_r8pad_s"),                             # a data leg wired to the strap
    dict(sel="1'h0"),                                       # the select tied off
    dict(legb="o", extra="  INVx1_ASAP7_75t_R g0 (.A(x_i[0]), .Y(o));\n"),                  # an inverted leg
    dict(legb="o", extra=_and("u_bound.u_r8b_strap_r8pad_other/_1_", "x_i[0]")),            # another pad's gate
    dict(legb="o", extra=_and("u_bound.u_core.u_r8b_strap_r8pad_s/_1_", "x_i[0]")),         # not at block level
    dict(legb="o", extra="  assign o = x_i[0];\n  assign o = x_i[1];\n"),                    # doubly driven
    dict(legb="s", extra="  leafm \\u_bound.u_u_red  (.c_o(s));\n"),                        # a leg from a macro
    dict(legb="o", extra=flop("u_bound.u_u_red.state", "x_i[0]", "o")),                      # a core register
    dict(legb="o", extra=_and("g1", "x_i[0]")),                                             # logic outside the pad
    dict(legb="open_net"),
    dict(legb="1'h0", legc="1'h0"),                         # no data at all
])
def test_a_strap_pad_with_any_other_leg_names_nothing(fault):
    assert _pad(**fault) == [1, ["gate", "u_bound.u_r8b_strap_r8pad_s/_1_"]]


def test_a_gate_of_the_pad_itself_on_a_leg_is_allowed_and_cell_functions_are_right():
    assert _pad(legb="o", extra=_and("u_bound.u_r8b_strap_r8pad_s/_2_", "x_i[0]"))[1][2] == "x_i[0]"
    f = lambda typ, **v: K._cell_value(typ, v.__getitem__)
    assert f("OA21x2_ASAP7_75t_R", A1=1, A2=0, B=1) == 1 and f("OA21x2_ASAP7_75t_R", A1=1, A2=1, B=0) == 0
    assert f("AOI22xp5_ASAP7_75t_R", A1=1, A2=1, B1=0, B2=0) == 0 and f("OR4x1_ASAP7_75t_R", A=0, B=0, C=0, D=1) == 1
    assert f("NAND2xp5_ASAP7_75t_R", A=1, B=1) == 0 and f("MAJIxp5_ASAP7_75t_R", A=1, B=1, C=0) is None


def test_strap_pad_bits_are_unverified_only_when_the_bit_is_the_feeding_one():
    stop = ["gate", "u_bound.u_r8b_strap_r8pad_s/_1_"]
    for ends, want in ((("x_fw_i[0]", "x_fw_i[1]"), (2, 0)), (("x_fw_i[1]", "x_fw_i[0]"), (0, 2)), ((None, None), (0, 2))):
        F, G = _fe_die()
        kit = [[18, stop + [e] if e else list(stop)] for e in ends]
        _, rec = V.measured_face_credit(F, G, {2: ("p", "cmd_wo")}, {"p": {"cmd_wo": kit}}, {"p": {"u_core"}},
                                        assigns={"fup": {"ch_up_o": "chr_c"}})
        assert (rec["bits_unverified_comb_core"], rec["bits_not_matched"]) == want, ends
