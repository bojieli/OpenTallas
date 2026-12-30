"""svc_sx_netlist.py: counted edit of the score lanes, and the refusals (planted faults)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_sx_netlist as S  # noqa: E402

HOPS = {"sg": 1, "ss": 1}


def net(k, f):
    return (f"  wire [1076:0] w_{k}_00_01_src, w_{k}_00_01_dst;\n  wire [1076:0] w_{k}_00_01_lnd;\n"
            f"  dsdv_svc_busland_1077 ld_{k}_00_01 (.i(w_{k}_00_01_src), .o(w_{k}_00_01_lnd));\n"
            f"  a u0 (.{f}o_v_n(w_{k}_00_01_src[0:0]), .{f}o_d_n(w_{k}_00_01_src[1076:1]));\n"
            f"  b u1 (.{f}i_v_s(w_{k}_00_01_lnd[0:0]), .{f}i_d_s(w_{k}_00_01_lnd[1076:1]));\n")


GOOD = net("sg", "g") + net("ss", "s") + "  wire [1076:0] w_other;\n"


def test_transform():
    out, rep = S.transform(GOOD, HOPS)
    assert rep["to_bits"] == 539 and out.count("dsdv_svc_busland_539 ld_s") == 2
    assert out.count("[538:1]") == 4 and "wire [1076:0] w_other;" in out
    assert [l for l in out.split("\n") if "1076" in l] == ["  wire [1076:0] w_other;"]


@pytest.mark.parametrize("old,new", [
    (".go_d_n(w_sg_00_01_src[1076:1])", ".go_d_n(w_sg_00_01_src[1076:2])"),     # a face not rewritten
    ("dsdv_svc_busland_1077 ld_ss_00_01", "dsdv_svc_busland_805 ld_ss_00_01"),  # a landing missing
    ("  wire [1076:0] w_ss_00_01_lnd;\n", ""),                                  # a declaration missing
    ("w_other;", "w_other; assign x = w_sg_00_01_dst[900];"),                   # a reader above the sliced lane
])
def test_planted_fault_refused(old, new):
    assert GOOD.count(old) == 1
    with pytest.raises(SystemExit):
        S.transform(GOOD.replace(old, new), HOPS)


def test_wrong_hop_count_refused():
    with pytest.raises(SystemExit):
        S.transform(GOOD)          # the die has 25 + 25 hops
