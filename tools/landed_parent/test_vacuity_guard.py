"""The lockstep vacuity guard (lp.py vacuity_guard): live reference OK; frozen output or sticky fault EMPTY.
Simulates toy testbenches in the generator's line shapes; needs verilator or iverilog."""
import importlib.util
import os
import shutil
import subprocess
from pathlib import Path

import pytest

_s = importlib.util.spec_from_file_location("lp", Path(__file__).with_name("lp.py"))
lp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(lp)

VL = os.environ.get("VERILATOR") or shutil.which("verilator")

TB = """module tb;
    reg clk = 1'b0;  always #0.5 clk = ~clk;
    reg [3:0] k = 0;
    always @(posedge clk) k <= k + 1;
    wire [3:0] fo_q, lo_q;  reg [3:0] dlo_q [0:0];
    wire [0:0] fo_fault, lo_fault;  reg [0:0] dlo_fault [0:0];
    assign fo_q = QEXPR;  assign lo_q = fo_q;
    assign fo_fault = FEXPR;  assign lo_fault = fo_fault;
    function [31:0] rnd; input integer k; rnd = $urandom; endfunction
    integer cyc, nc, bad;
    initial begin
        nc = 0; bad = 0;
        for (cyc = 0; cyc < 64; cyc = cyc + 1) begin
            @(negedge clk);
                nc = nc + 1; if (lo_q !== fo_q) begin bad = bad + 1; end
                nc = nc + 1; if (lo_fault !== fo_fault) begin bad = bad + 1; end
        end
        if (bad == 0 && nc > 0) $display("LP_LOCKSTEP PASS MUT=0");
        else $display("LP_LOCKSTEP FAIL MUT=0");
        $finish;
    end
endmodule
"""


def run(tmp_path, q, fault):
    f = tmp_path / "tb.sv"
    f.write_text(lp.vacuity_guard(TB.replace("QEXPR", q).replace("FEXPR", fault)))
    if VL:
        subprocess.run([VL, "--binary", "-Wno-fatal", "--top-module", "tb", str(f), "-Mdir", str(tmp_path / "o")],
                       check=True, capture_output=True)
        cmd = [str(tmp_path / "o" / "Vtb")]
    elif shutil.which("iverilog"):
        subprocess.run(["iverilog", "-g2012", "-o", str(tmp_path / "s"), str(f)], check=True, capture_output=True)
        cmd = ["vvp", "-n", str(tmp_path / "s")]
    else:
        pytest.skip("no simulator")
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def test_live(tmp_path):
    out = run(tmp_path, "k", "k == 4'd3")
    assert "LP_VACUITY OK" in out and "LP_LOCKSTEP PASS" in out, out


def test_frozen_output(tmp_path):
    out = run(tmp_path, "4'd5", "k == 4'd3")
    assert "LP_VACUOUS port=q never changed" in out and "LP_VACUITY EMPTY" in out, out


def test_mostly_faulted(tmp_path):
    out = run(tmp_path, "k", "k != 4'd3")
    assert "LP_VACUOUS port=fault high in" in out and "LP_VACUITY EMPTY" in out, out


def test_idempotent_and_fails_closed():
    g = lp.vacuity_guard(TB)
    assert lp.vacuity_guard(g) == g
    with pytest.raises(SystemExit):
        lp.vacuity_guard(TB.replace("nc = nc + 1; if (lo_q !==", "nc = nc + 1; if (lo_q !="))


def test_quiet_fault_is_healthy_but_stuck_fault_is_not(tmp_path):
    out = run(tmp_path, "k", "1'b0")
    assert "LP_QUIET port=fault" in out and "LP_VACUITY OK" in out, out


def test_stuck_high_fault(tmp_path):
    out = run(tmp_path, "k", "1'b1")
    assert "LP_VACUOUS port=fault never changed" in out and "LP_VACUITY EMPTY" in out, out
