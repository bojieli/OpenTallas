import json
import os
import sys
import tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autoclose_rows as A  # noqa: E402

PLAN = {"partition_types": {"T": {"internal_stations": [
    {"conn": "bus:o_a", "from_um": [0, 0], "regs_um": [[100, 0]], "to_um": [400, 0]},
    {"conn": "bus:o_nofrom", "regs_um": []}]}},
    "partitions": [{"name": "P", "type": "T"}],
    "ports": [{"id": "l0", "src": {"part": "P", "bus": "o_a"}, "dst": {"part": "Q", "bus": "i"}},
              {"id": "l1", "src": {"part": "P", "bus": "o_b"}, "dst": {"part": "Q", "bus": "j"}}],
    "lanes": [{"id": "L0", "ports": ["l0"], "fixed_cycles": 0}, {"id": "L1", "ports": ["l1"], "fixed_cycles": 0}],
    "latency_groups": [{"name": "G", "lanes": ["L0", "L1"]}]}


def test_row_and_report():
    st = {"lag": {"o_a": 2, "o_b": 1, "o_zz": 1}}
    ops, rep = A.build(st, "T", PLAN, {"o_a": 100}, 800000)
    assert len(ops) == 1 and ops[0]["path"].endswith("/internal_stations/0/regs_um")
    assert ops[0]["old"] == [[100, 0]] and len(ops[0]["value"]) == 3 and [100, 0] in ops[0]["value"]
    why = {r["bundle"]: r["why"] for r in rep["report"]}
    assert "no internal_stations row" in why["o_b"] and "no plan port" in why["o_zz"]
    assert rep["mapped"]["o_a"]["lanes"] == ["L0"]
    assert rep["latency_groups_to_realign"][0]["group"] == "G"
    assert rep["price"]["delta_cycles_per_token"] == 200 and rep["price"]["unpriced_bundles"] == ["o_b", "o_zz"]
    assert abs(rep["price"]["pct_tok_s"] + 100 * 200 / 800200) < 1e-9


def test_cli_hermetic():
    with tempfile.TemporaryDirectory() as d:
        for n, o in (("s", {"lag": {"o_a": 1}}), ("p", PLAN)):
            json.dump(o, open(f"{d}/{n}.json", "w"))
        rc = A.main(["--state", f"{d}/s.json", "--type", "T", "--plan", f"{d}/p.json", "--out-ops", f"{d}/o.json"])
        assert rc == 0 and json.load(open(f"{d}/o.json"))["ops"]


# ---- AUTOCLOSE-C2: plan lanes ------------------------------------------------------------------------------------------
BOUND = """module T_bound(input wire clk);
    wire [3:0] w_u_t0_cc;
    wire [3:0] w_u_y_r_0_o;
    wire [3:0] w_u_y_r_s0_0_o;
    wire [3:0] lp_a, lp_b, lp_c;
    ot_core_a u_u_t0 (.clk(clk), .cc(w_u_t0_cc[3:0]), .z(unused));  // region u_u_t0 (1 load(s))
    ot_core_b #(.W(4)) u_u_s0 (.lc(lp_a[3:0]));
    ot_core_b u_u_s1 (.lc(lp_c[3:0]));
    dsfd_rly u_u_y_r_0 (.i(w_u_t0_cc[3:0]), .o(w_u_y_r_0_o));
    dsfd_rly u_u_y_r_s0_0 (.i(w_u_t0_cc[3:0]), .o(w_u_y_r_s0_0_o));
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_u_s1_lc_0_0 (.clk(clk), .d(w_u_y_r_0_o[3:0]), .q(lp_c));
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_u_s0_lc_0_0 (.clk(clk), .d(w_u_y_r_s0_0_o[3:0]), .q(lp_b));  // relay_depth: stage 1/1
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_u_s0_lc_0_1 (.clk(clk), .d(lp_b), .q(lp_a));
endmodule
"""
KPLAN = {"partition_types": {"T": {
    "hard_cores": [{"inst": "u_r0.u_t0", "module": "A"}, {"inst": "u_r0.u_s0", "module": "B"},
                   {"inst": "u_r0.u_s1", "module": "B"}, {"inst": "u_r0.u_cf", "module": "C"}],
    "internal_stations": [
        {"conn": "bus:o_a", "launch": "u_r0.u_cf.rd", "capture": "face flop", "from_um": [0, 0], "regs_um": [[100, 0]], "to_um": [400, 0]},
        {"conn": "bus:o_b", "launch": "leaf x.y", "capture": "face bus o_b", "regs_um": []}],
    "relay_depth": [{"D": 1, "inst": "u_y_r_0", "port": "o", "stages_existing": 1}],
    "relay_branch": [{"inst": "u_y_r_0", "copies": [{"D": 0, "name": "u_y_r_s0_0", "sinks": ["u_s0"]}]}]}},
    "partitions": [{"name": "P", "type": "T"}],
    "ports": [{"id": "l0", "src": {"part": "P", "bus": "o_a"}, "dst": {"part": "Q", "bus": "i"}}],
    "lanes": [{"id": "L0", "ports": ["l0"], "fixed_cycles": 3}],
    "latency_groups": [{"name": "G", "lanes": ["L0"]}]}


