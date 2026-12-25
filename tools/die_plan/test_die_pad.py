"""DIEPAD 12-24: pads of counted sink units are die-top stations (tools/die_plan/die_pad.py, bind.py align_r8/emit_type/emit_top).

Unit tests run the real functions; test_bind_die_pad.py runs the real binder on the tiny die."""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_pad as DP  # noqa: E402
import die_pad_table as DT  # noqa: E402

PLAN = dict(
    partition_types={"S": dict(outline_um=[600.0, 1300.0]), "U": dict(outline_um=[300.0, 300.0])},
    partitions=[dict(name="src", type="U", origin_um=[0.0, 0.0], orient="R0"),
                dict(name="near", type="U", origin_um=[400.0, 0.0], orient="R0"),
                dict(name="far", type="S", origin_um=[5000.0, 0.0], orient="R0"),
                dict(name="rot", type="S", origin_um=[5000.0, 2000.0], orient="R90")])


# ---- selection and the stage split ------------------------------------------------------------------------------------
def test_selected_modes():
    assert not DP.selected(None, "a.b") and not DP.selected(False, "a.b") and not DP.selected([], "a.b")
    assert DP.selected(True, "a.b") and DP.selected(["*"], "a.b")
    assert DP.selected([r"c16_.*\.b_d"], "c16_E0_1.u_fab.u_x_0_0.b_d") and not DP.selected([r"c16_.*\.b_d"], "x.rs_n_lo_p")


def test_die_adds_split_and_refusals():
    assert DP.die_adds(7, 2, True) == (5, 2) and DP.die_adds(7, 0, False) == (7, 0) and DP.die_adds(7, None, True) == (7, 0)
    with pytest.raises(DP.DiePadError, match="does not select"):
        DP.die_adds(7, 2, False)           # never fall back to padding the counted unit
    with pytest.raises(DP.DiePadError, match="outside"):
        DP.die_adds(2, 3, True)
    with pytest.raises(DP.DiePadError, match="outside"):
        DP.die_adds(2, -1, True)


# ---- geometry -----------------------------------------------------------------------------------------------------------
def test_rect_and_rotation():
    assert DP.rect(PLAN, "far") == (5000.0, 0.0, 5600.0, 1300.0)
    assert DP.rect(PLAN, "rot") == (5000.0, 2000.0, 6300.0, 2600.0)       # R90 swaps width and height
    with pytest.raises(DP.DiePadError, match="not in the plan"):
        DP.rect(PLAN, "nope")


def test_stations_near_is_one_station_at_the_face():
    r = DP.plan_stations(PLAN, "src", "near", 3)
    assert r["n"] == 1 and r["stations"][0]["D"] == 3 and r["hops_um"] == [DP.STREET_UM]
    # the face of `near` that looks at src is its west edge x=400; the station sits STREET_UM outside it
    assert r["stations"][0]["x"] == 400.0 - DP.STREET_UM


def test_stations_far_unit_gets_spread_stations_within_405um():
    r = DP.plan_stations(PLAN, "src", "far", 7)
    assert r["n"] > 1 and sum(s["D"] for s in r["stations"]) == 7
    assert max(r["hops_um"]) <= DP.MAX_HOP_UM
    xs = [s["x"] for s in r["stations"]]                       # signal order: source side first, unit last
    assert xs == sorted(xs) and all(x < 5000.0 for x in xs)
    gaps = [b - a for a, b in zip(xs, xs[1:])]
    assert gaps and all(g <= DP.MAX_HOP_UM + 1e-6 for g in gaps) and 5000.0 - xs[-1] <= DP.MAX_HOP_UM
    # stages are never invented: add < stations is capped
    assert DP.plan_stations(PLAN, "src", "far", 1)["n"] == 1


def test_stations_zero_add_is_empty():
    assert DP.plan_stations(PLAN, "src", "far", 0)["stations"] == []


