#!/usr/bin/env python3
"""rows_kv_pin_reseat: pin-side re-seat keeps the count and the reach; planted breaks refuse."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import relay_branch as RB  # noqa: E402
import rows_kv_pin_reseat as R  # noqa: E402

NET = """
module m;
    ot_dp_st #(.W(4)) u_bin_i_x_p (.clk(clk), .d(i_x_p[3:0]), .q(i_x_p_q));
    ot_dp_st #(.W(4)) u_ist_o_x_0 (.clk(clk), .d({D0}), .q(o_x_is0_q));
    ot_dp_st #(.W(4)) u_ist_o_x_1 (.clk(clk), .d(o_x_is0_q), .q(o_x_is1_q));
    ot_dp_st #(.W(4)) u_bout_o_x (.clk(clk), .d(o_x_is1_q), .q(o_x));
{EXTRA}
endmodule
"""


def plan(cores=(), regs=((1000, 1000), (700, 1000))):
    return dict(
        partition_types=dict(t=dict(outline_um=[1200, 1000], buses=[], hard_cores=list(cores), internal_stations=[
            dict(conn="bus:o_x", regs_um=[list(r) for r in regs], to_um=[600, 1000], from_um=[1200, 1000])])),
        partitions=[dict(name="p", type="t", orient="R0", origin_um=[0, 0])],
        ports=[dict(face="W", window_um=[500, 503], width=4, dst=dict(part="p", bus="i_x_p"))])


def run(J, d0="i_x_p_q[3:0]", extra=""):
    return R.reseat_type(J, "t", RB.Netlist(NET.replace("{D0}", d0).replace("{EXTRA}", extra)))


def hops(J):
    e = J["partition_types"]["t"]["internal_stations"][0]
    pts = [R.pins(J, "t", "i_x_p")[0]] + e["regs_um"] + [e["to_um"]]
    return [R.md(a, b) for a, b in zip(pts, pts[1:])]


def test_reseat():
    J = plan()
    assert R.pins(J, "t", "i_x_p")[0] == (1200, 500)
    assert max(hops(J)) > R.REACH            # pin (1200,500) -> (1000,1000) = 700
    moves, left = run(J)
    assert len(moves) == 1 and not left
    assert len(J["partition_types"]["t"]["internal_stations"][0]["regs_um"]) == 2
    assert max(hops(J)) <= R.REACH + 1e-6


def test_within_reach_untouched():
    J = plan(regs=((1100, 700), (700, 1000)))
    before = json.dumps(J)
    assert run(J) == ([], {}) and json.dumps(J) == before


def test_merge_refused():
    moves, left = run(plan(), d0="{i_x_p_q[1:0], local_q[1:0]}")
    assert not moves and "more than lane" in left["o_x"]


def test_second_reader_refused():
    moves, left = run(plan(), extra="    ot_dp_st #(.W(4)) u_tap (.clk(clk), .d(o_x_is0_q), .q(t_q));")
    assert not moves and "second reader" in left["o_x"]


def test_second_reader_through_assign_refused():
    extra = "    assign alias_q = o_x_is0_q;\n    ot_dp_st #(.W(4)) u_tap (.clk(clk), .d(alias_q), .q(t_q));"
    moves, left = run(plan(), extra=extra)
    assert not moves and "second reader" in left["o_x"]


def test_exact_sites_refused():
    J = plan()
    J["partition_types"]["t"]["internal_stations"][0]["bit_sites_um"] = [[[1000, 1000]], [[700, 1000]]]
    before = json.dumps(J)
    moves, left = run(J)
    assert not moves and "bit_sites_um" in left["o_x"] and json.dumps(J) == before


def test_rank_count_mismatch_refused():
    J = plan(regs=((1000, 1000), (800, 1000), (700, 1000)))
    moves, left = run(J)
    assert not moves and "ranks, plan 3" in left["o_x"]


def test_too_far_refused():
    J = plan()
    J["partition_types"]["t"]["internal_stations"][0]["to_um"] = [0, 0]   # > 3 hops of reach
    before = json.dumps(J)
    moves, left = run(J)
    assert not moves and left and json.dumps(J) == before


def test_rank_not_on_core():
    core = dict(origin_um=[850, 450], outline_um=[360, 120])      # across the pin and the first stretch of path
    J = plan(cores=[core])
    moves, left = run(J)
    for m in moves:
        assert not any(R.inside(p, R.boxes(J["partition_types"]["t"])) for p in m["regs_um"])
    big = plan(cores=[dict(origin_um=[0, 0], outline_um=[1200, 999])])
    big["partition_types"]["t"]["internal_stations"][0]["to_um"] = [400, 0]
    big["partition_types"]["t"]["internal_stations"][0]["regs_um"] = [[1000, 0], [700, 0]]
    moves, left = run(big)
    assert not moves and left


if __name__ == "__main__":
    for n, f in sorted(globals().items()):
        if n.startswith("test_"):
            f()
            print("PASS", n)
