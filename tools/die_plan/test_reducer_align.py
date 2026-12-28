import pytest

import r8 as R8
import reducer_align as A

RED = "dvs_W0.u_core.u_sub.u_red"


def sinks(st=lambda lane: 28, drop=()):
    s = {}
    for lane in range(8):
        s[f"{RED}.l_ov[{lane}]"] = ["pin", f"x.u_lrly{lane}.l_ov[0]", st(lane), False]
        for b in range(32):
            s[f"{RED}.l_out[{32 * lane + b}]"] = ["pin", f"x.u_lrly{lane}.l_out[{b}]", st(lane), False]
    return {k: v for k, v in s.items() if k not in drop}


def test_equal_depths_pass():
    rec, errs = A.check(sinks())
    assert not errs and rec[RED] == {28: list(range(8))}


@pytest.mark.parametrize("short", [1, 12])
def test_a_short_lane_group_fails(short):
    _, errs = A.check(sinks(lambda lane: 28 - short if lane >= 4 else 28))
    assert len(errs) == 1 and "lanes [4, 5, 6, 7]" in errs[0]


def test_one_short_bit_fails():
    s = sinks()
    s[f"{RED}.l_out[200]"][2] = 27
    assert A.check(s)[1]


@pytest.mark.parametrize("bit", ["l_ov[5]", "l_out[131]"])
def test_a_missing_or_tied_bit_fails(bit):
    assert A.check(sinks(drop=(f"{RED}.{bit}",)))[1]
    s = sinks()
    s[f"{RED}.{bit}"] = ["strap", "0"]
    assert A.check(s)[1]


def _bus_groups():
    def m(port, bit, lane, depth, src):
        return dict(sink_port=port, sink_bits=[[bit, bit]], source=f"{src}.{port}", asbuilt_stages=0,
                    bound_stages=depth, landed_stages=depth, lane=lane)

    def g(src_part, members):
        return dict(sink=RED, sink_part="sl_W0_su_c", src_part=src_part, members=members)
    other = dict(sink="dvs_W0.u_core.u_sub.u_suvm.u_vm8q.u_rda", sink_part="sl_W0_su_c")
    return dict(die="d", replica=[], landing=[
        g("sl_W0_su_l0", [m("l_ov", 0, "a", 28, "l0"), m("l_red0", 0, "a", 28, "l0")]),
        g("sl_W0_su_l1", [m("l_ov", 4, "b", 16, "l1"), m("l_out", 128, "b", 16, "l1")]),
        dict(other, src_part="sl_W0_su_l0", members=[m("d", 0, "a", 28, "r0")]),
        dict(other, src_part="sl_W0_su_l1", members=[m("d", 4, "b", 16, "r1")])])


def test_r8_pads_the_reducer_inputs_to_one_depth_and_leaves_lane_requests():
    raw = dict(partitions=[dict(name="sl_W0_su_c", type="su_c")])
    mem, _ = R8.solve(_bus_groups(), raw)
    landed = {(x["source"].split(".")[0], x["sink_port"]): x["landed"] for x in mem}
    assert [landed[k] for k in (("l0", "l_ov"), ("l1", "l_ov"), ("l1", "l_out"))] == [28, 28, 28]
    assert (landed[("r0", "d")], landed[("r1", "d")]) == (28, 16)     # the loadable lane values cover requests


def test_r8_check_fails_the_unpadded_reducer():
    raw = dict(partitions=[dict(name="sl_W0_su_c", type="su_c")])
    msgs, _ = R8.check(_bus_groups(), raw)
    assert any(s == "ERROR" and "joined sink" in t for s, t in msgs)
