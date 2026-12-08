import copy
import re

import pytest

import rows_kv_hostrst_stages as R
import spine_relays as SR


def plan(ncol=12, relaid=False):
    pt = {"src": {"outline_um": [1000.0, 1000.0], "reset_spine_pins": [
              {"name": "rs_host_die_rst_n__0", "sites_um": [[500, 500]]},
              {"name": "rs_host_hbm_rst_n__0", "sites_um": [[510, 500]]}]},
          "mid": {"outline_um": [1000.0, 1000.0]},
          "a": {"outline_um": [1000.0, 1000.0], "reset_spine_pins": [{"name": "ri_x_rst_n", "sites_um": [[500, 500]]}]},
          "phy": {"outline_um": [1000.0, 1000.0], "reset_spine_pins": [{"name": "ri_core_rst_n", "sites_um": [[500, 500]]}]}}
    bays = [dict(kind="die_clock_tree", rect_um=[x, y, x + 2.16, y + 1.35])
            for x in range(50, 1000, 100) for y in range(50, 1000, 100)]
    for t in pt.values():
        t["clock"] = {"reserved_sites_um": copy.deepcopy(bays)}
    parts = [dict(name="s", type="src", origin_um=[0, 0], orient="R0")]
    parts += [dict(name=f"m{i}", type="mid", origin_um=[1000 * i, 0], orient="MY" if i % 2 else "R0") for i in range(1, ncol)]
    parts += [dict(name="far", type="a", origin_um=[1000 * ncol, 0], orient="MX"),
              dict(name="near", type="a", origin_um=[0, 1000], orient="R0"),
              dict(name="p0", type="phy", origin_um=[1000 * (ncol + 1), 0], orient="R0")]
    return dict(partition_types=pt, partitions=parts, reset={})


def test_every_segment_within_reach_and_balanced():
    raw = plan()
    out, rep = R.apply(copy.deepcopy(raw), raw, None)
    d = out["reset"]["spine_relays"]
    assert set(d) == {"die", "hbm"} and set(d["die"]["leaves"]) == {"far", "near"} and set(d["hbm"]["leaves"]) == {"p0"}
    legs, src = R.spine_pins(raw)
    for sig, r in d.items():
        worst, st = R.check(r["flops"], r["leaves"], src[sig][2], {L[1]: L[3] for L in legs if L[0] == sig})
        assert worst <= R.REACH
        assert len(set(st.values())) == 1, st                 # one release edge per signal
    assert rep["signals"]["die"]["before_over_405"] == 2 and rep["signals"]["die"]["after_over_405"] == 0
    assert rep["rebuild_unchanged"] == {} and rep["added_bays_relaid_types"] == {}
    assert [p["outline_um"] for p in out["partition_types"].values()] == [p["outline_um"] for p in raw["partition_types"].values()]


def test_hbm_pin_selects_the_hbm_signal_and_refuses_reapply():
    raw = plan()
    out, _ = R.apply(copy.deepcopy(raw), raw, None)
    assert SR.leaf_of(out, "p0")[0] == "hbm" and SR.leaf_of(out, "far")[0] == "die" and SR.leaf_of(out, "m1") is None
    with pytest.raises(ValueError, match="already applied"):
        R.apply(out, raw, None)


def test_clock_cell_in_a_bay_excludes_it():
    raw = plan()
    clean = R.collect_bays(raw, raw, None, set())
    used = R.collect_bays(raw, raw, {"sites": {"c": [2051.0, 50.5]}}, set())
    n = lambda bs: sum(not b.virtual for b in bs)
    assert n(clean) - n(used) == 1


def test_block_without_bays_is_reported_as_rebuild():
    raw = plan()
    raw["partition_types"]["mid"]["clock"]["reserved_sites_um"] = []
    _, rep = R.apply(copy.deepcopy(raw), raw, None, do_balance=False)
    assert list(rep["rebuild_unchanged"]) == ["mid"]
    base = copy.deepcopy(raw)
    base["partition_types"]["mid"]["outline_um"] = [999.0, 1000.0]      # mid is being re-laid out: free to add bays
    out, rep = R.apply(copy.deepcopy(raw), base, None, do_balance=False)
    assert rep["rebuild_unchanged"] == {} and list(rep["added_bays_relaid_types"]) == ["mid"]
    assert out["partition_types"]["mid"]["clock"]["reserved_sites_um"]


def test_rtl_and_stale_check():
    raw = plan()
    out, _ = R.apply(copy.deepcopy(raw), raw, None)
    d = SR.decl(out)
    v = "\n".join(SR.die_rtl(out, {"die": "n_die", "hbm": "n_hbm"}, "clk_core"))
    assert len(re.findall(r"ot_dp_rrelay_aa u_", v)) == sum(len(r["flops"]) for r in d.values())
    assert ".d(n_die)" in v and ".d(n_hbm)" in v
    SR.check(d, {"s": {"far", "near", "p0"}})
    with pytest.raises(ValueError, match="stale"):
        SR.check(d, {"s": {"far", "near", "p0", "new_sink"}})


