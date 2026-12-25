"""LATCH-FLOP: latch / half-cycle capture -> full-cycle flop at +1 cycle (tools/die_plan/latch_flop.py).  Every test fails on
the old behaviour (no knob, no transform): the +1 relation bench, the ring writer scope, the K / PAD bookkeeping."""
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import latch_flop as LF  # noqa: E402
import clock_landings as CL  # noqa: E402
import count_align_bind as CB  # noqa: E402
import count_align_plan as CAP  # noqa: E402
import schema  # noqa: E402

T = 833.0


def plan(**kw):
    return {"clock": {"ring_hold": {"sender_ps": 80, "write_edge": "fall"}, "latch_flop": dict(enable=True, **kw)}}


# ---- knob: default OFF, fail closed ------------------------------------------------------------------------------
def test_absent_or_disabled_is_off_and_byte_identical():
    assert LF.spec({}) is None and LF.spec(None) is None
    assert LF.spec({"clock": {"latch_flop": {"enable": False, "lk": {"t": ["x"]}}}}) is None
    p = {"clock": {"ring_hold": {"sender_ps": 80, "write_edge": "fall"}}}
    assert CL.ring_write_fall(p, "ot_s81sl_leaf__t46") is True          # old behaviour
    assert LF.compile_plan(p) == p and LF.hop_flop_entries(p) == {}


def test_unknown_key_or_bad_shape_is_refused():
    for bad in ({"typo": 1}, {"ring_write_rise": "t46"}, {"lk": {"t": []}}, {"lk": {"t": "u_lk_*"}}, {"origin_sync": {"r": 0}},
                {"origin_sync": {"r": True}}):
        with pytest.raises(LF.LatchFlopError):
            LF.spec(plan(**bad))


def test_schema_accepts_the_knob_and_rejects_typos():
    node = schema.SCHEMA["properties"]["clock"]["properties"]["latch_flop"]
    ok = dict(enable=True, ring_write_rise=["a"], lk={"t": ["u_lk_*"]}, hop_flop={"t": {"s": [0, 2]}}, origin_sync={"r": 1})
    for v, good in ((ok, True), (dict(ok, ring_wite_rise=["a"]), False), (dict(ok, origin_sync={"r": 0}), False), ({"lk": {}}, False)):
        errs = []
        schema._check(v, node, "$", errs)
        assert (not errs) is good, (v, errs)


# ---- K2: ring writer scope ----------------------------------------------------------------------------------------
def test_ring_write_rise_scopes_one_type_and_its_split_copies():
    p = plan(ring_write_rise=["ot_s81sl_leaf__t46"])
    assert CL.ring_write_fall(p, "ot_s81sl_leaf__t46") is False
    assert CL.ring_write_fall(p, "ot_s81sl_leaf__t46__clabc") is False
    assert CL.ring_write_fall(p, "ot_s81sl_leaf__t47") is True
    assert CL.ring_write_fall(p) is True                                    # die-level flag untouched
    p["clock"]["latch_flop"]["enable"] = False
    assert CL.ring_write_fall(p, "ot_s81sl_leaf__t46") is True              # off = the old behaviour


def test_write_fall_of_the_planner_follows_the_knob():
    rows_plan = {"clock": plan(ring_write_rise=["rx"])["clock"], "partitions": [{"name": "p0", "type": "rx"}, {"name": "p1", "type": "tx"}],
                 "ports": [{"id": "x0", "dst": {"part": "p0"}}, {"id": "x1", "dst": {"part": "p1"}}]}
    assert CAP.write_fall_of(rows_plan, {"x0", "x1"}) == {"x1"}


# ---- K1'': ft hop flops compile into the existing xtap_flop ------------------------------------------------------
def test_hop_flop_compiles_into_xtap_flop_that_schema_reads():
    p = plan(hop_flop={"t46": {"ft2": [1, 0, 1]}})
    p["clock"]["ft_hop_lockup"] = {"xtap_flop": {"t46": {"ft2": [3]}}}
    q = LF.compile_plan(p)
    assert schema.ft_hop_xtap(q, "t46", "ft2") == [0, 1, 3]
    assert schema.ft_hop_xtap(p, "t46", "ft2") == [3]                       # input plan not modified


