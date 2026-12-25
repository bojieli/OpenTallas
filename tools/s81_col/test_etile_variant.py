import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from etile_variant import signature

T = """module t (input wire [14:0] i_cc);
    dsfd_qbank_S u_u_bs10 (
        .i_x0({w_a[1], w_a[0]}),
        .i_x1({i_xb[1], i_xb[0]})
    );
    ot_s81_cfg7_seq #(.AW(15)) u_u_s10 (
        .lc({i_cc[14], i_cc[13]})
    );
endmodule"""


def test_signature_names_the_census_variant():
    s = signature(T.replace("{i_xb[1], i_xb[0]}", "{w_b[1], w_b[0]}"))
    assert (s["i_x0"], s["i_x1"], s["lc"], s["variant"]) == ("relay", "relay", "direct", "ET00")
    assert signature(T.replace("{i_cc[14], i_cc[13]}", "{w_cc[14], w_cc[13]}").replace("{i_xb[1], i_xb[0]}", "{w_b[1], w_b[0]}"))["variant"] == "ET01"
    et04 = T.replace("{w_a[1], w_a[0]}", "{i_a[1], i_a[0]}").replace("{i_xb[1], i_xb[0]}", "{w_b[1], w_b[0]}")
    assert signature(et04)["variant"] == "ET04" and signature(T.replace("{w_a[1], w_a[0]}", "{i_a[1], i_a[0]}"))["variant"] == "ET02"