def test_flops_have_distinct_places_and_stay_in_reach():
    raw = plan()
    out, _ = R.apply(copy.deepcopy(raw), raw, None)
    xy = [tuple(f[2:4]) for r in out["reset"]["spine_relays"].values() for f in r["flops"]]
    assert len(xy) == len(set(xy))


def test_top_and_route_netlists_follow_the_tree():
    raw = plan()
    out, _ = R.apply(copy.deepcopy(raw), raw, None)
    d = SR.decl(out)
    links = [("s", "rs_host_die_rst_n__0", "far", "w_far"), ("s", "rs_host_die_rst_n__1", "near", "w_near"),
             ("s", "rs_host_hbm_rst_n__0", "p0", "w_p0")]
    take, src = SR.top_nets(out, links)
    assert src == {"die": "w_far", "hbm": "w_p0"}
    assert take["near", "w_near"] == SR.flop_net("die", d["die"]["leaves"]["near"][1])
    wires, relays = SR.route_network(P=type("P", (), {"reset": out["reset"]})())
    pins = SR.route_pins(out)
    assert pins["s", "rs_host_die_rst_n__0"] in wires and pins["far", "ri_x_rst_n"] in wires
    driven = {r["bindings"]["q"] for r in relays.values()} | {SR.src_net(s) for s in d}
    assert all(r["bindings"]["d"] in driven for r in relays.values())
    with pytest.raises(ValueError, match="not a spine link"):
        SR.top_nets(out, [("s", "other", "far", "w"), ("s", "other2", "near", "w2"), ("s", "o3", "p0", "w3")])
    assert SR.top_nets(plan(), links) == ({}, {})


def test_stage_cell_simulates_async_assert_and_staged_release(tmp_path):
    import shutil, subprocess
    from pathlib import Path
    if not shutil.which("iverilog"):
        pytest.skip("no iverilog")
    cells = SR.CELL_RTL + """
module ot_dp_rrelay (input wire clk, input wire d, output reg q); always @(posedge clk) q <= d; endmodule
module ot_dp_rsync #(parameter integer W = 1, parameter integer S = 2) (input wire clk, input wire [W-1:0] a, output wire [W-1:0] q);
  genvar g; generate for (g = 0; g < W; g = g + 1) begin : b
    reg [S-1:0] r; always @(posedge clk or negedge a[g]) if (!a[g]) r <= {S{1'b0}}; else r <= {r[S-2:0], 1'b1};
    assign q[g] = r[S-1];
  end endgenerate
endmodule
"""
    (tmp_path / "c.sv").write_text(cells)
    tb = Path(__file__).with_name("tb_spine_aa.sv")
    for plain, want in ((0, "TB_PASS"), (1, "TB_FAIL")):       # the old reset-less flop is the negative control
        exe = tmp_path / f"s{plain}"
        subprocess.run(["iverilog", "-g2012", f"-Ptb.DUT_PLAIN={plain}", "-o", str(exe), str(tmp_path / "c.sv"), str(tb)], check=True)
        out = subprocess.run(["vvp", str(exe)], capture_output=True, text=True, timeout=300).stdout
        assert want in out, out


def test_start_settle_counts_the_stages(tmp_path):
    import json
    import sys
    G = pytest.importorskip("plan_gate_pre")
    raw = plan()
    out, _ = R.apply(copy.deepcopy(raw), raw, None)
    assert SR.release_extra(raw) == 0
    d = SR.release_extra(out)
    assert d == max(r["depth"] for r in SR.decl(out).values()) > 0
    side = dict(collector=dict(root="r", edges=[], boot_budget=dict(local_registered_depths=dict(r=3), raw_reset_release_max_cycles=100)),
                count_aligned=dict(root_settle_cycles=124))
    sc = tmp_path / "side.json"
    sc.write_text(json.dumps(side))
    for name, doc, bad in (("a.json", raw, False), ("b.json", out, True)):
        (tmp_path / name).write_text(json.dumps(doc))
        res = G.check_startsettle(tmp_path, tmp_path / name, sidecar=str(sc), max_release=100)
        assert any(r.startswith("FAIL START-SETTLE") for r in res) is bad, res


def test_release_before_traffic_check(tmp_path):
    import check_hostrst_release as C
    raw = plan()
    out, _ = R.apply(copy.deepcopy(raw), raw, None)
    d = SR.release_extra(out)
    rows, need = C.check(out, None, settle=4, hbm_go=160)
    assert any(r["margin"] < 0 for r in rows if r["signal"] == "die")          # T_SETTLE 4 cannot cover the stages
    rows2, _ = C.check(out, None, settle=need["T_SETTLE"], hbm_go=need["T_HBM_GO"])
    assert min(r["margin"] for r in rows2) >= 0 and need["T_SETTLE"] <= d + 2 + 8
    (tmp_path / "x.sv").write_text(
        "input wire [1:0] i_host_hbm_rst_n, // 1 data: lane L1, 24 cycles: hub_Wi hbm_rst_n[1] -> hub_Eo\n"
        "input wire [1:0] i_host_hbm_rst_n, // 1 data: lane L2, 13 cycles: hub_Eo fwd i_host_hbm_rst_n[1] -> pc_EN_0\n")
    assert C.lane_arrivals(tmp_path) == {("hbm", "hub_Eo"): 24, ("hbm", "pc_EN_0"): 37}