# ---- K1: RTL rewrite -----------------------------------------------------------------------------------------------
RTL = """module top(input clk, input [3:0] a, output [3:0] y);
    wire [3:0] x, z;
    ot_dp_lk #(.W(4)) u_lk_nk_a (.clk(clk), .d(a), .q(x));
    ot_dp_lk #(.W(4)) u_lk_nk_b (.clk(clk), .d(x), .q(z));
    ot_dp_lk #(.W(1)) u_lk_other (.clk(clk), .d(z[0]), .q(y[0]));
    assign y[3:1] = z[3:1];
endmodule
"""


def test_rtl_rewrite_converts_only_matches_and_adds_cell_once():
    out, done = LF.rewrite_rtl(RTL, ["u_lk_nk_*"])
    assert done == ["u_lk_nk_a", "u_lk_nk_b"]
    assert out.count("ot_dp_lkf #(.W(4))") == 2 and "ot_dp_lk #(.W(1)) u_lk_other" in out
    assert out.count("module ot_dp_lkf") == 1
    with pytest.raises(LF.LatchFlopError):                                  # already flops: nothing left to convert
        LF.rewrite_rtl(out, ["u_lk_nk_*"])


def test_rtl_rewrite_fails_closed_on_a_glob_that_matches_nothing():
    with pytest.raises(LF.LatchFlopError):
        LF.rewrite_rtl(RTL, ["u_lk_nk_*", "u_nope_*"])


# ---- K1: netlist transform + the +1 exactness bench (iverilog) ---------------------------------------------------
def design(en=None):
    return {"modules": {"m": {"ports": {"clk": {"direction": "input", "bits": [2]}, "d": {"direction": "input", "bits": [3]},
                                        "q": {"direction": "output", "bits": [4]}},
                              "cells": {"lat0": {"type": "$_DLATCH_N_", "parameters": {}, "attributes": {},
                                                 "port_directions": {"E": "input", "D": "input", "Q": "output"},
                                                 "connections": {"E": [en or 2], "D": [3], "Q": [4]}}},
                              "netnames": {"clk": {"bits": [2]}, "d": {"bits": [3]}, "q": {"bits": [4]}}}}}


def test_netlist_converts_latch_to_rising_flop_same_nets():
    d, done = LF.convert_netlist(design(), "m", "clk")
    c = d["modules"]["m"]["cells"]["lat0"]
    assert done == ["lat0"] and c["type"] == "$_DFF_P_" and c["connections"] == {"C": [2], "D": [3], "Q": [4]}
    assert design()["modules"]["m"]["cells"]["lat0"]["type"] == "$_DLATCH_N_"      # source untouched


def test_netlist_refuses_a_latch_not_enabled_by_the_clock():
    with pytest.raises(LF.LatchFlopError):
        LF.convert_netlist(design(en=9), "m", "clk")


TB = """`timescale 1ns/1ps
module lat1(input clk, input d, output reg q); always @(*) if (!clk) q = d; endmodule
module m_wire(input clk, input d, output q); assign q = d; endmodule
module m_two(input clk, input d, output reg q); reg r; always @(posedge clk) begin r <= d; q <= r; end endmodule
module m_neg(input clk, input d, output reg q); always @(negedge clk) q <= d; endmodule
module tb;
  reg clk = 0; reg d = 0; reg [31:0] seed = 32'h1234567;
  wire qa, qb;
  lat1 u_a(.clk(clk), .d(d), .q(qa));
  `DUT u_b(.clk(clk), .d(d), .q(qb));
  reg qa_prev = 0; integer n = 0, bad = 0, prev_ok = 0;
  always #5 clk = ~clk;
  always @(posedge clk) begin seed = seed * 1103515245 + 12345; d <= seed[16]; end
  // sample just before each rising edge: latch (transparent low) shows d of this cycle; the flop must show the previous one
  always @(posedge clk) begin
    #8; // clk high half: sample at 8 ns after rise = 2 ns before next rise (clk low again at +5)
    if (n > 3) begin if (qb !== qa_prev) bad = bad + 1; end
    qa_prev = qa; n = n + 1;
  end
  initial begin #3000; $display("RESULT bad=%0d n=%0d", bad, n); $finish; end
endmodule
"""