def test_stations_hop_limit_is_enforced():
    with pytest.raises(DP.DiePadError, match="exceeds"):
        DP.plan_stations(PLAN, "src", "far", 7, max_hop=2.0)


# ---- die-top RTL -------------------------------------------------------------------------------------------------------
def _chain():
    plans = {2: DP.plan_stations(PLAN, "src", "far", 2), 1: DP.plan_stations(PLAN, "src", "near", 1)}
    return DP.top_chain("x_a__o__b", 6, {2: [0, 2], 1: [3]}, plans, "clk_core", "u1")


def test_top_chain_passes_unpadded_bits_and_epoch_and_pads_the_rest():
    wires, insts, out = _chain()
    assert out == "x_a__o__b_dp" and any("wire [5:0] x_a__o__b_dp;" in w for w in wires)
    txt = "\n".join(insts)
    for j in (1, 4, 5):        # bit 5 is the epoch bit of a 5-bit lane: untouched, like the in-module pads
        assert f"assign x_a__o__b_dp[{j}] = x_a__o__b[{j}];" in txt
    assert re.search(r"assign x_a__o__b_dp\[0\] = x_a__o__b_dpa2s\d\[0\];", txt)
    assert re.search(r"assign x_a__o__b_dp\[2\] = x_a__o__b_dpa2s\d\[1\];", txt)
    assert re.search(r"assign x_a__o__b_dp\[3\] = x_a__o__b_dpa1s0\[0\];", txt)
    d = [int(m) for m in re.findall(r"ot_dp_dly #\(\.W\(\d+\), \.D\((\d+)\)\)", txt)]
    assert sum(d) == 3 and all(x >= 1 for x in d)
    assert txt.count("ot_die_pad_site") == len(d) and "u_dpad_u1_a2_s0" in txt


def test_top_chain_refuses_stage_mismatch():
    bad = {2: dict(stations=[dict(D=1, x=0, y=0)], hops_um=[1], dist_um=1, n=1)}
    with pytest.raises(DP.DiePadError, match="owed"):
        DP.top_chain("w", 3, {2: [0]}, bad, "clk", "u")


# ---- table marking -------------------------------------------------------------------------------------------------------
def _table():
    mem = lambda i, sp, add: dict(id=i, sink_part=sp, src_part="src", sink_bits=[[0, 3]], pad=2 + add, landed=2 + add,
                                   fixsolve_pad=add)
    return dict(members=[mem("a", "far", 3), mem("b", "near", 0), mem("c", "near", 2)])


def test_mark_sets_die_pad_and_respects_keep_inside():
    plan = json.loads(json.dumps(PLAN))
    t, rows = DT.mark(plan, _table())
    assert [m["die_pad"] for m in t["members"]] == [3, 0, 2]
    assert [r[5] for r in rows] == [3 * 4, 2 * 4]                      # flops = stages * width
    t2, rows2 = DT.mark(plan, _table(), keep_inside=["U"])          # sink type U is rebuilt anyway: stays inside
    assert [m["die_pad"] for m in t2["members"]] == [3, 0, 0] and len(rows2) == 1
    assert "stays inside" in t2["members"][2]["die_pad_why"]


def test_member_with_pad_and_no_fixsolve_pad_stays_inside():
    """docstring and code agree: only `fixsolve_pad` moves stages to the die; a member with a pad and no fixsolve_pad keeps it"""
    tab = dict(members=[dict(id="n", sink_part="far", src_part="src", sink_bits=[[0, 3]], pad=4, landed=4)])
    t, rows = DT.mark(json.loads(json.dumps(PLAN)), tab)
    assert t["members"][0]["die_pad"] == 0 and rows == [] and "no fixsolve_pad" in t["members"][0]["die_pad_why"]
    assert "fixsolve_pad" in DT.__doc__ and "WITHOUT" in DT.__doc__


