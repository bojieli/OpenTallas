"""Compare the opt-in S81 ATT mask to its original write on every observation."""
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
RTL = ROOT / "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv"


def _mutant(body, name, statement):
    assert body.count(statement) == 1
    return body.replace("module dsdv_svc_sel_mask", "module " + name).replace(
        statement, ""
    )


def test_sel_pending():
    source = RTL.read_text()
    start = source.index("module dsdv_svc_sel_mask ")
    body = source[start:source.index("endmodule", start) + len("endmodule")]
    no_bypass = _mutant(body, "no_bypass", "if (pending) visible[pending_rank] = pending_owned;")
    no_commit = _mutant(body, "no_commit", "if (pending) committed[pending_rank] <= pending_owned;")
    with tempfile.TemporaryDirectory() as tmp:
        bench = Path(tmp) / "tb.sv"
        bench.write_text(no_bypass + "\n" + no_commit + "\n" + BENCH)
        subprocess.run(["iverilog", "-g2012", "-DOT_SVC_SEL_PENDING", "-s", "tb",
                        "-o", "sim", str(RTL), str(bench)], cwd=tmp, check=True)
        subprocess.run(["vvp", "sim"], cwd=tmp, check=True)


BENCH = r"""
module tb;
    reg clk = 0, rn_a = 1, step = 1;
    reg [4:0] index_in_word = 0, count = 1;
    reg [9:0] rank = 0;
    reg [1:0] sid = 0, stack = 0;
    reg [511:0] reference, captured_ref, captured_dut;
    wire [511:0] dut, without_bypass, without_commit;
    wire accept = step && index_in_word < count;
    wire owned = sid == stack;
    dsdv_svc_sel_mask u_dut(clk, rn_a, accept, rank, owned, dut);
    no_bypass u_nb(clk, rn_a, accept, rank, owned, without_bypass);
    no_commit u_nc(clk, rn_a, accept, rank, owned, without_commit);

    always @(posedge clk or negedge rn_a)
        if (!rn_a) reference <= 0;
        else if (step) if (index_in_word < count) reference[rank] <= sid == stack;
    always @(posedge clk) begin
        captured_ref <= reference;
        captured_dut <= dut;
    end

    integer k, mismatches_nb = 0, mismatches_nc = 0, checks = 0;
    task check;
        begin
            #1;
            if (dut !== reference || captured_dut !== captured_ref)
                $fatal(1, "mismatch at %t", $time);
            if (!rn_a && dut !== 512'b0) $fatal(1, "failed asynchronous reset");
            if (reference !== without_bypass) mismatches_nb = mismatches_nb + 1;
            if (reference !== without_commit) mismatches_nc = mismatches_nc + 1;
            checks = checks + 1;
        end
    endtask
    task tick;
        begin
            check; clk = 1; check; clk = 0; check;
        end
    endtask
    initial begin
        #2; rn_a = 0; check; rn_a = 1; check;
        // Preserve the existing 10-bit select semantics, including out-of-range ranks.
        for (k = 0; k < 1024; k = k + 1) begin
            rank = k; sid = 0; tick; sid = 1; tick; sid = 0; tick;
        end
        if (reference !== {512{1'b1}}) $fatal(1, "missed directed write");
        step = 0; tick; tick;
        for (k = 0; k < 100000; k = k + 1) begin
            {step,index_in_word,count,rank,sid,stack} = $urandom;
            if (k % 171 == 0) begin rn_a = 0; check; rn_a = 1; check; end
            if (k % 173 == 0) begin
                clk = 1; check; rn_a = 0; check; rn_a = 1; check; clk = 0; check;
            end
            if (k % 211 == 0) step = 1'bx;
            if (k % 223 == 0) rank = 'x;
            tick;
        end
        if (!mismatches_nb || !mismatches_nc) $fatal(1, "mutant escaped");
        $display("PASS checks=%0d no_bypass=%0d no_commit=%0d", checks, mismatches_nb, mismatches_nc);
    end
endmodule
"""


if __name__ == "__main__":
    test_sel_pending()