def run_bench(dut, extra=""):
    iv = shutil.which("iverilog")
    assert iv, "iverilog is required (no silent skip)"
    d = Path(tempfile.mkdtemp(prefix="lf_"))
    try:
        (d / "tb.sv").write_text(TB + extra)
        wrap = "module real_dut(input clk, input d, output q); " + dut + " endmodule\n"
        (d / "w.sv").write_text(wrap + LF.LKF_CELL)
        r = subprocess.run([iv, "-g2012", "-DDUT=real_dut", "-o", str(d / "a.out"), str(d / "tb.sv"), str(d / "w.sv")], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        o = subprocess.run(["vvp", str(d / "a.out")], capture_output=True, text=True).stdout
        return int(o.split("bad=")[1].split()[0]), int(o.split("n=")[1].split()[0])
    finally:
        shutil.rmtree(d, True)


def test_bench_the_converted_flop_is_exactly_one_cycle_behind_the_latch():
    bad, n = run_bench("ot_dp_lkf #(.W(1)) u (.clk(clk), .d(d), .q(q));")
    assert n > 100 and bad == 0


@pytest.mark.parametrize("name,body", [
    ("latch kept", "lat1 u (.clk(clk), .d(d), .q(q));"),
    ("wire", "m_wire u (.clk(clk), .d(d), .q(q));"),
    ("two stages", "m_two u (.clk(clk), .d(d), .q(q));"),
    ("falling-edge flop", "m_neg u (.clk(clk), .d(d), .q(q));"),
])
def test_bench_mutants_fail_the_plus_one_relation(name, body):
    bad, n = run_bench(body)
    assert bad > 20, (name, bad, n)


# ---- K2 / K3: count-align bookkeeping ------------------------------------------------------------------------------
def row(port, s, d, dd, up=40, dn=40):
    return dict(port=port, src=s, dst=d, d_ps=dd, p_up_ps=up, p_dn_ps=dn, unshared_a_ps=1000.0, unshared_b_ps=1000.0,
                margin_ps=T / 2 - max(abs(dd + up), abs(dd - dn)))


ROWS = [row("ab", "a", "b", 0.8 * T, 30, 30), row("bc", "b", "c", 100), row("ca", "c", "a", -60, 200, 200)]


def rows_bc(dd):
    return [row("ab", "a", "b", 0.8 * T, 30, 30), row("bc", "b", "c", dd, 40, 60), row("ca", "c", "a", -60, 200, 200)]


def test_fall_to_rise_costs_one_K_and_one_cycle_where_the_window_needs_it():
    r = LF.book_ca(rows_bc(300), T, fall_before=("bc",), fall_after=())
    assert r["ok"] and r["converted_fall_to_rise"] == ["bc"] and set(r["changed_ports"]) == {"bc"}
    (k0, k1), (l0, l1) = r["changed_ports"]["bc"]["K"], r["changed_ports"]["bc"]["sched_lat"]
    assert (k1 - k0, l1 - l0) == (1, 1) and r["cycles_total"] == 1


def test_new_bind_reprices_the_latency_table():
    # the die latency table (annotate_table) takes lat_cycles from the bind: +1 on the converted crossing, nothing else
    table = {"ports": [{"port": "ab"}, {"port": "bc"}, {"port": "ca"}], "regions": []}
    r = LF.book_ca(rows_bc(300), T, fall_before=("bc",), fall_after=())
    b0 = CB.bind(LF._plan_rows(rows_bc(300), T, ("bc",), None))
    lat0 = {pid: c["sched_lat"] for pid, c in b0["ports"].items()}
    lat1 = {pid: c["sched_lat"] for pid, c in r["bind_after"]["ports"].items()}
    assert {pid: lat1[pid] - lat0[pid] for pid in lat0} == {"ab": 0, "bc": 1, "ca": 0}


def test_fall_to_rise_is_free_where_the_rise_window_already_holds():
    r = LF.book_ca(rows_bc(100), T, fall_before=("bc",), fall_after=())
    assert r["ok"] and r["changed_ports"] == {} and r["cycles_total"] == 0     # the ledger carries the exact number, not +1 by rule


def test_fall_to_rise_of_every_crossing_keeps_loops_and_window_clean():
    r = LF.book_ca(rows_bc(300), T, fall_before=("ab", "bc", "ca"), fall_after=())
    assert r["ok"] and r["verify_after"]["identity_and_loop_errors"] == [] and r["verify_after"]["sim_window_violations"] == 0
    assert r["cycles_total"] >= 1 and set(r["converted_fall_to_rise"]) == {"ab", "bc", "ca"}


def test_unbooked_fall_to_rise_breaks_the_window_check():
    # the old behaviour: keep the fall-planned K (no +1) on a port that now writes on the rising edge
    p = LF._plan_rows(rows_bc(300), T, ("bc",), None)
    b = CB.bind(p)
    assert CB.verify(b, 200, fall_ports={"bc"})["sim_window_violations"] == 0
    assert CB.verify(b, 200, fall_ports=set())["sim_window_violations"] > 0       # same K timed as a rising write: fails


def test_origin_sync_plus_one_is_pad_plus_one_and_one_tree_cycle():
    p0 = LF._plan_rows(ROWS, T, (), None)
    tree = next(g for g in p0["regions"] if g["region"] == "b")["start_from"]["port"]
    r = LF.book_ca(ROWS, T, (), (), None, {"b": 1})
    assert r["ok"] and r["changed_pad"] == {"b": [0, 1]}
    assert r["cycles_per_port"][tree] == 1 and r["changed_ports"][tree]["K"][0] == r["changed_ports"][tree]["K"][1]


def test_a_wrong_bookkeeping_is_caught_by_the_identity_check():
    p = LF._plan_rows(ROWS, T, (), None)
    b = CB.bind(p)
    b["ports"]["bc"]["K"] += 1                       # K moved without sched_lat: the old (unbooked) behaviour
    assert CB.verify(b, 50)["identity_and_loop_errors"]


# ---- census ---------------------------------------------------------------------------------------------------------
def test_census_counts_latch_residue_per_die(tmp_path):
    hdr = "die\ttype\tfamily\tcls\tts_cause\tmeasured_setup_wns_ps\tdb_stage\tdb_host\tmode\tpred_flops\tpred_area_um2\tpred_wns_before\tpred_wns_after\tpred_nfail_before\tpred_nfail_after\tpred_cert\tmeas_frame_wns\tmeas_frame_nfail\tresidue\tcat\tnote"
    def r(die, t, res):
        v = [""] * 21; v[0], v[1], v[5], v[16], v[18] = die, t, "-50", "-60", res
        return "\t".join(v)
    f = tmp_path / "n.tsv"
    f.write_text("# c\n" + hdr + "\n" + "\n".join([r("S81", "a", "LATCH-END"), r("S81", "b", "CLK-LATENCY"), r("KV", "c", "LATCH-START,LATCH-END"), r("KV", "d", "")]) + "\n")
    res, lt = LF.census(str(f))
    assert {k: len(v) for k, v in res["S81"].items()} == {"LATCH-END": 1, "CLK-LATENCY": 1}
    assert lt == {"S81": ["a"], "KV": ["c"]}
