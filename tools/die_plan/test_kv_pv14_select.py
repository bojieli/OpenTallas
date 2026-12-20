"""Full-width landing and D2 checks using the actual RLYI and AP bodies."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kv_pv14_select as pv  # noqa: E402

HEADER = """module kv3_pv_v4ne_part_bound (
    input wire clk,
    input wire [257:0] i_pvw__u_TNQN_N_rN_b_d2_q,
    input wire [511:0] w_pv_u_g1_j_y,
    input wire [0:0] pd3_i_pvw_u_TNQN_N_rN_b_d2_257,
    input wire [0:0] pd4_i_pvw_u_TNQN_N_rN_b_d2_257,
    output wire [257:0] w_pv_u_T1Q0_24_r0_b,
    output wire [257:0] d2_pv_u_T1Q0_24_r0_b
);
"""
BOUND = HEADER + pv.DELAY + "\n" + pv.LANDING + "\nendmodule\n" + pv.AP_MODULE
MITER = """
module compare(input wire clk, input wire [257:0] a, input wire [511:0] y,
               input wire s, input wire tag, output wire mismatch);
    wire [257:0] b, q, old_b, old_q;
    kv3_pv_v4ne_part_bound trial(clk, a, y, s, tag, b, q);
    qkd_rlyi_258s landing(.ck(clk), .s(s), .a(a), .y({a[257],tag,y[255:0]}), .b(old_b));
    ot_dp_dly_ap #(.W(258), .D(2)) delay_ref(.clk(clk), .d(old_b), .q(old_q));
    assign mismatch = (b != old_b) || (q != old_q);
endmodule
"""
TB = """
module tb;
    reg clk = 0;
    reg [257:0] a;
    reg [511:0] y;
    reg s, tag;
    wire mismatch;
    compare dut(clk, a, y, s, tag, mismatch);
    integer i, k;
    initial begin
        for (i = 0; i < 1028; i = i + 1) begin
            for (k = 0; k < 16; k = k + 1) y[k*32+:32] = $random;
            for (k = 0; k < 8; k = k + 1) a[k*32+:32] = $random;
            a[257:256] = i[2:1];
            tag = i[0];
            s = i[0] ^ i[3];
            #2 clk = 1;
            #2 clk = 0;
            if (i >= 3 && mismatch !== 1'b0) $fatal(1, "mismatch at edge %0d", i+1);
        end
        $display("1025 consecutive matches");
    end
endmodule
"""


def design():
    if pv.TRUNK.is_file():
        trunk = pv.TRUNK.read_text()
    else:
        # Narrow test checkouts can omit the RTL directory.
        rel = pv.TRUNK.relative_to(HERE.parents[1])
        trunk = subprocess.check_output(["git", "show", f"HEAD:{rel}"], cwd=HERE, text=True)
    a = trunk.index("module qkd_rlyi_258s (")
    return trunk[a:trunk.index("endmodule", a)] + "endmodule\n" + pv.apply(BOUND) + MITER


def test_only_replace_d2():
    out = pv.apply(BOUND)
    assert out == BOUND.replace(pv.DELAY, pv.REPLACEMENT) + "\n" + pv.RTL.read_text()
    for bad in (out, BOUND + pv.LANDING, BOUND.replace(".D(2)", ".D(1)"),
                BOUND.replace("pd3_i", "pd4_i"), BOUND.replace("~r[i-1]", "r[i-1]"),
                BOUND.replace(pv.LANDING, "endmodule\n" + pv.LANDING)):
        with pytest.raises(ValueError):
            pv.apply(bad)


@pytest.mark.skipif(not shutil.which("yosys"), reason="requires Yosys SAT")
def test_equivalence(tmp_path):
    (tmp_path / "dut.sv").write_text(design())
    # There is no feedback. Four rising edges overwrite every relevant bit
    # from arbitrary initial state. A time-5 observation sees four updates.
    script = ("read_verilog -sv dut.sv; setattr -mod -unset keep_hierarchy; "
              "prep -top compare -flatten; "
              "sat -seq 5 -prove-skip 4 -prove mismatch 0 -verify")
    subprocess.run(["yosys", "-q", "-p", script], cwd=tmp_path, check=True)


@pytest.mark.skipif(not shutil.which("iverilog") or not shutil.which("vvp"), reason="requires Icarus")
def test_stream_and_mutations(tmp_path):
    source = design() + TB
    for before, after in [(None, None), ("q <= select_q ?", "q <= s2 ?"),
                          (".d(tags)", ".d({tags[0], tags[1]})"),
                          ("q <= select_q ? y2 : a2", "q <= select_q ? a2 : y2")]:
        if before:
            assert source.count(before) == 1
        (tmp_path / "dut.sv").write_text(source.replace(before, after) if before else source)
        subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", "dut", "dut.sv"],
                       cwd=tmp_path, check=True)
        result = subprocess.run(["vvp", "dut"], cwd=tmp_path, text=True, capture_output=True)
        if before:
            assert result.returncode != 0 and "mismatch at edge" in result.stdout
        else:
            assert result.returncode == 0 and "1025 consecutive matches" in result.stdout