def test_cli_roundtrip(tmp_path):
    (tmp_path / "p.json").write_text(json.dumps(PLAN))
    (tmp_path / "t.json").write_text(json.dumps(_table()))
    assert DT.main([str(tmp_path / "p.json"), str(tmp_path / "t.json"), str(tmp_path / "o.json"), str(tmp_path / "h.tsv")]) == 0
    assert json.loads((tmp_path / "o.json").read_text())["members"][0]["die_pad"] == 3
    assert (tmp_path / "h.tsv").read_text().splitlines()[0].startswith("member\t")


# ---- bind.py wiring (real source lines) -------------------------------------------------------------------------------
BIND = (Path(__file__).resolve().parent / "bind.py").read_text()


def test_bind_wiring_present():
    assert "import die_pad as DP" in BIND
    assert "DP.die_adds(pad, m.get(\"die_pad\")" in BIND and "DP.selected(self.ab.get(\"land_pad_at_die\")" in BIND
    assert "DP.plan_stations(self.plan, sp, dp, add)" in BIND and "DP.top_chain(" in BIND
    assert "d[7] - die_add" in BIND and "(d[7] - getattr(self, \"die_bits\", {})" in BIND
    assert "bind_die_pads.json" in BIND and "DIEPAD: die stages owed on" in BIND


def test_top_chain_concat_order_is_lsb_first():
    """a {a,b,c} concat puts a at the MSB: bits[0] must be the LAST listed (the tiny-die proof caught the reversed order)"""
    plans = {1: DP.plan_stations(PLAN, "src", "near", 1)}
    _, insts, _ = DP.top_chain("w", 6, {1: [0, 2, 3]}, plans, "clk", "u")
    assert ".d({w[3], w[2], w[0]})" in "\n".join(insts)


import shutil  # noqa: E402
import subprocess  # noqa: E402


@pytest.mark.skipif(shutil.which("iverilog") is None or shutil.which("vvp") is None, reason="iverilog not installed")
def test_top_chain_simulated_delays_each_bit_by_its_stages(tmp_path):
    import bind
    m = re.search(r"module ot_dp_dly #\(parameter integer W = 1, parameter integer D = 1\).*?endmodule", bind.CELLS, re.S)
    plans = {3: DP.plan_stations(PLAN, "src", "far", 3), 1: DP.plan_stations(PLAN, "src", "near", 1)}
    wires, insts, out = DP.top_chain("w", 7, {3: [0, 2, 3], 1: [5]}, plans, "clk", "u")
    want = {0: 3, 2: 3, 3: 3, 5: 1}
    (tmp_path / "t.sv").write_text(m.group(0) + "\nmodule dut(input wire clk, input wire [6:0] w, output wire [6:0] w_dp);\n"
                                   + "\n".join(wires).replace("wire [6:0] w_dp;", "") + "\n" + "\n".join(insts) + "\nendmodule\n"
                                   + """
module tb; reg clk = 0; reg [6:0] w = 0; wire [6:0] o; integer n, bad = 0, j, dd; reg [6:0] h [0:63];
  dut d(.clk(clk), .w(w), .w_dp(o));
  function integer dl(input integer b); dl = (b == 0 || b == 2 || b == 3) ? 3 : (b == 5) ? 1 : 0; endfunction
  initial begin
    for (n = 0; n < 40; n = n + 1) begin
      w = (n * 37 + (n >> 1) * 11 + n * n) & 7'h7f; h[n] = w; #1;
      for (j = 0; j < 7; j = j + 1) begin
        dd = dl(j);
        if (n >= 4 && o[j] !== h[n - dd][j]) bad = bad + 1;
      end
      clk = 1; #1 clk = 0;
    end
    if (bad == 0) $display("SIM_OK"); else $display("SIM_BAD %0d", bad);
    $finish;
  end
endmodule
""")
    r = subprocess.run(["iverilog", "-g2012", "-o", str(tmp_path / "a"), str(tmp_path / "t.sv")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    v = subprocess.run(["vvp", str(tmp_path / "a")], capture_output=True, text=True).stdout
    assert "SIM_OK" in v, v
