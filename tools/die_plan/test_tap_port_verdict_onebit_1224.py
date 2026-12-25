"""TAP-ONEBIT 12-24 (M11-SVC-HI, pvso t2_rs): a one-bit bus port `output [0:0] rst_o_0` is `rst_o_0[0]` in the database; tap_port_verdict must read it as the plan's `rst_o_0`.
Only then: a base the plan names and no other bit of it in the database.  A genuinely missing bus bit still fails."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff  # noqa: E402


def verdict(names, tap, unpadded=(), edge=(), m7=()):
    return signoff.tap_port_verdict({"names": names, "m7": list(m7)}, dict(tap_terms=list(tap), tap_unpadded_terms=list(unpadded), tap_edge_terms=list(edge)))


def test_a_one_bit_bus_port_is_the_plan_port():
    assert verdict(["rst_o_0", "rst_o_1"], ["rst_o_0[0]", "rst_o_1[0]"], m7=["rst_o_0", "rst_o_1"]) is None
    assert verdict(["a", "rst_o_0"], ["a"], unpadded=["rst_o_0[0]"]) is None                  # unpadded list
    assert verdict(["a", "rst_o_0"], ["a"], unpadded=["rst_o_0[0]"], edge=["rst_o_0[0]"], m7=["rst_o_0"]) is None   # an M7 port with its box in the edge band


def test_a_real_bus_is_not_collapsed():
    assert verdict(["d"], ["d[0]", "d[1]"]) is not None                  # d[0] is not `d` when d[1] exists: the plan's d is missing and both bits are extra
    assert verdict(["d[0]", "d[1]"], ["d[0]", "d[1]"]) is None


def test_a_base_the_plan_does_not_name_is_not_normalised():
    why = verdict(["a"], ["a", "x[0]"])
    assert why and "x[0]" in why and "not a tap port" in why


def test_a_missing_port_still_fails_and_a_bit_does_not_hide_it():
    why = verdict(["rst_o_0", "rst_o_1"], ["rst_o_0[0]"])
    assert why and "rst_o_1" in why and "1 port(s) not in the database" in why
    assert verdict(["rst_o_0"], []) is not None


def test_an_m7_port_that_lost_its_pin_still_fails():
    why = verdict(["rst_o_0"], [], unpadded=["rst_o_0[0]"], m7=["rst_o_0"])
    assert why and "1 M7 tap port(s) with no M7 pin" in why


def test_a_bit_zero_next_to_another_bit_is_never_the_base_port():
    why = verdict(["d", "d[1]"], ["d[0]", "d[1]"])
    assert why and "1 port(s) not in the database ['d']" in why
