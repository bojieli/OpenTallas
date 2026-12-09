import check_hostrst_release as C

SV = """
  qkd a (.u_control__service_ready(kvhw_sg_a), .x(y));
  qkd b (.u_ctrl__local_service_ready(%s));
  kvhw_settle #(.N(128)) u_a (.clk(ck), .arst_n(die_rst_n ), .d(\\g.service_ready ), .q(kvhw_sg_a));
  kvhw_settle #(.N(128)) u_b (.clk(ck), .arst_n(%s ), .d(\\g.service_ready ), .q(kvhw_sg_b));
"""


def test_both_gates_found():
    assert C.parent_gates(SV % ("kvhw_sg_b", "die_rst_n")) == {C.STEP_GATE: 128, C.PEER_GATE: 128}


def test_ungated_advertisement_and_wrong_reset_are_not_counted():
    assert C.PEER_GATE not in C.parent_gates(SV % ("\\g.service_ready ", "die_rst_n"))
    assert C.PEER_GATE not in C.parent_gates(SV % ("kvhw_sg_b", "por_n"))


def test_coordinator_advertisement_gate_has_its_own_name():
    sv = SV % ("kvhw_sg_b", "die_rst_n")
    assert C.RANK_GATE not in C.parent_gates(sv)
    sv += """
  qkd c (.u_peer_codec__service_ready(kvhw_sg_c));
  kvhw_settle #(.N(128)) u_c (.clk(ck), .arst_n(die_rst_n ), .d(x), .q(kvhw_sg_c));
"""
    assert C.parent_gates(sv)[C.RANK_GATE] == 128


def test_settled_input_is_found_only_from_a_die_reset_gate():
    sv = SV % ("kvhw_sg_b", "die_rst_n") + """
  qkd t (.u_ctrl__settled(kvhw_sg_t));
  kvhw_settle #(.N(128)) u_t (.clk(ck), .arst_n(die_rst_n ), .d(1'b1 ), .q(kvhw_sg_t));
"""
    assert C.parent_gates(sv)[C.SETTLED_GATE] == 128
    assert C.SETTLED_GATE not in C.parent_gates(sv.replace(".arst_n(die_rst_n ), .d(1'b1", ".arst_n(por_n ), .d(1'b1"))
