"""PAD-RING 12-25: ot_dp_dly_ram_cnt (SRAM ring with a parent-tied delay) against a plain delay line, every strap value.

One bench holds a ring per strap value 0..126 (delay 4..130) beside a plain shift line.  A round puts the write pointer on one of its
128 values, the read pointer on a random value and leaves whatever the SRAM holds, then compares from the D-th edge on: 128 rounds =
every start value.  Mutants (lag off by one either way, lag ignored) must fail for every strap value they change."""
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRAM = ROOT / "physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v"
CELL = HERE / "ot_dp_dly_ram_cnt.sv"
LAG = "rp <= wp - strap_cnt;"


def _verilator():
    for c in (os.environ.get("OT_BIND_VERILATOR"), str(Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"),
              shutil.which("verilator")):
        if c and Path(c).is_file():
            return c
    return None


TB = """
module tb;
    reg clk = 0;
    always #1 clk = ~clk;
    reg [%(W)d-1:0] d;
    reg [%(W)d-1:0] line [0:131];          // line[k] = d sampled k + 1 edges ago
    integer i, start, bad_straps = 0, checks = 0;
    int unsigned seen = 0;                 // edges since the start state was set
    reg set = 0;
    always @(posedge clk) begin
        for (i = 0; i < %(W)d; i = i + 32) d[i +: 32] <= $urandom;
        line[0] <= d;
        for (i = 1; i < 132; i = i + 1) line[i] <= line[i-1];
        seen <= set ? 0 : seen + 1;
    end
    reg [126:0] bad = 0;
    genvar s;
    generate for (s = 0; s < 127; s = s + 1) begin : g
        wire [%(W)d-1:0] q;
        ot_dp_dly_ram_cnt #(.W(%(W)d)) u (.clk(clk), .strap_cnt(7'(s)), .d(d), .q(q));
        always @(negedge clk) begin
            if (set) begin u.wp = 7'(start); u.rp = 7'($urandom); end
            else if (seen >= s + 4) begin
                checks = checks + 1;
                if (q !== line[s + 3]) bad[s] = 1;
            end
        end
    end endgenerate
    initial begin
        for (start = 0; start < 128; start = start + 1) begin
            @(posedge clk); #0.5 set = 1; @(posedge clk); #0.5 set = 0;
            repeat (272) @(posedge clk);
        end
        for (i = 0; i < 127; i = i + 1) bad_straps = bad_straps + bad[i];
        $display("RING_CNT straps=127 starts=%%0d checks=%%0d bad_straps=%%0d", start, checks, bad_straps);
        $finish;
    end
endmodule
"""


def _sim(tmp_path, name, rtl, width=32):
    d = tmp_path / name
    d.mkdir()
    (d / "ring.sv").write_text(rtl)
    (d / "tb.sv").write_text(TB % dict(W=width))
    r = subprocess.run([_verilator(), "--binary", "--timing", "-Wno-fatal", "-Wno-lint", "-Wno-style", "-O3", "--top-module", "tb", str(SRAM),
                        str(d / "ring.sv"), str(d / "tb.sv"), "-Mdir", str(d / "o"), "-o", "tb"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    s = subprocess.run([str(d / "o/tb")], capture_output=True, text=True, timeout=900)
    m = re.search(r"RING_CNT straps=127 starts=(\d+) checks=(\d+) bad_straps=(\d+)", s.stdout)
    assert m, s.stdout[-2000:] + s.stderr[-500:]
    return tuple(map(int, m.groups()))


@pytest.mark.skipif(_verilator() is None, reason="no verilator")
def test_every_strap_value_from_every_start_pointer_is_a_plain_delay_line(tmp_path):
    starts, checks, bad = _sim(tmp_path, "good", CELL.read_text())
    assert starts == 128 and bad == 0
    # at least one full SRAM turn is compared for every strap value and start value
    assert checks > 127 * 128 * 128


@pytest.mark.skipif(_verilator() is None, reason="no verilator")
@pytest.mark.parametrize("name,lag", [("one_more", "rp <= wp - strap_cnt - 1'b1;"), ("one_less", "rp <= wp - strap_cnt + 1'b1;"),
                                      ("free_rp", "rp <= rp + 1'b1;")])
def test_a_wrong_lag_fails_for_every_strap_value(tmp_path, name, lag):
    rtl = CELL.read_text()
    assert rtl.count(LAG) == 1
    assert _sim(tmp_path, name, rtl.replace(LAG, lag))[2] == 127


def test_ring_differs_from_the_proven_constant_ring_only_in_the_lag():
    """the pipeline that was proven for constants (ot_dp_dly_ram, SAT over every start state) is the same text here"""
    def core(p):
        return re.sub(r"\s+", " ", re.search(r"always @\(posedge clk\) begin.*?end", (HERE / p).read_text(), re.S)[0])
    const, cnt = core("ot_dp_dly_ram.sv"), core("ot_dp_dly_ram_cnt.sv")
    assert "RP_LAG" in const and const.replace("RP_LAG", "strap_cnt") == cnt