def _kit(d):
    os.makedirs(f"{d}/rtl")
    open(f"{d}/rtl/T_bound.sv", "w").write(BOUND)
    json.dump({"rows": [{"inst": "u_r0." + x, "physical_inst": "u_bound.u_" + x} for x in ("u_t0", "u_s0", "u_s1", "u_cf")]}, open(f"{d}/bound_macro_paths.json", "w"))
    return d


def _key(L):
    return {(e["inst"], e["bus"], e["dir"]): e for e in L["lanes"]}


def test_lanes_plan_only_leaves_out_unprovable():
    L = A.build_lanes(KPLAN, "T")
    k = _key(L)
    e = k[("u_bound.u_u_cf", "rd", "out")]
    assert e["n"] == 1 and e["group"] == "G" and e["lanes"] == ["L0"] and e["fixed_cycles"] == [3] and e["inst_derived"]
    assert len(L["lanes"]) == 1                     # relay rows need the bound netlist; leaf/face launch is no macro pin
    assert any("needs --kit" in s["why"] for s in L["skipped"]) and any("neither end" in s["why"] for s in L["skipped"])


def test_lanes_with_kit_relay_chain():
    with tempfile.TemporaryDirectory() as d:
        L = A.build_lanes(KPLAN, "T", A.load_kit(_kit(d)))
    k = _key(L)
    assert k[("u_bound.u_u_t0", "cc", "out")]["row"]["path"].endswith("/relay_depth/0/D")
    assert k[("u_bound.u_u_s1", "lc", "in")]["row"]["kind"] == "relay_depth_source"        # fed by the original relay
    s0 = k[("u_bound.u_u_s0", "lc", "in")]                                                # 2-stage chain through a copy
    assert s0["n"] == 2 and s0["row"]["path"].endswith("/relay_branch/0/copies/0/D") and s0["group"] == "rd:u_y_r_0.o"
    assert "inst_derived" not in s0 and not L["skipped"][1:]


def test_lane_ops_branch_copy_and_report():
    with tempfile.TemporaryDirectory() as d:
        kit = A.load_kit(_kit(d))
        ll = [{"src": {"inst": "u_bound.u_u_t0", "bus": "cc"}, "dst": {"inst": "u_bound.u_u_s0", "bus": "lc[3]"}, "n": 1},
              {"src": {"inst": "u_bound.u_u_cf", "bus": "rd"}, "dst": {"inst": "u_bound.zz", "bus": "q"}, "n": 2, "x": 200, "y": 0},
              {"src": {"inst": "nope", "bus": "q"}, "dst": {"inst": "nope2", "bus": "q"}, "n": 1}]
        ops, rep = A.build({"lane_lag": ll}, "T", KPLAN, kit=kit)
    by = {o["path"]: o for o in ops}
    assert by["/partition_types/T/relay_branch/0/copies/0/D"]["old"] == 0 and by["/partition_types/T/relay_branch/0/copies/0/D"]["value"] == 1
    r = by["/partition_types/T/internal_stations/0/regs_um"]
    assert r["old"] == [[100, 0]] and r["value"].count([200, 0]) == 2 and len(r["value"]) == 3
    assert len(rep["report"]) == 1 and "no plan-priced lane" in rep["report"][0]["why"]
    assert {g["group"] for g in rep["latency_groups_to_realign"]} >= {"rd:u_y_r_0.o", "G"}


def test_lane_ops_ambiguous_rows_reported():
    with tempfile.TemporaryDirectory() as d:
        kit = A.load_kit(_kit(d))
        ll = [{"src": {"inst": "u_bound.u_u_cf", "bus": "rd"}, "dst": {"inst": "u_bound.u_u_s1", "bus": "lc"}, "n": 1}]
        ops, rep = A.lane_ops(ll, "T", KPLAN, kit)
    assert not ops and "different plan rows" in rep["report"][0]["why"]


def test_cli_lanes():
    with tempfile.TemporaryDirectory() as d:
        json.dump(KPLAN, open(f"{d}/p.json", "w"))
        _kit(f"{d}/k")
        assert A.main(["lanes", "--plan", f"{d}/p.json", "--type", "T", "--kit", f"{d}/k", "--out", f"{d}/l.json"]) == 0
        assert len(json.load(open(f"{d}/l.json"))["lanes"]) == 4
        json.dump({"lane_lag": [{"src": {"inst": "u_bound.u_u_t0", "bus": "cc"}, "dst": {"inst": "u_bound.u_u_s0", "bus": "lc"}, "n": 1}]},
                  open(f"{d}/s.json", "w"))
        rc = A.main(["--state", f"{d}/s.json", "--type", "T", "--plan", f"{d}/p.json", "--kit", f"{d}/k", "--out-ops", f"{d}/o.json"])
        assert rc == 0 and json.load(open(f"{d}/o.json"))["ops"][0]["value"] == 1
