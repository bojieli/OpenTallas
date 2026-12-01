"""KV-LANDREACH 11-29 softseat_census.py: a soft-cell launch into a first plan station or out register, seated vs unseated."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import softseat_census as SC  # noqa: E402

RTL = """module t(input clk);
    wire [0:0] w_vport_E_fault;
    qkd_v #(.DQ(1)) u_vport_E (
        .clk(clk),
        .fault(w_vport_E_fault),
        .x(y));
    wire [3:0] w_rly_b;
    ot_rly u_rly (.clk(clk), .b(w_rly_b));
    ot_dp_st #(.W(1)) u_ist_o_vport_E_N_f_0 (.clk(clk), .rst_n(rst_n), .d(w_vport_E_fault[0]), .ea(rst_n), .q(a), .eq(b));
    ot_dp_st #(.W(4)) u_bout_o_r_p (.clk(clk), .rst_n(rst_n), .d(w_rly_b), .ea(rst_n), .q(c), .eq(d));
    ot_dp_st #(.W(4)) u_ist_o_z_1 (.clk(clk), .rst_n(rst_n), .d(w_rly_b), .ea(rst_n), .q(c), .eq(d));
endmodule
"""


def test_unseated_station_leg_and_seated_out_register(tmp_path):
    (tmp_path / "t.sv").write_text(RTL)
    plan = dict(partitions=[dict(name="p", type="t")],
                partition_types=dict(t=dict(relay_sites={"u_rly.b[0]": [1.0, 2.0], "u_rly.b[1]": [3.0, 4.0]})))
    res = SC.census(plan, tmp_path)["t"]
    by = {l["reg"]: l for l in res}
    assert set(by) == {"u_ist_o_vport_E_N_f_0", "u_bout_o_r_p"}         # only FIRST registers (u_ist_*_0, u_bout_*)
    assert by["u_ist_o_vport_E_N_f_0"]["cell"] == "u_vport_E.fault" and not by["u_ist_o_vport_E_N_f_0"]["seated"]
    assert by["u_bout_o_r_p"]["seated"] and by["u_bout_o_r_p"]["seat"] == [2.0, 3.0]


def test_reach_fail_from_median_of_destinations(tmp_path):
    """a soft cell is one placement: legs whose seat is > hop from the L1 median of its destinations are REACH-FAIL"""
    T = dict(internal_stations=[dict(conn="bus:a", regs_um=[[0.0, 0.0]]), dict(conn="bus:b", regs_um=[[100.0, 0.0]]),
                                dict(conn="bus:c", regs_um=[[1000.0, 0.0]])])
    legs = [dict(reg="u_ist_a_0", bus="a", cell="u_v.x", seated=False, seat=None),
            dict(reg="u_ist_b_0", bus="b", cell="u_v.y", seated=False, seat=None),
            dict(reg="u_ist_c_0", bus="c", cell="u_v.z", seated=False, seat=None)]
    SC.reach({"t": legs}, dict(partition_types=dict(t=T)), None, hop=405.0)
    assert [l["cell_site"] for l in legs] == [[100.0, 0.0]] * 3     # L1 median
    assert [l["reach_fail"] for l in legs] == [False, False, True]
    assert legs[2]["dist_um"] == 900.0


def test_pre_findings_are_advisory_only(tmp_path, monkeypatch):
    """the PRE hook only ever emits WARN ADV-SOFTREACH / LIST lines (fewer-rules: advisory until the fix exists)"""
    (tmp_path / "t.sv").write_text(RTL)
    plan = dict(partitions=[dict(name="p", type="t")],
                partition_types=dict(t=dict(relay_sites={"u_rly.b[0]": [1.0, 2.0]},
                                            internal_stations=[dict(conn="bus:o_vport_E_N_f", regs_um=[[2000.0, 0.0]])])))
    monkeypatch.setattr(SC, "reach", lambda res, plan, targets, hop: [l.update(reach_fail=l["reg"].startswith("u_ist"), dist_um=900.0)
                                                                   for ls in res.values() for l in ls] and res)
    import types
    monkeypatch.setitem(sys.modules, "schema", types.SimpleNamespace(Plan=lambda d: d))   # scoped: never leaks into later tests
    monkeypatch.setitem(sys.modules, "check", types.SimpleNamespace(_bus_targets=lambda P, tn: {}))
    lines = SC.findings(plan, tmp_path)
    assert lines and all(x.startswith(("WARN ADV-SOFTREACH", "LIST ADV-SOFTREACH")) for x in lines)
    assert "1 REACH-FAIL soft-cell leg(s)" in lines[0] and "u_vport_E.fault -> u_ist_o_vport_E_N_f_0" in lines[0]
