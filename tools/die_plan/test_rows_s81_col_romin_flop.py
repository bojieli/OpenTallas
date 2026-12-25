"""rows_s81_col_romin_flop.py (XTAP-HOLD 12-05, C-XTAP-HOLD-ROMIN-FLOP): the latch + lockup_cycles row becomes D + 1 stages.
    python3 -m pytest -q tools/die_plan/test_rows_s81_col_romin_flop.py"""
import copy
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_rtl  # noqa: E402
import kit_relay_depth as KRD  # noqa: E402
import rows_s81_col_romin_flop as R  # noqa: E402

LK = re.search(r"(module ot_dp_lk\b.*?\nendmodule\n)", gen_rtl.CELLS, re.S).group(1)


def plan():
    west = [dict(inst="u_e5.u_w", port=p, side="sink", D=1, lockup=True, lockup_cycles=1, note="lever 1") for p in ("xs_q0", "go")]
    east = [dict(inst="u_e5.u_e", port=p, side="sink", D=2, note="lever 1") for p in ("xs_q0", "go")]
    true_lockup = [dict(inst="u_t3", port="c1", side="sink", D=1, lockup=True)]            # rising-edge capture: kept
    src = [dict(inst="u_y_x", port="o", D=2)]
    return {"partition_types": {"col_h9_r1__t1": {"relay_depth": west + east + true_lockup + src},
                                "slice_station__t23": {"relay_depth": copy.deepcopy(west)}}}


def test_rows_become_stages_and_cycles_stay():
    p = plan()
    before = R.cycles(p["partition_types"]["col_h9_r1__t1"]["relay_depth"])
    rep = R.apply(p)
    rows = p["partition_types"]["col_h9_r1__t1"]["relay_depth"]
    assert rep["rows"] == 2 and rep["types"] == {"col_h9_r1__t1": 2}
    assert R.cycles(rows) == before
    for r in rows[:2]:
        assert r["D"] == 2 and "lockup" not in r and "lockup_cycles" not in r and R.NOTE in r["note"]
    assert rows[2:4] == plan()["partition_types"]["col_h9_r1__t1"]["relay_depth"][2:4]      # east rows untouched
    assert rows[4] == dict(inst="u_t3", port="c1", side="sink", D=1, lockup=True)          # 0-cycle lockup kept
    assert p["partition_types"]["slice_station__t23"] == plan()["partition_types"]["slice_station__t23"]   # not a col type
    assert R.apply(p)["rows"] == 0                                                          # second run changes nothing


def test_cli_and_types_regex(tmp_path):
    (tmp_path / "in.json").write_text(json.dumps(plan()))
    assert R.main([str(tmp_path / "in.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--types", "^slice_"]) == 0
    out = json.loads((tmp_path / "out.json").read_text())
    assert out["partition_types"]["slice_station__t23"]["relay_depth"][0]["D"] == 2
    assert out["partition_types"]["col_h9_r1__t1"] == plan()["partition_types"]["col_h9_r1__t1"]
    assert json.loads((tmp_path / "rep.json").read_text())["rows"] == 2
    assert R.main(["--check", str(tmp_path / "in.json")]) == 0 and json.loads((tmp_path / "in.json").read_text()) == plan()


BOUND = """module t_bound (
    input wire clk,
    input wire [3:0] a
);
    wire [3:0] w;
    assign w = a;
    core u_c (.clk(clk), .i(w));
endmodule
"""


def test_kit_rtl_emits_no_latch_and_declares_the_same_cycles():
    p = {"partition_types": {"col_x": {"relay_depth": [dict(inst="u_c", port="i", side="sink", D=1, lockup=True, lockup_cycles=1)]}}}
    old_txt, old = KRD.apply(BOUND, "col_x", copy.deepcopy(p["partition_types"]["col_x"]["relay_depth"]), lambda s: s, lambda s: s)
    R.apply(p)
    txt, rec = KRD.apply(BOUND, "col_x", p["partition_types"]["col_x"]["relay_depth"], lambda s: s, lambda s: s)
    assert "ot_dp_lk" in old_txt and "ot_dp_lk" not in txt and "needs_cells" not in rec
    assert rec["rows"][0]["cycles_added"] == old["rows"][0]["cycles_added"] == 2
    assert rec["rows"][0]["stages"] == ["u_y_xd_u_c_i_k0_0", "u_y_xd_u_c_i_k0_1"]


TB = r"""`timescale 1ps/1ps
module path #(parameter FORM = 0, parameter NEG = 1, parameter EARLY = 205) (input wire clk, input wire [7:0] src, output reg [7:0] rom_q);
    reg [7:0] st; wire [7:0] pin;
    reg clk_rom = 0; always @(clk) clk_rom <= #(833 - EARLY) clk;          // the core tap: same period, EARLY ps ahead
    always @(posedge clk) st <= #67 src;                                    // relay_depth stage 1
    generate if (FORM == 0) begin : g_lk                                    // row {D: 1, lockup, lockup_cycles: 1}
        wire [7:0] lq; ot_dp_lk #(.W(8)) u_lk (.clk(clk), .d(st), .q(lq)); assign #40 pin = lq;
    end else begin : g_ff                                                   // row {D: 2}
        reg [7:0] s2; always @(posedge clk) s2 <= #67 st; assign #40 pin = s2;
    end
    if (NEG) begin : g_n reg [7:0] n; always @(negedge clk_rom) n <= pin; always @(posedge clk_rom) rom_q <= n;
    end else begin : g_p always @(posedge clk_rom) rom_q <= pin; end endgenerate
endmodule
module tb;
    reg clk = 0; always #416.5 clk = ~clk;
    reg [7:0] src = 0; always @(posedge clk) src <= #1 src + 1;
    wire [7:0] a, b, c, d;
    path #(.FORM(0), .NEG(1), .EARLY(`E)) p0 (clk, src, a);  path #(.FORM(1), .NEG(1), .EARLY(`E)) p1 (clk, src, b);
    path #(.FORM(0), .NEG(0), .EARLY(`E)) p2 (clk, src, c);  path #(.FORM(1), .NEG(0), .EARLY(`E)) p3 (clk, src, d);
    initial begin #(833*12 + 700); $display("LAT %0d %0d %0d %0d", src - a, src - b, src - c, src - d); $finish; end
endmodule
"""


@pytest.mark.skipif(shutil.which("iverilog") is None, reason="no iverilog")
@pytest.mark.parametrize("early", [0, 100, 205, 300])
def test_flop_form_has_the_latch_form_latency_at_a_falling_edge_capture(tmp_path, early):
    (tmp_path / "tb.v").write_text(LK + TB)
    subprocess.run(["iverilog", f"-DE={early}", "-o", str(tmp_path / "tb"), str(tmp_path / "tb.v")], check=True)
    out = subprocess.run(["vvp", str(tmp_path / "tb")], capture_output=True, text=True, check=True).stdout
    # falling-edge capture: latch form 3, flop form 3 (same cycle).  Rising-edge capture: the latch form is 2, one cycle
    # EARLY against its own falling-edge bits; the flop form is 3 on every bit.
    assert re.search(r"LAT (\d+) (\d+) (\d+) (\d+)", out).groups() == ("3", "3", "2", "3"), out
